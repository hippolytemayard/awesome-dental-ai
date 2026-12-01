# MICCAI 2026 — dental AI papers

Strasbourg, France. Search run on 2026-12-01. Index: https://papers.miccai.org/miccai-2026/

**Coverage.** Title screening of the full main-conference index (BibTeX list) and of the satellite-events index, with the keyword list below. Screening was done by reading the index in chunks, not by a deterministic text search: run scripts/sweep_miccai.py to confirm completeness.

## Main conference — core dental (21)

| Modality | Task | Paper | First author | Ref | Links |
|---|---|---|---|---|---|
| CBCT | Surface prediction | Cross-Surface Representation Learning for Accurate Gingiva Prediction in CBCT | Lanzhuju Mei et al. | LNCS 16889 | – |
| CBCT | Generation / reconstruction | Diff-SABR: Diffusion-Based Symmetry-Aware Reconstruction of Alveolar Bone Defects from CBCT | Ho Yoon Choi et al. | LNCS 16889 | – |
| CBCT | Structured reporting | Ontology-Grounded Structured Prediction for Dental CBCT Reporting | Luca Lumetti et al. | LNCS 16878 | [record](https://iris.unimore.it/handle/11380/1411068) · [code](https://github.com/AImageLab-zip/CBCT-Report) |
| CBCT | Segmentation | Robust Tooth Segmentation Under Orthodontic CBCT: A Metal Artifact-Aware Approach | SeungKwan Jo et al. | LNCS 16883 | – |
| CBCT | Segmentation | ToothFairy3: Scaling CBCT Maxillofacial Segmentation to 77 Classes with U-Mamba2 | Luca Lumetti et al. | LNCS 16883 | [record](https://iris.unimore.it/handle/11380/1405369) · [related code](https://github.com/zhiqin1998/UMamba2) |
| CBCT + IOS | Registration / fusion | Keypoint Correspondence Learning for CBCT–IOS Registration | Jeonglok Park et al. | LNCS 16889 | – |
| CBCT + IOS | Registration / fusion | Towards the Digital Dental Models: High-Fidelity CBCT-to-IOS Fusion via Anatomy-Aware Geometric Transformers | Hanqing Zhou et al. | LNCS 16889 | – |
| Crown meshes | Benchmark / evaluation | From Geometry to Clinic: A Physics-Aware Evaluation Framework and Benchmark for Automated Dental Crown Design | Jiamin Wu et al. | LNCS 16893 | – |
| IOS | Crown generation | CrownFusion: 3D Dental Crown Generation Using Geometry Images and Latent Diffusion | Johan Ziruo Ye et al. | LNCS 16889 | – |
| IOS | Tooth alignment | Dual-Stage Course-to-Fine Tooth Alignment Framework with Decoupled Position, Orientation and Shape Features | Xiaoxian Jin et al. | LNCS 16889 | – |
| IOS | VLM diagnosis | IOSVLM: A 3D Vision-Language Model for Unified Dental Diagnosis from Intraoral Scans | Huimin Xiong et al. | LNCS 16879 | [arXiv](https://arxiv.org/abs/2603.16781) |
| IOS | Orthodontic outcome generation | OrthoMorphNet: Alignment-Guided Hierarchical Morphological Synthesis of Post-orthodontic Dentition and Gingiva | Ji Yong Han et al. | LNCS 16889 | – |
| IOS | Surface repair | SS-IoSR: Self-supervised Intraoral Scans Repair | Manel Farhat et al. | LNCS 16880 | – |
| IOS | Segmentation / agent | TSegAgent: Zero-Shot Tooth Segmentation via Geometry-Aware Vision-Language Agents | Shaojie Zhuang et al. | LNCS 16879 | [arXiv](https://arxiv.org/abs/2603.19684) |
| IOS | Tooth alignment | Tooth Alignment via Virtual Trajectories with Clinical Constraints | SeungKwan Jo et al. | LNCS 16889 | – |
| IOS (textured) | Segmentation | DentalPSAM: Lifting SAM to Dental Plaque Segmentation with Hybrid 2D-3D Knowledge Fusion | Haoning Jiang et al. | LNCS 16883 | – |
| Intraoral photos | 3D reconstruction | ARCH-Net: Aligned 3D Teeth Reconstruction via Counterfactual-Enhanced Hierarchical Framework | Qingxin Deng et al. | LNCS 16889 | – |
| Lateral cephalogram | Classification / staging | Cervical Vertebral Maturation Staging from a Continuous Perspective | Kush Mahajan et al. | LNCS 16887 | – |
| Lateral cephalogram | Generation | OrthoFlow: Decoupled Landmark Prediction and Image Synthesis for Orthodontic Treatment Outcome Visualization | Leyuan Wang et al. | LNCS 16890 | – |
| Panoramic | Detection | DentMamba: An Anatomy-Aware Global-Local Hybrid Network for Large-Scale Multi-class Dental Disease Detection | Kang Zhang et al. | LNCS 16885 | – |
| Panoramic | Agent / VLM reporting | OPGAgent: An Agent for Auditable Dental Panoramic X-ray Interpretation | Zhaolin Yu et al. | LNCS 16879 | [arXiv](https://arxiv.org/abs/2603.00462) |

## Main conference — adjacent: TMJ, maxillofacial surgery, craniofacial (4)

| Modality | Task | Paper | First author | Ref | Links |
|---|---|---|---|---|---|
| CT | Outcome prediction | OsteoFlow: Lyapunov-Guided Flow Distillation for Predicting Bone Remodeling after Mandibular Reconstruction | Hamidreza Aftabi et al. | LNCS 16889 | – |
| CT + mesh | Surgical simulation | PINNOCHIO: Physics-Informed Neural Network for Coupled Hyperelastic Interface-Volume Simulation in Orthognathic Surgery | Jungwook Lee et al. | LNCS 16893 | – |
| TMJ MRI | Segmentation | Anatomically Consistent TMJ Disc Segmentation via Semantic Anchoring and Clinical Priors | Dayun Ju et al. | LNCS 16883 | – |
| TMJ MRI | Diagnosis | PoCoLT: Position-Aware Cross-Modal Learning with LLM-Decoupled Hierarchical Reports for TMD Diagnosis | Xinyi Zeng et al. | LNCS 16885 | – |

## ODIN workshop (14)

| ID | Modality | Task | Paper | Links |
|---|---|---|---|---|
| ODIN_001 | CBCT | Segmentation | Teeth2Point: A Two-Stage Dental CBCT ROI-to-Point Segmentation Framework | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_001.pdf) |
| ODIN_003 | Intraoral X-ray + CBCT | Registration | Registration of 2D intraoral radiographs to 3D CBCT using modality-specific encoding | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_003.pdf) |
| ODIN_004 | Intraoral images | Pretraining | Comparing Pretraining Strategies for Intra-Oral Image Analysis Under Limited Annotation Budgets | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_004.pdf) |
| ODIN_005 | Panoramic | Landmarks | AI-Based Landmark Detection for Condylar Asymmetry Assessment in Patients with Juvenile Idiopathic Arthritis | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_005.pdf) |
| ODIN_006 | CBCT | Landmarks | Attention Voting for 3D Cephalometric Landmark Detection | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_006.pdf) |
| ODIN_007 | CT / surface | Generation | PAINT: Projection-Aware Implicit Neural Transformer for Soft-Tissue Surface Generation in Orthognathic Surgical Planning | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_007.pdf) |
| ODIN_010 | CBCT-derived DRR | Landmarks | Automatic Cephalometric Landmark Localization on CBCT-Derived Digitally Reconstructed Radiographs for Skeletal Malocclusion Classification | [arXiv](https://arxiv.org/abs/2608.16535) · [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_010.pdf) |
| ODIN_016 | CBCT + text | Retrieval | Diagnosis-Aware Multimodal Retrieval for Paired CBCT Scans and Clinical Notes | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_016.pdf) |
| ODIN_021 | CBCT | Classification | From TMJ Localization to Detection of Osteoarthritic Features: An Anatomically Guided 3D Deep Learning Pipeline for Cone-Beam CT | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_021.pdf) |
| ODIN_022 | CBCT | Metal artifact reduction | CI-MAS: Clinically Informed Restoration-Configuration Simulation for Dental CBCT Metal Artifact Reduction | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_022.pdf) |
| ODIN_024 | Intraoral photos | Dataset / segmentation | A Public Dataset for Tooth Segmentation in Multi-View Intraoral Photographs | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_024.pdf) |
| ODIN_025 | CBCT + text | Report generation | Fluency Is Not Faithfulness: Diagnosing and Repairing Confabulation in LLM Report Generation on ToothFairy4 CBCT | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_025.pdf) |
| ODIN_028 | Panoramic | Detection | Anatomy-Constrained Duplication Loss for Tooth Detection in Panoramic Radiographs | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_028.pdf) |
| ODIN_030 | CBCT | Arch curve detection | Automated Dental Arch Curve Detection from CBCT: A Geometric and Learning-Based Platform | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_030.pdf) |

