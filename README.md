# Awesome Dental AI [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of machine learning research for dental and maxillofacial imaging: papers organised by imaging modality and task, open datasets with their licences, models, challenges and research groups.

161 papers · 60 datasets · MICCAI 2020–2026, MIDL 2020–2026 and selected conferences and journals.

## Contents

- [Papers by topic](#papers-by-topic)
- [Datasets](#datasets)
- [Models and benchmarks](#models-and-benchmarks)
- [Challenges](#challenges)
- [Reviews](#reviews)
- [Browse by venue](#browse-by-venue)
- [Methodology and contributing](#methodology-and-contributing)

## Papers by topic

The five most recent entries are shown for each topic; the linked page has the full list, grouped by task.

### CBCT

- Cross-Surface Representation Learning for Accurate Gingiva Prediction in CBCT. MICCAI 2026
- Diff-SABR: Diffusion-Based Symmetry-Aware Reconstruction of Alveolar Bone Defects from CBCT. MICCAI 2026
- Robust Tooth Segmentation Under Orthodontic CBCT: A Metal Artifact-Aware Approach. MICCAI 2026
- [ToothFairy3: Scaling CBCT Maxillofacial Segmentation to 77 Classes with U-Mamba2](https://iris.unimore.it/handle/11380/1405369). MICCAI 2026
- [LEEWAY: Same Anatomy, Same Score, Different Verdict Using Paired Falsification Tests in Dental CBCT](https://papers.miccai.org/miccai-2026-sat/paper/MLMI_065.pdf). MLMI @ MICCAI 2026

[All 41 papers →](topics/cbct.md)

### Panoramic radiographs

- DentMamba: An Anatomy-Aware Global-Local Hybrid Network for Large-Scale Multi-class Dental Disease Detection. MICCAI 2026
- [Anatomy-Constrained Duplication Loss for Tooth Detection in Panoramic Radiographs](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_028.pdf). ODIN @ MICCAI 2026
- OralXrays-9: Towards Hospital-Scale Panoramic X-ray Anomaly Detection via Personalized Multi-Object Query-Aware Mining. CVPR 2025 · [code](https://github.com/Binz-Chan/CVPR2025_OralXrays-9)
- Adapting Foundation Model for Dental Caries Detection with Dual-View Co-Training. MICCAI 2025 · [code](https://github.com/ShanghaiTech-IMPACT/DVCTNet)
- PerioDet: Large-Scale Panoramic Radiograph Benchmark for Clinical-Oriented Apical Periodontitis Detection. MICCAI 2025

[All 15 papers →](topics/panoramic.md)

### Periapical, bitewing and other radiographs

- PRAD: Periapical Radiograph Analysis Dataset and Benchmark Model Development. MICCAI 2025
- A Novel AI-Powered Radiographic Analysis Surpasses Specialists in Stage II–IV Periodontitis Detection: A Multicenter Diagnostic Study. npj Digital Medicine 2025
- [Interpretable and Interactive Deep Multiple Instance Learning for Dental Caries Classification in Bitewing X-rays](https://proceedings.mlr.press/v172/). MIDL 2022

[All 3 papers →](topics/intraoral-radiographs.md)

### Cephalometry

- Cervical Vertebral Maturation Staging from a Continuous Perspective. MICCAI 2026
- OrthoFlow: Decoupled Landmark Prediction and Image Synthesis for Orthodontic Treatment Outcome Visualization. MICCAI 2026
- CeLDA+: Prototypical Learning for Age-Robust Cephalometric Landmark Detection. Medical Image Analysis 2026 · [code](https://github.com/ShanghaiTech-IMPACT/CeLDA_plus)
- [Automatic Cephalometric Landmark Localization on CBCT-Derived Digitally Reconstructed Radiographs for Skeletal Malocclusion Classification](https://arxiv.org/abs/2608.16535). ODIN @ MICCAI 2026
- Contour Makes It Stronger: Cross-Domain Cephalometric Landmark Detection Based on Contour Priors. MICCAI 2025

[All 9 papers →](topics/cephalometry.md)

### Intraoral scans and 3D dental models

- [Photo-Guided Tooth Segmentation on 3D Oral Scan Model](https://cvpr.thecvf.com/virtual/2026/poster/36682). CVPR 2026
- CrownFusion: 3D Dental Crown Generation Using Geometry Images and Latent Diffusion. MICCAI 2026
- DentalPSAM: Lifting SAM to Dental Plaque Segmentation with Hybrid 2D-3D Knowledge Fusion. MICCAI 2026
- Dual-Stage Course-to-Fine Tooth Alignment Framework with Decoupled Position, Orientation and Shape Features. MICCAI 2026
- From Geometry to Clinic: A Physics-Aware Evaluation Framework and Benchmark for Automated Dental Crown Design. MICCAI 2026

[All 39 papers →](topics/intraoral-scans.md)

### Intraoral photos, video and ultrasound

- ARCH-Net: Aligned 3D Teeth Reconstruction via Counterfactual-Enhanced Hierarchical Framework. MICCAI 2026
- [A Public Dataset for Tooth Segmentation in Multi-View Intraoral Photographs](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_024.pdf). ODIN @ MICCAI 2026
- [Comparing Pretraining Strategies for Intra-Oral Image Analysis Under Limited Annotation Budgets](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_004.pdf). ODIN @ MICCAI 2026
- OralSAM: One-shot Segmentation for Intraoral Ultrasound Videos with Adaptive Feature Correlation and Self-prompting Strategy. MICCAI 2025
- [Teeth-SEG: An Efficient Instance Segmentation Framework for Orthodontic Treatment based on Multi-Scale Aggregation and Anthropic Prior Knowledge](https://openaccess.thecvf.com/content/CVPR2024/html/Zou_Teeth-SEG_An_Efficient_Instance_Segmentation_Framework_for_Orthodontic_Treatment_based_CVPR_2024_paper.html). CVPR 2024

[All 9 papers →](topics/photos-video.md)

### Multimodal registration and fusion

- Keypoint Correspondence Learning for CBCT–IOS Registration. MICCAI 2026
- Towards the Digital Dental Models: High-Fidelity CBCT-to-IOS Fusion via Anatomy-Aware Geometric Transformers. MICCAI 2026
- [Inside the Preparation: Multimodal CBCT–Intraoral Scan Fusion for Dental Preparations](https://papers.miccai.org/miccai-2026-sat/paper/MWM_001.pdf). MWM @ MICCAI 2026
- [Registration of 2D intraoral radiographs to 3D CBCT using modality-specific encoding](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_003.pdf). ODIN @ MICCAI 2026
- Best of Both Modalities: Fusing CBCT and Intraoral Scan Data into a Single Tooth Image. MICCAI 2024

[All 5 papers →](topics/registration-fusion.md)

### Vision-language models and report generation

- Do Multimodal LLMs Understand Intraoral Dental Data? Dataset, Platform, and Baselines. ECCV 2026
- [IOSVLM: A 3D Vision-Language Model for Unified Dental Diagnosis from Intraoral Scans](https://arxiv.org/abs/2603.16781). MICCAI 2026
- [OPGAgent: An Agent for Auditable Dental Panoramic X-ray Interpretation](https://arxiv.org/abs/2603.00462). MICCAI 2026
- [Ontology-Grounded Structured Prediction for Dental CBCT Reporting](https://iris.unimore.it/handle/11380/1411068). MICCAI 2026 · [code](https://github.com/AImageLab-zip/CBCT-Report)
- [TSegAgent: Zero-Shot Tooth Segmentation via Geometry-Aware Vision-Language Agents](https://arxiv.org/abs/2603.19684). MICCAI 2026

[All 15 papers →](topics/vision-language.md)

### Maxillofacial surgery, TMJ and craniofacial

- [AI-Based Maxillofacial Workflows Automated in 3D Slicer: Cross-Modal Registration, VFACE Facial Analysis, and Predictive Surgical Planning](https://papers.miccai.org/miccai-2026-sat/paper/CLIP_002.pdf). CLIP @ MICCAI 2026
- [Unsupervised Adaptation of 3D CT Foundation Models for 3D CBCT Segmentation](https://papers.miccai.org/miccai-2026-sat/paper/EMA_023.pdf). EMA @ MICCAI 2026
- [Self-Supervised Vision Transformers for CBCT-Based Detection of Temporomandibular Joint Osteoarthritis](https://papers.miccai.org/miccai-2026-sat/paper/MI4MedFM_015.pdf). MI4MedFM @ MICCAI 2026
- Anatomically Consistent TMJ Disc Segmentation via Semantic Anchoring and Clinical Priors. MICCAI 2026
- OsteoFlow: Lyapunov-Guided Flow Distillation for Predicting Bone Remodeling after Mandibular Reconstruction. MICCAI 2026

[All 25 papers →](topics/maxillofacial-tmj.md)

## Datasets

| Modality | Datasets | Examples |
|---|---|---|
| CBCT | 17 | CBCT-Report, ToothFairy4, GEPAR3D external test set |
| Panoramic | 17 | DVCT, MMOral, OralXrays-9 |
| Periapical / bitewing | 4 | PRAD-10K, Root Disease X-Ray, Tooth decay |
| Cephalometric | 5 | CephaAdoAdu46 / 201, CephAdoAdu, Aariz |
| Intraoral scans | 7 | Bite2Text, Bits2Bites, Tooth Alignment (CLIK-Diffusion) |
| Intraoral photos and video | 7 | IOP-Compass, AlphaDent, Annotated intraoral caries dataset |
| Multimodal | 3 | Benchmark multimodal oro-dental dataset, Multimodal Dental Dataset, PubMedVision (dental subset) |

[Full table with size, annotations, licence and access →](datasets.md)

## Models and benchmarks

- [MMOral / OralGPT](https://arxiv.org/abs/2509.09254): Panoramic X-ray instruction dataset, benchmark and VLM (NeurIPS 2025 D&B)
- [OralGPT-Omni](https://arxiv.org/abs/2511.22055): Dental multimodal LLM across imaging types; TRACE-CoT reasoning dataset and MMOral-Uni benchmark
- [OralGPT-Plus](https://arxiv.org/abs/2603.06366): Agentic VLM with visual tools for panoramic analysis; MMOral-X benchmark
- [T-Mamba](https://arxiv.org/abs/2404.01065): Unified 2D and 3D tooth segmentation with a Vision Mamba backbone; introduces the TED3 panoramic dataset
- [DentalVLM](https://github.com/CDchenlin/DentalVLM): Code of 'Prompting Vision-Language Models for Dental Notation Aware Abnormality Detection' (MICCAI 2024)
- [U-Mamba2 / U-Mamba2-SSL](https://arxiv.org/abs/2509.12069): CBCT segmentation models, ToothFairy3 and STSR 2025 entries
- [ToothSeg](https://github.com/MIC-DKFZ/ToothSeg): CBCT tooth instance segmentation and numbering, code and models
- [CephViT](https://arxiv.org/abs/2608.16535): Cephalometric landmark model (ODIN 2026)

[More, with research groups →](resources.md)

## Challenges

- [3DTeethSeg'22](https://arxiv.org/abs/2305.18277)
- [3DTeethLand (MICCAI 2024)](https://arxiv.org/abs/2512.08323)
- [STS 2023](https://arxiv.org/abs/2407.13246)
- [ODIN 2026 (ToothFairy4, Bite2Text)](https://odin2026.grand-challenge.org/)
- ToothFairy series, Bits2Bites and Bite2Text data: [Ditto portal](https://ditto.ing.unimore.it/)

## Reviews

- [Deep Learning in Dental Image Analysis: A Systematic Review of Datasets, Methodologies, and Emerging Challenges](https://arxiv.org/abs/2510.20634). Zhou et al., arXiv 2025
- [Deep Learning Techniques for Automatic Lateral X-ray Cephalometric Landmark Detection: Is the Problem Solved?](https://arxiv.org/abs/2409.15834). arXiv 2024

## Browse by venue

| Venue | Dental papers | Adjacent | Workshop and challenge papers |
|---|---|---|---|
| [MICCAI 2026](venues/miccai-2026.md) | 21 | 4 | 40 |
| [MICCAI 2025](venues/miccai-2025.md) | 16 | 3 | – |
| [MICCAI 2024](venues/miccai-2024.md) | 15 | 2 | – |
| [MICCAI 2023](venues/miccai-2023.md) | 12 | 2 | – |
| [MICCAI 2022](venues/miccai-2022.md) | 4 | 2 | – |
| [MICCAI 2021](venues/miccai-2021.md) | 3 | 3 | – |
| [MICCAI 2020](venues/miccai-2020.md) | 3 | 0 | – |
| [MIDL, other conferences and journals](venues/other-venues.md) | | | |

## Methodology and contributing

Every entry is a record in `data/*.yaml`; the pages are generated by `scripts/build.py`. [METHODOLOGY.md](METHODOLOGY.md) describes the scope and how each venue was searched. To add a paper or correct an entry, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

List and metadata: [CC BY 4.0](LICENSE). Scripts: [MIT](LICENSE-CODE). Maintained by [Hippolyte Mayard](https://hippolytemayard.github.io/) as a personal project.
