"""Build editions/*.md and README.md from data/miccai-*.yaml. Usage: python scripts/build.py"""
import pathlib, yaml

SAT_PDF = "https://papers.miccai.org/miccai-2026-sat/paper/{id}.pdf"
LABEL = {"arxiv": "arXiv", "page": "paper", "doi": "paper", "record": "record", "code": "code", "code_related": "related code"}

def foot(L):
    t = "\n".join(L)
    return t + ("\n† One field of this entry is inferred and not yet confirmed at the source.\n" if " †" in t else "")

def links(p):
    out = [f"[{LABEL[k]}]({v})" for k, v in p.get("links", {}).items() if k in LABEL]
    if p.get("arxiv"): out.append(f"[arXiv]({p['arxiv']})")
    if str(p.get("id", "")).startswith("ODIN") or "_0" in str(p.get("id", "")): out.append(f"[pdf]({SAT_PDF.format(id=p['id'])})")
    return " · ".join(out) or "–"

def authors(p):
    a = p.get("authors") or []
    return "–" if not a else a[0] + (" et al." if len(a) > 1 and "et al" not in a[0] else "")

def flags(p):
    f = [k.replace("_check", "") for k in ("title_check", "modality_check", "scope_check") if p.get(k)]
    return " †" if f else ""

def table(rows):
    L = ["| Modality | Task | Paper | First author | Ref | Links |", "|---|---|---|---|---|---|"]
    for p in sorted(rows, key=lambda p: (p["modality"], p["title"])):
        ref = f"LNCS {p['lncs']}" if p.get("lncs") else (f"#{p['number']}" if p.get("number") else "–")
        L.append(f"| {p['modality']} | {p['task']} | {p['title']}{flags(p)} | {authors(p)} | {ref} | {links(p)} |")
    return L + [""]

def build_edition(path):
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    mc = d["main_conference"]; core = [p for p in mc if p["scope"] == "core"]; adj = [p for p in mc if p["scope"] == "adjacent"]
    cov = d["search"].get("coverage") or d["search"].get("method", "")
    L = [f"# {d['edition']} — dental AI papers", "", f"{d['location']}. Search run on {d['search']['date']}. Index: {d['sources']['main_index']}", "",
         f"**Coverage.** {cov.strip()}", "", f"## Main conference — core dental ({len(core)})", ""] + table(core)
    L += [f"## Main conference — adjacent: TMJ, maxillofacial surgery, craniofacial ({len(adj)})", ""] + table(adj)
    n_sat = 0
    if d.get("odin_workshop"):
        n_sat = len(d["odin_workshop"]) + len(d["odin_challenge_papers"]) + len(d["other_satellites"])
        L += [f"## ODIN workshop ({len(d['odin_workshop'])})", "", "| ID | Modality | Task | Paper | Links |", "|---|---|---|---|---|"]
        L += [f"| {p['id']} | {p['modality']} | {p['task']} | {p['title']} | {links(p)} |" for p in d["odin_workshop"]]
        L += ["", "## Challenges", "", "| Challenge | Task | Site | Data |", "|---|---|---|---|"]
        L += [f"| {c['name']} | {c['task']} | [site]({c['url']}) | " + (f"[data]({c['data']})" if c.get("data") else "–") + " |" for c in d["challenges"]]
        L += ["", f"### Challenge papers ({len(d['odin_challenge_papers'])})", "", "| ID | Paper | Links |", "|---|---|---|"]
        L += [f"| {p['id']} | {p['title']} | {links(p)} |" for p in d["odin_challenge_papers"]]
        L += ["", f"## Other satellite events ({len(d['other_satellites'])})", "", "| ID | Scope | Paper | Links |", "|---|---|---|---|"]
        L += [f"| {p['id']} | {p['scope']} | {p['title']} | {links(p)} |" for p in d["other_satellites"]]
        L += ["", "## Datasets introduced or extended", "", "| Dataset | Modality | Content | Source | Licence |", "|---|---|---|---|---|"]
        L += [f"| {s['name']} | {s['modality']} | {s['content']} | " + (f"[link]({s['source']})" if s["source"].startswith("http") else s["source"]) + f" | {s['licence']} |" for s in d["datasets_introduced"]]
        L.append("")
    elif d.get("satellites_and_challenges"):
        L += ["## Workshops and challenges", ""] + [f"- {s['name']} — {s['detail']}" + ("" if s["verified"] else " †") for s in d["satellites_and_challenges"]] + [""]
    L += ["## Screened and excluded", ""] + [f"- {t}" for t in d["excluded_keyword_only"]] + [""]
    out = pathlib.Path("editions") / (path.stem + ".md"); out.write_text(foot(L), encoding="utf-8")
    return d["edition"], len(core), len(adj), n_sat, out, cov