## Challenges

| Challenge | Task | Site | Data |
|---|---|---|---|
| ToothFairy4 (ODIN 2026, Task 1) | CBCT volume in, maxillofacial / surgical report out | [site](https://odin2026.grand-challenge.org/) | [data](https://ditto.ing.unimore.it/) |
| Bite2Text (ODIN 2026, Task 2) | Intraoral scans + intraoral photographs in, orthodontic report out | [site](https://odin2026.grand-challenge.org/) | [data](https://ditto.ing.unimore.it/) |
| STS 2026 | Semi-supervised CBCT tooth / root-canal segmentation, CBCT–IOS registration, CBCT-to-clinical-record prediction (tasks inferred from the challenge paper titles) | [site](https://nixy495.github.io/miccai2026/) | – |

### Challenge papers (21)

| ID | Paper | Links |
|---|---|---|
| ODIN_challenges_001 | Registration Teaches Registration: Transform-Derived Crown Guidance for Semi-Supervised CBCT–IOS Alignment | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_001.pdf) |
| ODIN_challenges_002 | Geometry-Guided Identity Correction for Semi-Supervised CBCT Tooth and Root-Canal Segmentation | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_002.pdf) |
| ODIN_challenges_003 | Handedness-Aware Cross-Attention SVD for Multimodal Dental Registration | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_003.pdf) |
| ODIN_challenges_004 | Landmark-Guided Coarse-to-Fine Registration of Intraoral Scans and Cone-Beam CT | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_004.pdf) |
| ODIN_challenges_006 | DentSAFER: Action-Aware Field Retrieval for Structured Dental CBCT Reporting | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_006.pdf) |
| ODIN_challenges_007 | Clinically Guided Rendering for Orthodontic Report Generation | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_007.pdf) |
| ODIN_challenges_008 | Seeing the Bite: Learned Cross-Arch Occlusion Grounding for Orthodontic Report Generation from Intraoral Scans and Photographs | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_008.pdf) |
| ODIN_challenges_009 | GQ-TSR: Guarded Query Teacher–Student Retrieval for CBCT-to-Clinical Record Prediction | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_009.pdf) |
| ODIN_challenges_012 | Resource-Aware Retrieval Baselines for CBCT-to-Report Generation in ToothFairy4 | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_012.pdf) |
| ODIN_challenges_013 | Semi-Supervised Dental CBCT Report Generation via Entity-Aware Dual-Space Retrieval | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_013.pdf) |
| ODIN_challenges_016 | CBCT Tooth and Pulp Segmentation via Watershed Fusion and Lightweight Dual-Branch nnU-Net | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_016.pdf) |
| ODIN_challenges_017 | Entity-Constrained CBCT Retrieval for Low-Resource Dental Record Completion | [arXiv](https://arxiv.org/abs/2608.21913) · [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_017.pdf) |
| ODIN_challenges_018 | CPMT: Cross-Plane Masked Prototype-Gated Mean Teacher for CBCT-to-Clinical Record Prediction | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_018.pdf) |
| ODIN_challenges_019 | Medication-Safe Dual-Encoder Retrieval for Structured Dental Report Prediction from CBCT | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_019.pdf) |
| ODIN_challenges_020 | Coordinate-Aware Point Cloud Registration for Crown-to-Root Alignment in CBCT and Intraoral Scans | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_020.pdf) |
| ODIN_challenges_021 | Segmentation-Guided 3D Dental ROI Transformer for Structured Clinical Report Generation from CBCT | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_021.pdf) |
| ODIN_challenges_022 | Global-to-Local Tooth and Pulp Instance Segmentation in Dental CBCT | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_022.pdf) |
| ODIN_challenges_023 | RGBite: Vision-Language Report Generation for the ODIN 2026 Challenge | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_023.pdf) |
| ODIN_challenges_024 | From Voxels to Views to Reports: A Segmentation-Guided VLM Pipeline for CBCT Report Generation | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_024.pdf) |
| ODIN_challenges_025 | OrthoScribe: Training-Free Multimodal Orthodontic Report Generation via Photographic Retrieval and 3D Geometry Correction | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_025.pdf) |
| ODIN_challenges_026 | MMLVM: Geometry-Aware Multimodal Language Modeling for Orthodontic Report Generation | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/ODIN_challenges_026.pdf) |

