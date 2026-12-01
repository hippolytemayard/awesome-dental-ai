# Open dental imaging datasets

60 entries, 28 read at the source. Search run on 2026-12-01.

**Method.** Two tiers. 'source': the dataset's own page, repository or paper was read (size, access, licence as stated there). 'review': the row comes only from Table 1 of Zhou et al., 'Deep Learning in Dental Image Analysis: A Systematic Review of Datasets, Methodologies, and Emerging Challenges' (arXiv 2510.20634), and still has to be opened.

**Not read:** PMC11633071 (Uribe et al., review of public dental datasets): blocked by a browser check; Individual Ditto dataset pages other than ToothFairy3; Zenodo, OSF and Kaggle licence fields.

Commercial use is given only when the licence was read; 'unclear' means check before use.

## CBCT (17)

| Dataset | Year | Modality | Size | Annotations / task | Licence | Commercial use | Access | Paper | Checked |
|---|---|---|---|---|---|---|---|---|---|
| [CBCT-Report](https://github.com/AImageLab-zip/CBCT-Report) | 2026 | CBCT + reports | 893 reports on 529 ToothFairy3 volumes | Ontology-grounded findings (13 types) | not checked | unclear | public repository | MICCAI 2026 | source |
| [ToothFairy4](https://ditto.ing.unimore.it/toothfairy4) | 2026 | CBCT + reports | 625 cases | Surgical report generation | not stated on index page | unclear | account required | ODIN 2026 | source |
| [GEPAR3D external test set](https://zenodo.org/records/15739014) | 2025 | CBCT | Scans from 2 Polish centres + masks derived from Cui et al. | Tooth segmentation with roots | not checked | unclear | restricted (Zenodo) | MICCAI 2025 | source |
| [MMDental](https://www.nature.com/articles/s41597-025-05398-7) | 2025 | CBCT + medical records | 660 patients | Records, diagnoses, follow-ups | not checked | unclear | – | Scientific Data 2025 | source |
| [STS-3D-Tooth](https://zenodo.org/records/10597292) | 2025 | CBCT | 148,400 unlabelled scans + 8,800 masks (paper figures; slices, not volumes, to confirm) *A Hugging Face mirror describes 371 volumes, 32 labelled.* | Tooth segmentation, semi-supervised | CC BY 4.0 per a Hugging Face mirror; Zenodo record to check | unclear | open (Zenodo) | Scientific Data 2025 | source |
| [ToothFairy3](https://ditto.ing.unimore.it/toothfairy3) | 2025 | CBCT | 532 volumes (417 + 63 + 52), 2 scanners | 77 classes: teeth, pulps, canals, bones, sinuses | CC BY-NC-SA 4.0 | no | account required | MICCAI 2026 | source |
| [Pulpy3D](https://ditto.ing.unimore.it/pulpy3d) | 2024 | CBCT | 423 volumes *The review prints 548.* | 19 classes: pulp, root canals, IAN (semantic + instance) | not stated on index page | unclear | account required | MICCAI 2024 | source |
| [ToothFairy2](https://ditto.ing.unimore.it/toothfairy2) | 2024 | CBCT | 480 volumes *The review prints 530.* | 42 maxillofacial classes | not stated on index page | unclear | account required | CVPR 2025; MedIA 2026 | source |
| [ToothFairy](https://ditto.ing.unimore.it/toothfairy) | 2023 | CBCT | 153 dense + 290 sparse volumes *The review prints 347.* | Inferior alveolar canal | not stated on index page | unclear | account required | IEEE TMI 2024 | source |
| [Cui et al. multi-centre CBCT](https://github.com/ErdanC/Tooth-and-alveolar-bone-segmentation-from-CBCT) | 2022 | CBCT | 50 raw scans released (the review prints 150) | Tooth and alveolar bone segmentation | non-commercial academic use | no | application form | Nature Communications 2022 | source |
| [Maxillo](https://ditto.ing.unimore.it/maxillo) | 2022 | CBCT | 91 dense + 256 sparse volumes | Inferior alveolar canal | not stated on index page | unclear | account required | CVPR 2022; IEEE Access 2022 | source |
| STS 2023 / 2024 / 2025 challenge data | 2025 | CBCT + panoramic (2023-24), CBCT + IOS (2025) | 580 + 6,500 (2023); 350 + 2,400 (2024); 780 (2025) | Tooth and pulp segmentation, CBCT-IOS registration | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Sehar et al. | 2025 | CBCT | 105 volumes | Tooth segmentation | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Liang et al. | 2024 | CBCT | 300 volumes | Tooth and pulp / root canal segmentation | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| NKUT | 2024 | CBCT | 133 volumes | Tooth and alveolar bone segmentation | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| CTooth | 2022 | CBCT | 22 volumes | Tooth segmentation | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| [CTooth+](https://link.springer.com/chapter/10.1007/978-3-031-17027-0_7) | 2022 | CBCT | 168 volumes | Tooth segmentation | not checked | unclear | – | DALI workshop 2022 | review |

## Panoramic (17)

| Dataset | Year | Modality | Size | Annotations / task | Licence | Commercial use | Access | Paper | Checked |
|---|---|---|---|---|---|---|---|---|---|
| [DVCT](https://github.com/ShanghaiTech-IMPACT/DVCTNet) | 2025 | Panoramic + intraoral verification | 2,000 images | Caries, dual-verified | non-commercial academic use | no | application form | MICCAI 2025 | source |
| [MMOral](https://arxiv.org/abs/2509.09254) | 2025 | Panoramic + text | 20,563 images, 1.3M instruction instances | VLM instruction data and benchmark | not checked | unclear | – | NeurIPS 2025 D&B | source |
| [OralXrays-9](https://github.com/Binz-Chan/CVPR2025_OralXrays-9) | 2025 | Panoramic | hospital-scale (count not read) | 9 anomaly classes, detection | not checked | unclear | public repository | CVPR 2025 | source |
| [STS-2D-Tooth](https://zenodo.org/records/10597292) | 2025 | Panoramic | 4,000 images, 900 masks (children and adults) | Tooth segmentation, semi-supervised | Zenodo record to check | unclear | open (Zenodo) | Scientific Data 2025 | source |
| [TED](https://huggingface.co/datasets/Bryceee/TED) | 2024 | Panoramic | 12,451 images (10k train / 2.45k test), 23 GB | Detection, segmentation | MIT (Hugging Face tag) | yes, per tag | open | T-Mamba | source |
| [DENTEX](https://huggingface.co/datasets/ibrahimhamamci/DENTEX) | 2023 | Panoramic | 3,903 images incl. 1,571 unlabelled (review count) *Treat as non-commercial until clarified.* | Quadrant, enumeration, diagnosis boxes | CONFLICT: paper says CC BY, Hugging Face card says CC BY-NC-SA 4.0 | unclear | open | arXiv 2305.19112 | source |
| DentalDS | 2025 | Panoramic | 2,583 images | Pediatric dental development staging | not checked | unclear | – | MICCAI 2025 (per review) | review |
| PerioDet benchmark | 2025 | Panoramic | large-scale (count not read) *Listed from the MICCAI 2025 paper title; dataset page not read.* | Apical periodontitis detection | not checked | unclear | – | MICCAI 2025 | review |
| TRPR | 2025 | Panoramic + text | 8,029 images | Image-text pretraining | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| [Dental OPG X-ray / LMCD-OR](https://pmc.ncbi.nlm.nih.gov/articles/PMC11479543/) | 2024 | Panoramic | 232 images | Lesion detection and classification | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Kaggle / community panoramic sets | 2024 | Panoramic | Loop 598; Pivoshenko 116; Silvres 13,932; Seifossadat 29,591; Ali 8,188; OPG Kennedy 622; Arya 70 and 335; Dental Radiography Team 1,272; Brahmi & Jdey 107 *Community uploads: provenance and licence vary, check each one.* | Mixed: segmentation, lesion detection, classification | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Li et al. multi-hospital | 2024 | Panoramic | 6,536 images | Lesion detection and classification | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| DC1000 | 2023 | Panoramic + bitewing | 2,986 images | Caries segmentation | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Dong et al. | 2023 | Panoramic | 673 images | Maturity staging | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| [MLUA](https://github.com/Zzz512/MLUA) | 2023 | Panoramic | 1,000 images | Caries segmentation | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Pediatric panoramic (Zhang et al.) | 2023 | Panoramic | 100 images | Caries segmentation, disease detection | not checked | unclear | – | Scientific Data 2023 | review |
| TDD (Tufts Dental Database) | 2021 | Panoramic | 1,000 images | Tooth segmentation, multimodal labels | not checked | unclear | – | IEEE JBHI 2021 | review |

## Periapical / bitewing (4)

| Dataset | Year | Modality | Size | Annotations / task | Licence | Commercial use | Access | Paper | Checked |
|---|---|---|---|---|---|---|---|---|---|
| PRAD-10K | 2025 | Periapical | 10,000 images | Anatomy-level segmentation, instruments | not checked | unclear | – | MICCAI 2025 | review |
| Root Disease X-Ray | 2024 | Periapical | 6,578 images | Disease classification | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Tooth decay | 2024 | Periapical + photos | 8,579+ images | Lesion classification | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Dental X-Ray (Rad et al.) | 2016 | Periapical (table) / panoramic (text) | 120 images | Caries detection | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |

## Cephalometric (5)

| Dataset | Year | Modality | Size | Annotations / task | Licence | Commercial use | Access | Paper | Checked |
|---|---|---|---|---|---|---|---|---|---|
| [CephaAdoAdu46 / 201](https://github.com/ShanghaiTech-IMPACT/CeLDA_plus) | 2026 | Lateral cephalogram | 2,950 images, 46 and 201 landmarks | Landmarks | non-commercial academic use | no | application form | MedIA 2026 | source |
| [CephAdoAdu](https://github.com/ShanghaiTech-IMPACT/CeLDA/) | 2024 | Lateral cephalogram | 1,000 images (500 adult, 500 adolescent), 10 landmarks | Landmarks | non-commercial academic use | no | application form | MICCAI 2024 | source |
| [Aariz](https://arxiv.org/abs/2302.07797) | 2023 | Lateral cephalogram | 1,000 images, 29 landmarks, 7 devices | Landmarks, CVM stage | not checked | unclear | – | arXiv 2302.07797 | source |
| [CL-Detection 2023](https://cl-detection2023.grand-challenge.org/) | 2023 | Lateral cephalogram | 600 images, 38 landmarks, 3 centres | Landmarks | CC BY-NC-ND per the challenge paper | no | challenge site | arXiv 2409.15834 | source |
| ISBI 2015 cephalometric | 2015 | Lateral cephalogram | 400 images, 19 landmarks | Landmarks | CC BY-SA 4.0 per the CL-Detection paper | yes, share-alike (to confirm) | – | ISBI 2015 challenge | source |

## Intraoral scans (7)

| Dataset | Year | Modality | Size | Annotations / task | Licence | Commercial use | Access | Paper | Checked |
|---|---|---|---|---|---|---|---|---|---|
| [Bite2Text](https://ditto.ing.unimore.it/bite2text) | 2026 | IOS + photos + reports | 1,000 patients | Orthodontic report generation | not stated on index page | unclear | account required | ECCV 2026; ODIN 2026 | source |
| [Bits2Bites](https://ditto.ing.unimore.it/bits2bites) | 2025 | IOS | 200 paired upper/lower scans | Occlusion classes | not stated on index page | unclear | account required | ODIN 2025 | source |
| [Tooth Alignment (CLIK-Diffusion)](https://github.com/ShanghaiTech-IMPACT/CLIK-Diffusion) | 2025 | 3D tooth models | 1,955 validated sets | Tooth alignment | non-commercial academic use | no | application form | MedIA 2025 | source |
| [Teeth3DS+](https://osf.io/xctdy/) | 2023 | IOS | 1,800 scans, 900 patients; 340 scans with landmarks | Per-vertex FDI labels, instances, 6 landmark classes | website is CC BY-SA 4.0; dataset licence to check on OSF | unclear | open (OSF) | arXiv 2210.06094 | source |
| [3D-IOSSeg](https://github.com/MIVRC/Fast-TGCN-Pytorch-main) | 2024 | IOS | 440 scans (the review); 90 labelled per another paper *Counts disagree between sources.* | Tooth segmentation | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| IO150K | 2024 | IOS + photos | 150K | Tooth segmentation | not checked | unclear | – | CVPR 2024 (Teeth-SEG) | review |
| Orthodontic Dental Dataset | 2024 | IOS | 1,060 scans | Tooth segmentation, landmarks | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |

## Intraoral photos and video (7)

| Dataset | Year | Modality | Size | Annotations / task | Licence | Commercial use | Access | Paper | Checked |
|---|---|---|---|---|---|---|---|---|---|
| [IOP-Compass](https://ditto.ing.unimore.it/iop-compass) | 2026 | Intraoral photos | 5,000 photos, 1,000 patients | View labels, tooth instance masks with FDI numbers | not stated on index page | unclear | account required | ODIN 2026 | source |
| [AlphaDent](https://arxiv.org/abs/2507.22512) | 2025 | DSLR intraoral photos | 1,200+ images, 295 patients | Instance segmentation, pathology | 'open license' per the paper, name not read | unclear | – | arXiv 2507.22512 | source |
| [Annotated intraoral caries dataset](https://www.nature.com/articles/s41597-025-05647-9) | 2025 | Intraoral photos | 6,313 images (review: Faizan Ahmed) *Match between the review row and this paper to confirm.* | Caries detection | not checked | unclear | – | Scientific Data 2025 | review |
| FDTooth | 2025 | CBCT + intraoral photos | 241 cases | Fenestration and dehiscence detection | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Huang et al. | 2025 | Intraoral photos | 2,210 images | Tooth crack detection | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Dental Anatomy | 2024 | Intraoral photos | 724 images | Tooth detection | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| Vident-lab | 2022 | Dental video | 1,000 | Tooth segmentation, video enhancement | not checked | unclear | – | MICCAI 2022 | review |

## Multimodal (3)

| Dataset | Year | Modality | Size | Annotations / task | Licence | Commercial use | Access | Paper | Checked |
|---|---|---|---|---|---|---|---|---|---|
| [Benchmark multimodal oro-dental dataset](https://arxiv.org/abs/2511.04948) | 2025 | IOS + radiographs + text | 8.7K check-ups, 50K images | VLM benchmark | not checked | unclear | – | arXiv 2511.04948 | review |
| [Multimodal Dental Dataset](https://pmc.ncbi.nlm.nih.gov/articles/PMC11603170/) | 2024 | CBCT (8) + panoramic (329) | 337 | Multimodal learning | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
| PubMedVision (dental subset) | 2024 | Various | 14,212 dental images | Image-text pretraining | not checked | unclear | – | Zhou et al. 2025 review, Table 1 | review |
