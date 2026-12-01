"""Deterministic keyword sweep of a papers.miccai.org index page.
Usage: python scripts/sweep_miccai.py https://papers.miccai.org/miccai-2026/ data/miccai-2026.yaml
Prints every title matching a keyword and flags those missing from the YAML."""
import re, sys, html, urllib.request, yaml

KW = r"tooth|teeth|dental|dentition|dentist|cbct|cone[- ]beam|panoramic|\bopg\b|intra-?oral|\bios\b|cephalo|mandib|\bjaw|tmj|\btmd\b|temporomandib|caries|periodont|periapical|orthodon|gingiv|\boral\b|maxillo|craniofacial|orthognath|root canal|\bpulp|crown|occlus|\bfdi\b|alveolar|endodont|implant|bitewing"

def main(url, yml):
    raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})).read().decode("utf-8", "ignore")
    titles = {html.unescape(t).strip() for t in re.findall(r"title\s*=\s*\{\s*\{\s*(.*?)\s*\}\s*\}", raw, flags=re.S)}
    known = yaml.safe_load(open(yml, encoding="utf-8"))
    have = {p["title"].lower() for p in known["main_conference"]} | {t.lower() for t in known["excluded_keyword_only"]}
    hits = sorted(t for t in titles if re.search(KW, t, flags=re.I))
    print(f"{len(titles)} titles in index, {len(hits)} keyword hits")
    for t in hits:
        print(("     " if t.lower() in have else "NEW  ") + t)

if __name__ == "__main__":
    main(*sys.argv[1:3])
