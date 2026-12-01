"""Generate README.md, topics/, venues/, datasets.md, resources.md and METHODOLOGY.md from data/*.yaml.

Usage: python scripts/build.py
"""
import collections
import pathlib
import re
import shutil

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SAT_PDF = "https://papers.miccai.org/miccai-2026-sat/paper/{id}.pdf"
FOOTNOTE = "\n† One field of this entry is inferred and not yet confirmed at the source.\n"

TOPICS = [
    ("cbct", "CBCT"),
    ("panoramic", "Panoramic radiographs"),
    ("intraoral-radiographs", "Periapical, bitewing and other radiographs"),
    ("cephalometry", "Cephalometry"),
    ("intraoral-scans", "Intraoral scans and 3D dental models"),
    ("photos-video", "Intraoral photos, video and ultrasound"),
    ("registration-fusion", "Multimodal registration and fusion"),
    ("vision-language", "Vision-language models and report generation"),
    ("maxillofacial-tmj", "Maxillofacial surgery, TMJ and craniofacial"),
]
TOPIC_NAME = dict(TOPICS)

TASKS = [
    "Segmentation",
    "Detection and diagnosis",
    "Landmark detection",
    "Registration and fusion",
    "Reconstruction and generation",
    "Orthodontic planning",
    "Restoration and implant planning",
    "Report generation and VLMs",
    "Image quality and pretraining",
    "Datasets and tools",
    "Surgical planning and simulation",
    "Evaluation and other",
]


def load(name):
    return yaml.safe_load((DATA / name).read_text(encoding="utf-8"))


def topic_of(modality, task, scope):
    m, t = modality.lower(), task.lower()
    if scope == "adjacent":
        return "maxillofacial-tmj"
    if re.search(r"vlm|report|agent|llm|retrieval", t) or re.search(r"\btext\b|report|education", m):
        return "vision-language"
    if re.search(r"registr|fusion", t):
        return "registration-fusion"
    if re.search(r"ceph|drr", m):
        return "cephalometry"
    if "panoramic" in m:
        return "panoramic"
    if re.search(r"periapical|bitewing|intraoral x-ray|radiograph", m):
        return "intraoral-radiographs"
    if re.search(r"cbct|\bct\b", m):
        return "cbct"
    if re.search(r"ios|3d teeth|3d dental|3d tooth|mesh", m):
        return "intraoral-scans"
    return "photos-video"


def task_of(task, topic):
    t = task.lower()
    if topic == "maxillofacial-tmj" and re.search(r"surg|simul|outcome|planning", t):
        return "Surgical planning and simulation"
    rules = [
        (r"crown|implant", "Restoration and implant planning"),
        (r"align|orthodon|labelling", "Orthodontic planning"),
        (r"landmark|arch curve", "Landmark detection"),
        (r"registr|fusion", "Registration and fusion"),
        (r"report|vlm|agent|llm|retrieval", "Report generation and VLMs"),
        (r"segment", "Segmentation"),
        (r"correspond", "Registration and fusion"),
        (r"detect|classif|diagnos|staging|validation", "Detection and diagnosis"),
        (r"reconstruct|generat|complet|repair|surface|synthes|shape model|skull", "Reconstruction and generation"),
        (r"artifact|enhanc|pretrain", "Image quality and pretraining"),
        (r"dataset|annotation|challenge|benchmark", "Datasets and tools"),
    ]
    for pattern, name in rules:
        if re.search(pattern, t):
            return name
    return "Evaluation and other"


def links_of(p):
    out = []
    labels = {"page": "paper", "doi": "paper", "record": "paper", "arxiv": "arXiv", "code": "code", "code_related": "related code"}
    for key, url in (p.get("links") or {}).items():
        if key in labels:
            out.append((labels[key], url))
    if p.get("url"):
        url = p["url"]
        label = "arXiv" if "arxiv.org" in url else ("proceedings" if re.search(r"mlr\.press/v\d+/$", url) else "paper")
        out.append((label, url))
    if p.get("arxiv"):
        out.append(("arXiv", p["arxiv"]))
    if p.get("code"):
        out.append(("code", p["code"]))
    if p.get("id"):
        out.append(("paper", SAT_PDF.format(id=p["id"])))
    return out


