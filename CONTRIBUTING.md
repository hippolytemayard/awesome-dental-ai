# Contributing

Corrections and additions are welcome.

1. Edit the relevant file in `data/` (one YAML file per edition or scope). Do not edit `README.md`, `datasets.md`, `resources.md`, `METHODOLOGY.md`, `topics/` or `venues/`: they are generated.
2. Run `pip install -r requirements.txt` then `python scripts/build.py`.
3. Open a pull request with the source that supports the entry (paper page, proceedings index, dataset page).

## Rules for entries

- Public sources only, with a link that anyone can open.
- Facts only: title, authors, venue, modality, task, data, code, licence. No ranking, no opinion.
- Use the exact title from the proceedings.
- For datasets, report the licence as written on the source page. If it is not stated, write `not stated`.
- If a field is uncertain, add the matching flag (`title_check`, `modality_check`, `scope_check`) instead of guessing.
- `scope: core` is teeth and oral imaging. `scope: adjacent` is TMJ, maxillofacial surgery and craniofacial work.
- `modality` and `task` decide the topic page and the task section of an entry (rules in `scripts/build.py`).

## Checking coverage

`python scripts/sweep_miccai.py <index-url> data/miccai-YYYY.yaml` runs a keyword search on a MICCAI paper index and prints titles that are missing from the YAML file.