def vtable(rows):
    L = ["| Year | Venue | Modality | Task | Paper | First author | Ref / links |", "|---|---|---|---|---|---|---|"]
    for p in sorted(rows, key=lambda p: (p["venue"], -p["year"], p["title"])):
        ln = [p.get("ref", "")] + [f"[{k}]({p[k]})" for k in ("url", "code") if p.get(k)]
        adj = " (adjacent)" if p["scope"] == "adjacent" else ""
        L.append(f"| {p['year']} | {p['venue']} | {p['modality']} | {p['task']} | {p['title']}{adj}{flags(p)} | {p.get('first_author') or '–'} | {' · '.join(x for x in ln if x) or '–'} |")
    return L + [""]

def build_venues():
    d = yaml.safe_load(pathlib.Path("data/other-venues.yaml").read_text(encoding="utf-8"))
    midl = [p for p in d["conferences"] if p["venue"] == "MIDL"]; other = [p for p in d["conferences"] if p["venue"] != "MIDL"]
    L = ["# Other venues — dental AI papers", "", f"Search run on {d['search']['date']}.", "", f"## MIDL ({len(midl)})", "", f"**Coverage.** {d['search']['coverage_midl']}", ""] + vtable(midl)
    L += [f"## Other conferences ({len(other)})", "", f"**Coverage.** {d['search']['coverage_other']}", ""] + vtable(other)
    L += [f"## Journals ({len(d['journals'])})", "", f"**Coverage.** {d['search']['coverage_other']}", ""] + vtable(d["journals"])
    pathlib.Path("editions/other-venues.md").write_text(foot(L), encoding="utf-8")
    return len(midl), len(other), len(d["journals"])


def build_datasets():
    d = yaml.safe_load(pathlib.Path("data/datasets.yaml").read_text(encoding="utf-8")); ds = d["datasets"]
    src = [x for x in ds if x["checked"] == "source"]
    L = ["# Open dental imaging datasets", "", f"{len(ds)} entries, {len(src)} read at the source. Search run on {d['search']['date']}.", "", f"**Method.** {d['search']['method']}", "",
         "**Not read:** " + "; ".join(d["search"]["not_read"]) + ".", "",
         "Commercial use is given only when the licence was read; 'unclear' means check before use.", ""]
    order = []
    for x in ds:
        if x["group"] not in order: order.append(x["group"])
    for g in order:
        rows = sorted([x for x in ds if x["group"] == g], key=lambda x: (x["checked"] != "source", -x["year"], x["name"]))
        L += [f"## {g} ({len(rows)})", "", "| Dataset | Year | Modality | Size | Annotations / task | Licence | Commercial use | Access | Paper | Checked |", "|---|---|---|---|---|---|---|---|---|---|"]
        for x in rows:
            name = f"[{x['name']}]({x['link']})" if x["link"] else x["name"]
            note = f" *{x['note']}*" if x["note"] else ""
            L.append(f"| {name} | {x['year']} | {x['modality']} | {x['size']}{note} | {x['task']} | {x['licence']} | {x['commercial_use']} | {x['access'] or '–'} | {x['paper'] or '–'} | {x['checked']} |")
        L.append("")
    pathlib.Path("editions/datasets.md").write_text("\n".join(L), encoding="utf-8")
    import collections
    return len(ds), len(src), collections.Counter(x["group"] for x in ds), collections.Counter(x["commercial_use"].split(",")[0] for x in src)