def record(p, venue, year, kind):
    authors = p.get("authors") or ([p["first_author"]] if p.get("first_author") else [])
    first = authors[0] if authors else ""
    if first and (len(authors) > 1 or p.get("first_author")) and "et al" not in first:
        first += " et al."
    scope = p.get("scope", "core")
    modality, task = p.get("modality", ""), p.get("task", "")
    topic = topic_of(modality, task, scope)
    return {
        "title": p["title"], "venue": venue, "year": year, "kind": kind, "first": first, "authors": authors,
        "modality": modality, "task": task, "scope": scope, "topic": topic, "group": task_of(task, topic),
        "links": links_of(p), "flag": any(k.endswith("check") for k in p), "ref": p.get("ref", ""),
        "lncs": p.get("lncs"), "number": p.get("number"), "id": p.get("id"),
    }


def collect():
    papers, editions = [], []
    for path in sorted(DATA.glob("miccai-*.yaml"), reverse=True):
        d = yaml.safe_load(path.read_text(encoding="utf-8"))
        year = int(path.stem.split("-")[1])
        d["year"], d["slug"] = year, path.stem
        editions.append(d)
        for p in d["main_conference"]:
            papers.append(record(p, f"MICCAI {year}", year, "main"))
        for p in d.get("odin_workshop", []):
            papers.append(record(p, f"ODIN @ MICCAI {year}", year, "workshop"))
        for p in d.get("other_satellites", []):
            event = p["id"].rsplit("_", 1)[0]
            q = dict(p, modality=p.get("modality", "CBCT"), task=p.get("task", ""))
            papers.append(record(q, f"{event} @ MICCAI {year}", year, "workshop"))
    other = load("other-venues.yaml")
    for kind in ("conferences", "journals"):
        for p in other[kind]:
            papers.append(record(p, p["venue"], p["year"], kind[:-1]))
    return papers, editions, other


def cell_links(r):
    return " · ".join(f"[{label}]({url})" for label, url in r["links"]) or "–"


def title_cell(r):
    return r["title"] + (" †" if r["flag"] else "")


def write(path, lines):
    text = "\n".join(lines).rstrip() + "\n"
    if " †" in text:
        text += FOOTNOTE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def by_recency(rows):
    return sorted(rows, key=lambda r: (-r["year"], r["venue"], r["title"]))


def build_topics(papers):
    counts = {}
    for slug, name in TOPICS:
        rows = [r for r in papers if r["topic"] == slug]
        counts[slug] = len(rows)
        years = f"{min(r['year'] for r in rows)}–{max(r['year'] for r in rows)}" if rows else ""
        L = [f"# {name}", "", f"{len(rows)} papers, {years}. Newest first within each task. [Back to the index](../README.md)", ""]
        present = [t for t in TASKS if any(r["group"] == t for r in rows)]
        L += ["Tasks: " + " · ".join(f"[{t}](#{re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')})" for t in present), ""]
        for t in present:
            sub = by_recency([r for r in rows if r["group"] == t])
            L += [f"## {t}", "", "| Year | Venue | Paper | First author | Links |", "|---|---|---|---|---|"]
            L += [f"| {r['year']} | {r['venue']} | {title_cell(r)} | {r['first'] or '–'} | {cell_links(r)} |" for r in sub]
            L.append("")
        write(ROOT / "topics" / f"{slug}.md", L)
    return counts


