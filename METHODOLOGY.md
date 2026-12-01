# Methodology

[Back to the index](README.md)

## Scope

Machine learning for dental and oral imaging: CBCT, panoramic, periapical, bitewing and cephalometric radiographs, intraoral scans, intraoral photographs and video. Work on the temporomandibular joint, maxillofacial surgery and craniofacial anatomy is listed as an adjacent topic. Generic CBCT reconstruction or CBCT-to-CT synthesis for radiotherapy is out of scope.

## Conventions

- Entries carry facts only: title, authors, venue, modality, task, data, code, licence. There is no ranking.
- Titles are taken from the proceedings.
- Topic and task are assigned from the modality and task fields in `data/`, with the rules in `scripts/build.py`.
- A † marks an entry with one field (usually the modality) inferred from the title and not yet confirmed at the source.

## Coverage by venue

| Venue | How it was searched |
|---|---|
| MICCAI 2026 | Full main-conference index and satellite-event index screened by title. |
| MICCAI 2025 | Full main-conference index screened by title. Workshop papers are not listed individually. |
| MICCAI 2024 | Full main-conference index screened by title. Workshop papers are not listed individually. |
| MICCAI 2023 | Full paper index screened by title. Authors are added where the paper page was opened. |
| MICCAI 2022 | Full paper index screened by title. Authors and paper pages added for the dental entries. |
| MICCAI 2021 | Full paper index (531 papers) screened by title. Authors not yet added. |
| MICCAI 2020 | Partial: no open paper index for this edition. The entries are a lower bound. |
| MIDL 2020–2026 | All seven PMLR volumes (v121, v143, v172, v227, v250, v301, v315) screened by title. Short papers are not covered. |
| Other conferences and journals | Seed list built from research-group publication pages and searches. Not exhaustive. |

Last search: 2026-12-01. Papers are screened by title, so a dental paper whose title does not say so can be missing.

## Search keywords

tooth, teeth, dental, dentition, CBCT, cone-beam, panoramic, OPG, intraoral, IOS, cephalometric, mandible, mandibular, jaw, TMJ, temporomandibular, caries, periodontal, periapical, orthodontic, gingiva, oral, maxillofacial, craniofacial, orthognathic, root canal, pulp, crown, occlusion, FDI, alveolar, endodontic.

## Datasets

Each row says how it was checked. `source`: size, access and licence were read on the dataset page, repository or paper. `review`: the row comes from Table 1 of Zhou et al., 'Deep Learning in Dental Image Analysis: A Systematic Review of Datasets, Methodologies, and Emerging Challenges' (arXiv 2510.20634), and the source page has not been opened yet.

Not read yet: the review of public dental datasets PMC11633071; the Scientific Data pages of MMDental and the intraoral caries dataset; OSF and Kaggle licence fields.

## Checking coverage

`python scripts/sweep_miccai.py <index-url> data/miccai-YYYY.yaml` runs a keyword search on a MICCAI paper index and prints the titles missing from the data file.

† One field of this entry is inferred and not yet confirmed at the source.