def build_resources():
    d = yaml.safe_load(pathlib.Path("data/resources.yaml").read_text(encoding="utf-8"))
    lk = lambda x: " · ".join(f"[link]({u})" for u in x.get("links", [])) or "–"
    ck = lambda x: " †" if x.get("check") else ""
    L = ["# Models, challenges and groups", "", "Seed lists. Datasets have their own page: [datasets](datasets.md).", "", "## Models and benchmarks", "", "| Name | What | Links |", "|---|---|---|"]
    L += [f"| {m['name']}{ck(m)} | {m['what']} | {lk(m)} |" for m in d["models_and_benchmarks"]]
    L += ["", "## Challenge reports", "", "| Challenge | Links |", "|---|---|"] + [f"| {m['name']} | {lk(m)} |" for m in d["challenge_reports"]]
    L += ["", "## Research groups to follow", "", "| Group | Focus | Links |", "|---|---|---|"] + [f"| {m['name']} | {m['focus']} | {lk(m)} |" for m in d["groups"]]
    import collections
    c = collections.Counter()
    for f in pathlib.Path("data").glob("miccai-*.yaml"):
        for p in yaml.safe_load(f.read_text(encoding="utf-8"))["main_conference"]:
            for a in p.get("authors") or []:
                if "et al" not in a: c[a] += 1
    L += ["", "## Most frequent authors in the MICCAI 2024-2026 main-conference entries", "", "Counted from `data/miccai-*.yaml` (editions with full author lists only).", "", "| Author | Papers |", "|---|---|"]
    L += [f"| {a} | {n} |" for a, n in c.most_common(20) if n >= 3] + [""]
    pathlib.Path("editions/resources.md").write_text(foot(L), encoding="utf-8")

def main():
    rows = [build_edition(p) for p in sorted(pathlib.Path("data").glob("miccai-*.yaml"), reverse=True)]
    R = ["# Awesome Dental AI [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)", "",
         "A structured list of AI research in dental and maxillofacial imaging: papers by venue and edition, open datasets with their licences, models, challenges and research groups.", "",
         "What makes it different from a hand-written list:", "",
         "- **Declared coverage.** Each page says how it was searched and what is still unchecked. A venue marked *screened* had its full paper index read; a *seed list* is known to be incomplete.",
         "- **Facts only.** Modality, task, data, code, licence. No ranking and no opinion.",
         "- **Data first.** Every entry lives in `data/*.yaml`; this README and the pages in `editions/` are generated by `scripts/build.py`.",
         "- **Open points are marked.** A † means one field (usually the modality) is inferred from the title and not yet confirmed at the source.", "",
         "Scope: teeth and oral imaging (CBCT, panoramic, periapical, bitewing, cephalometric, intraoral scans and photos). TMJ, maxillofacial surgery and craniofacial work are listed as *adjacent*.", "",
         "## MICCAI by edition", "", "| Edition | Core dental | Adjacent | Satellite papers listed | Status |", "|---|---|---|---|---|"]
    for ed, c, a, s, out, cov in rows:
        status = "partial" if "NOT systematically" in cov else ("titles only" if "still to add" in cov else "screened")
        R.append(f"| [{ed}]({out.as_posix()}) | {c} | {a} | {s or '–'} | {status} |")
    m, o, j = build_venues(); build_resources()
    R += ["", "## Other venues", "", f"[MIDL, other conferences and journals](editions/other-venues.md): {m} MIDL papers (all PMLR volumes 2020-2026 read), {o} papers from other conferences and {j} journal papers (seed lists, not systematic).",
          "", "## Datasets", "", "[Open dental imaging datasets](editions/datasets.md), by modality, with licence and access where read.",
          "", "## Models, challenges, groups", "", "[Seed lists](editions/resources.md).", ""]
    print("datasets", build_datasets())
    print("venues", m, o, j)
    R += ["", "## Contributing", "", "Missing paper, wrong licence, dead link: see [CONTRIBUTING.md](CONTRIBUTING.md). Edit `data/`, run `python scripts/build.py`, open a pull request.", "",
          "## Licence and disclaimer", "", "List and metadata: [CC BY 4.0](LICENSE). Scripts: [MIT](LICENSE-CODE).", "",
          "Personal project, maintained by [Hippolyte Mayard](https://hippolytemayard.github.io/). Dataset licences are reported as read on the source page and are not legal advice: check the source before use.", ""]
    pathlib.Path("README.md").write_text("\n".join(R), encoding="utf-8")
    for r in rows: print(r[0], r[1], r[2], r[3])
    print("total main", sum(r[1] + r[2] for r in rows), "sat", sum(r[3] for r in rows))

if __name__ == "__main__":
    main()