def build_venues(papers, editions, other):
    rows_out = []
    for d in editions:
        year = d["year"]
        main = [r for r in papers if r["venue"] == f"MICCAI {year}"]
        core = [r for r in main if r["scope"] == "core"]
        adjacent = [r for r in main if r["scope"] == "adjacent"]
        L = [f"# {d['edition']}", "", f"{d['location']}. Paper index: {d['sources']['main_index']}", "",
             "How this edition was searched: see [METHODOLOGY.md](../METHODOLOGY.md). [Back to the index](../README.md)", ""]
        for label, rows in ((f"Main conference ({len(core)})", core), (f"Main conference, adjacent topics ({len(adjacent)})", adjacent)):
            if not rows:
                continue
            L += [f"## {label}", "", "| Topic | Paper | First author | Ref | Links |", "|---|---|---|---|---|"]
            for r in sorted(rows, key=lambda r: (r["topic"], r["title"])):
                ref = f"LNCS {r['lncs']}" if r["lncs"] else (f"#{r['number']}" if r["number"] else "–")
                L.append(f"| {TOPIC_NAME[r['topic']]} | {title_cell(r)} | {r['first'] or '–'} | {ref} | {cell_links(r)} |")
            L.append("")
        n_sat = 0
        if d.get("odin_workshop"):
            ws = [r for r in papers if r["venue"] == f"ODIN @ MICCAI {year}"]
            sat = [r for r in papers if r["kind"] == "workshop" and r["year"] == year and not r["venue"].startswith("ODIN")]
            n_sat = len(ws) + len(sat) + len(d["odin_challenge_papers"])
            L += [f"## ODIN workshop ({len(ws)})", "", "| ID | Topic | Paper | Links |", "|---|---|---|---|"]
            L += [f"| {r['id']} | {TOPIC_NAME[r['topic']]} | {title_cell(r)} | {cell_links(r)} |" for r in ws]
            L += ["", "## Challenges", "", "| Challenge | Task | Links |", "|---|---|---|"]
            for c in d["challenges"]:
                extra = f" · [data]({c['data']})" if c.get("data") else ""
                L.append(f"| {c['name']} | {c['task']} | [site]({c['url']}){extra} |")
            L += ["", f"### Challenge papers ({len(d['odin_challenge_papers'])})", "", "| ID | Paper | Links |", "|---|---|---|"]
            for p in d["odin_challenge_papers"]:
                L.append(f"| {p['id']} | {p['title']} | {' · '.join(f'[{a}]({b})' for a, b in links_of(p))} |")
            L += ["", f"## Other satellite events ({len(sat)})", "", "| Event | Paper | Links |", "|---|---|---|"]
            L += [f"| {r['venue'].split(' @')[0]} | {title_cell(r)} | {cell_links(r)} |" for r in sat]
            L.append("")
        elif d.get("satellites_and_challenges"):
            L += ["## Workshops and challenges", ""]
            L += [f"- {s['name']}: {s['detail']}" + ("" if s["verified"] else " †") for s in d["satellites_and_challenges"]]
            L.append("")
        L += ["## Keyword matches not included", "", "Titles that matched a search keyword but are outside the scope of this list.", ""]
        L += [f"- {t}" for t in d["excluded_keyword_only"]]
        write(ROOT / "venues" / f"{d['slug']}.md", L)
        rows_out.append((d["edition"], f"venues/{d['slug']}.md", len(core), len(adjacent), n_sat))

    L = ["# Other venues", "", "MIDL, computer vision and machine learning conferences, and journals. [Back to the index](../README.md)", ""]
    for label, key, pick in (("MIDL", "conferences", lambda p: p["venue"] == "MIDL"),
                             ("Other conferences", "conferences", lambda p: p["venue"] != "MIDL"),
                             ("Journals", "journals", lambda p: True)):
        rows = [record(p, p["venue"], p["year"], key) for p in other[key] if pick(p)]
        L += [f"## {label} ({len(rows)})", "", "| Year | Venue | Topic | Paper | First author | Links |", "|---|---|---|---|---|---|"]
        for r in sorted(rows, key=lambda r: (r["venue"], -r["year"], r["title"])):
            ref = f"{r['ref']} · " if r["ref"] else ""
            L.append(f"| {r['year']} | {r['venue']} | {TOPIC_NAME[r['topic']]} | {title_cell(r)} | {r['first'] or '–'} | {ref}{cell_links(r)} |")
        L.append("")
    write(ROOT / "venues" / "other-venues.md", L)
    return rows_out


def build_datasets():
    d = load("datasets.yaml")
    ds = d["datasets"]
    groups = list(dict.fromkeys(x["group"] for x in ds))
    L = ["# Open dental imaging datasets", "",
         f"{len(ds)} datasets by modality. Licence and access are reported as stated on the source page; "
         "the last column says whether that page was read (`source`) or the row comes from a published review (`review`). "
         "[Back to the index](README.md)", "",
         "Contents: " + " · ".join(f"[{g}](#{re.sub(r'[^a-z0-9]+', '-', g.lower()).strip('-')})" for g in groups), ""]
    summary = []
    for g in groups:
        rows = sorted([x for x in ds if x["group"] == g], key=lambda x: (x["checked"] != "source", -x["year"], x["name"]))
        summary.append((g, len(rows), [x["name"] for x in rows][:3]))
        L += [f"## {g}", "", "| Dataset | Year | Modality | Size | Annotations | Licence | Commercial use | Access | Reference | Checked |", "|---|---|---|---|---|---|---|---|---|---|"]
        for x in rows:
            name = f"[{x['name']}]({x['link']})" if x["link"] else x["name"]
            note = f" ({x['note'].rstrip('.')})" if x["note"] else ""
            L.append(f"| {name} | {x['year']} | {x['modality']} | {x['size']}{note} | {x['task']} | {x['licence']} | {x['commercial_use']} | {x['access'] or '–'} | {x['paper'] or '–'} | {x['checked']} |")
        L.append("")
    L += ["Licences are reported for information and are not legal advice. Check the source before use."]
    write(ROOT / "datasets.md", L)
    return summary, len(ds), d