## Other satellite events (5)

| ID | Scope | Paper | Links |
|---|---|---|---|
| MWM_001 | core | Inside the Preparation: Multimodal CBCT–Intraoral Scan Fusion for Dental Preparations | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/MWM_001.pdf) |
| MLMI_065 | core | LEEWAY: Same Anatomy, Same Score, Different Verdict Using Paired Falsification Tests in Dental CBCT | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/MLMI_065.pdf) |
| MI4MedFM_015 | core | Self-Supervised Vision Transformers for CBCT-Based Detection of Temporomandibular Joint Osteoarthritis | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/MI4MedFM_015.pdf) |
| EMA_023 | adjacent | Unsupervised Adaptation of 3D CT Foundation Models for 3D CBCT Segmentation | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/EMA_023.pdf) |
| CLIP_002 | adjacent | AI-Based Maxillofacial Workflows Automated in 3D Slicer: Cross-Modal Registration, VFACE Facial Analysis, and Predictive Surgical Planning | [pdf](https://papers.miccai.org/miccai-2026-sat/paper/CLIP_002.pdf) |

## Datasets introduced or extended

| Dataset | Modality | Content | Source | Licence |
|---|---|---|---|---|
| ToothFairy3 | CBCT | 532 labelled volumes released, 77 classes | [link](https://ditto.ing.unimore.it/) | to check |
| CBCT-Report (ontology-grounded reports) | CBCT + text | 893 reports on 529 ToothFairy3 volumes, OWL ontology | [link](https://github.com/AImageLab-zip/CBCT-Report) | to check |
| ToothFairy4 / Bite2Text challenge data | CBCT + reports ; IOS + photos + reports | see challenge site | [link](https://ditto.ing.unimore.it/) | to check |
| Multi-view intraoral photograph dataset (ODIN_024) | Intraoral photos | tooth segmentation | see paper | to check |

## Screened and excluded

- Co-MoCo: Collaborative Learning Enabled Motion Compensation for Weight-Bearing CBCT
- TCCT: Trajectory-Conditioned CBCT Reconstruction for Sinusoidal Non-circular Orbits with a Fourier Neural Operator
- PhyRadGS: Physics-Aware Radiative Gaussian Splatting for Fly-Scanning CBCT Reconstruction
- Robotic Ultrasound Makes CBCT Alive
- TriFlow: Triplane Latent Conditional Flow Matching for Efficient 3D Skull Shape Completion