def build_resources(papers, editions):
    r = load("resources.yaml")
    link = lambda x: " · ".join(f"[link]({u})" for u in x.get("links", [])) or "–"
    mark = lambda x: " †" if x.get("check") else ""
    L = ["# Models, challenges and research groups", "", "[Back to the index](README.md)", "",
         "## Models and benchmarks", "", "| Name | Description | Links |", "|---|---|---|"]
    L += [f"| {m['name']}{mark(m)} | {m['what']} | {link(m)} |" for m in r["models_and_benchmarks"]]
    L += ["", "## Challenges", "", "| Challenge | Links |", "|---|---|"]
    L += [f"| {m['name']} | {link(m)} |" for m in r["challenge_reports"]]
    L += ["", "Challenge papers of MICCAI 2026 are listed on the [MICCAI 2026 page](venues/miccai-2026.md#challenges).", "",
          "## Research groups", "", "| Group | Focus | Links |", "|---|---|---|"]
    L += [f"| {m['name']} | {m['focus']} | {link(m)} |" for m in r["groups"]]
    count = collections.Counter(a for p in papers if p["kind"] == "main" for a in p["authors"] if "et al" not in a)
    L += ["", "## Most frequent authors", "", "MICCAI main-conference entries with full author lists (2024 to 2026).", "", "| Author | Papers |", "|---|---|"]
    L += [f"| {a} | {n} |" for a, n in count.most_common(20) if n >= 3]
    write(ROOT / "resources.md", L)
    return r


def build_methodology(editions, other, dsmeta):
    kw = ", ".join(editions[0]["search"]["keywords"])
    L = ["# Methodology", "", "[Back to the index](README.md)", "",
         "## Scope", "",
         "Machine learning for dental and oral imaging: CBCT, panoramic, periapical, bitewing and cephalometric radiographs, intraoral scans, intraoral photographs and video. "
         "Work on the temporomandibular joint, maxillofacial surgery and craniofacial anatomy is listed as an adjacent topic. "
         "Generic CBCT reconstruction or CBCT-to-CT synthesis for radiotherapy is out of scope.", "",
         "## Conventions", "",
         "- Entries carry facts only: title, authors, venue, modality, task, data, code, licence. There is no ranking.",
         "- Titles are taken from the proceedings.",
         "- Topic and task are assigned from the modality and task fields in `data/`, with the rules in `scripts/build.py`.",
         "- A † marks an entry with one field (usually the modality) inferred from the title and not yet confirmed at the source.", "",
         "## Coverage by venue", "", "| Venue | How it was searched |", "|---|---|"]
    for d in editions:
        cov = d["search"]["coverage"].strip()
        L.append(f"| {d['edition']} | {cov} |")
    L += [f"| MIDL 2020–2026 | {other['search']['coverage_midl']} |", f"| Other conferences and journals | {other['search']['coverage_other']} |", "",
          f"Last search: {editions[0]['search']['date']}. Papers are screened by title, so a dental paper whose title does not say so can be missing.", "",
          "## Search keywords", "", kw + ".", "",
          "## Datasets", "", dsmeta["search"]["method"], "", "Not read yet: " + "; ".join(dsmeta["search"]["not_read"]) + ".", "",
          "## Checking coverage", "",
          "`python scripts/sweep_miccai.py <index-url> data/miccai-YYYY.yaml` runs a keyword search on a MICCAI paper index and prints the titles missing from the data file."]
    write(ROOT / "METHODOLOGY.md", L)


def build_readme(papers, counts, venue_rows, ds_summary, n_ds, resources):
    L = ["# Awesome Dental AI [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)", "",
         "A curated list of machine learning research for dental and maxillofacial imaging: papers organised by imaging modality and task, open datasets with their licences, models, challenges and research groups.", "",
         f"{len(papers)} papers · {n_ds} datasets · MICCAI 2020–2026, MIDL 2020–2026 and selected conferences and journals.", "",
         "## Contents", "",
         "- [Papers by topic](#papers-by-topic)", "- [Datasets](#datasets)", "- [Models and benchmarks](#models-and-benchmarks)",
         "- [Challenges](#challenges)", "- [Reviews](#reviews)", "- [Browse by venue](#browse-by-venue)", "- [Methodology and contributing](#methodology-and-contributing)", "",
         "## Papers by topic", "", "The five most recent entries are shown for each topic; the linked page has the full list, grouped by task.", ""]
    for slug, name in TOPICS:
        rows = by_recency([r for r in papers if r["topic"] == slug])
        L += [f"### {name}", ""]
        for r in rows[:5]:
            url = next((u for label, u in r["links"] if label != "code"), "")
            title = f"[{r['title']}]({url})" if url else r["title"]
            code = next((f" · [code]({u})" for label, u in r["links"] if label == "code"), "")
            L.append(f"- {title}. {r['venue']}{'' if str(r['year']) in r['venue'] else ' ' + str(r['year'])}{code}")
        L += ["", f"[All {counts[slug]} papers →](topics/{slug}.md)", ""]
    L += ["## Datasets", "", "| Modality | Datasets | Examples |", "|---|---|---|"]
    L += [f"| {g} | {n} | {', '.join(ex)} |" for g, n, ex in ds_summary]
    L += ["", "[Full table with size, annotations, licence and access →](datasets.md)", "",
          "## Models and benchmarks", ""]
    for m in resources["models_and_benchmarks"]:
        if m.get("check"):
            continue
        L.append(f"- [{m['name']}]({m['links'][0]}): {m['what']}")
    L += ["", "[More, with research groups →](resources.md)", "", "## Challenges", ""]
    L += [f"- [{c['name']}]({c['links'][0]})" for c in resources["challenge_reports"]]
    L += ["- ToothFairy series, Bits2Bites and Bite2Text data: [Ditto portal](https://ditto.ing.unimore.it/)", "",
          "## Reviews", "",
          "- [Deep Learning in Dental Image Analysis: A Systematic Review of Datasets, Methodologies, and Emerging Challenges](https://arxiv.org/abs/2510.20634). Zhou et al., arXiv 2025",
          "- [Deep Learning Techniques for Automatic Lateral X-ray Cephalometric Landmark Detection: Is the Problem Solved?](https://arxiv.org/abs/2409.15834). arXiv 2024", "",
          "## Browse by venue", "", "| Venue | Dental papers | Adjacent | Workshop and challenge papers |", "|---|---|---|---|"]
    L += [f"| [{name}]({path}) | {core} | {adj} | {sat or '–'} |" for name, path, core, adj, sat in venue_rows]
    L += ["| [MIDL, other conferences and journals](venues/other-venues.md) | | | |", "",
          "## Methodology and contributing", "",
          "Every entry is a record in `data/*.yaml`; the pages are generated by `scripts/build.py`. "
          "[METHODOLOGY.md](METHODOLOGY.md) describes the scope and how each venue was searched. "
          "To add a paper or correct an entry, see [CONTRIBUTING.md](CONTRIBUTING.md).", "",
          "## Licence", "",
          "List and metadata: [CC BY 4.0](LICENSE). Scripts: [MIT](LICENSE-CODE). "
          "Maintained by [Hippolyte Mayard](https://hippolytemayard.github.io/) as a personal project."]
    write(ROOT / "README.md", L)


def main():
    for folder in ("topics", "venues", "editions"):
        shutil.rmtree(ROOT / folder, ignore_errors=True)
    papers, editions, other = collect()
    counts = build_topics(papers)
    venue_rows = build_venues(papers, editions, other)
    ds_summary, n_ds, dsmeta = build_datasets()
    resources = build_resources(papers, editions)
    build_methodology(editions, other, dsmeta)
    build_readme(papers, counts, venue_rows, ds_summary, n_ds, resources)
    print(len(papers), "papers;", counts)


if __name__ == "__main__":
    main()
