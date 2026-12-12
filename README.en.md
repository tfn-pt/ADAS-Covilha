<div align="center">

# **ADAS Covilhã — Domain Adaptation for Autonomous Driving**

**Evaluating Domain Shift & Catastrophic Forgetting on Portugal's Steepest, Narrowest Urban Streets**
<img width="2782" height="772" alt="imagem_upscale_matriculas_desfocadas" src="https://github.com/user-attachments/assets/2af0e037-9f89-4dc4-8047-f64ea8e8d498" />

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
  <a href="https://pytorch.org/"><img src="https://img.shields.io/badge/PyTorch-2.0%2B-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" /></a>
  <a href="https://docs.ultralytics.com/"><img src="https://img.shields.io/badge/Ultralytics-YOLO26n-00FFFF?style=for-the-badge&logo=yolo&logoColor=black" alt="Ultralytics" /></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/License-AGPL--3.0-blue?style=for-the-badge" alt="License: AGPL-3.0" /></a>
  <img src="https://img.shields.io/badge/Status-Research-8A2BE2?style=for-the-badge" alt="Status: Research" />
</p>

<p>
  🌐 <strong>Language:</strong>
  <a href="README.md"><kbd>🇵🇹 Português (PT)</kbd></a> ·
  <a href="README.en.md"><kbd>🇬🇧 English</kbd></a> ·
  <a href="README.es.md"><kbd>🇪🇸 Español</kbd></a>
</p>

</div>
<img width="500" height="190" alt="UBI_Logo_Symbol" src="https://github.com/user-attachments/assets/90da03e3-47c9-4757-bf37-ade34684e144" />

---

## 📑 Table of Contents

<details open>
<summary><strong>Quick Navigation</strong></summary>

1. [📖 Overview](#-overview)
2. [🏗️ Pipeline Architecture](#️-pipeline-architecture)
3. [🔒 Data Availability & Privacy Disclaimer](#-data-availability--privacy-disclaimer)
4. [🎥 Visual Demos](#-visual-demos)
5. [📊 Experimental Results](#-experimental-results)
6. [📁 Repository Structure](#-repository-structure)
7. [🚀 Installation & Usage](#-installation--usage)
8. [👥 Team & Acknowledgments](#-team--acknowledgments)

</details>

---

## 📖 Overview

**ADAS Covilhã** is a Deep Learning pipeline evaluating **YOLO26n** (Ultralytics) and **SSDLite320** (Torchvision) for detecting **8 road-object classes** (cars, buses, pedestrians, traffic signs, etc.) on the steep, narrow streets of **Covilhã, Portugal**.

The study measures, for **YOLO26n** and **SSDLite320**, what is lost on BDD100K and what is gained in Covilhã after fine-tuning.

**Tech Stack:** Python, PyTorch, Ultralytics (YOLO), Torchvision (SSD), OpenCV, NumPy, Pandas, Google Colab.

---

## 🏗️ Pipeline Architecture

```mermaid
graph TD
    subgraph Source Domain
        BDD[(BDD100K Dataset)]
    end

    subgraph Models
        YOLO[YOLO26n]
        SSD[SSDLite320]
    end

    subgraph Experiment E1
        E1[E1: Source-Only Training]
    end

    subgraph Target Domain - Covilhã
        COV[(Covilhã Data\n300 Images)]
        CTRL[(Control Data\n300 BDD Images)]
    end

    subgraph Experiment E2
        E2[E2: Naive Fine-Tune]
        E2C[E2_ctrl: Controlled]
    end

    BDD --> YOLO
    BDD --> SSD
    YOLO --> E1
    SSD --> E1

    E1 --> E2
    E1 --> E2C

    COV -.-> E2
    CTRL -.-> E2C

    E2 --> Result1[BDD forgetting\nmAP50-95: 0.057]
    E2C --> Result2[BDD control\nmAP50-95: 0.226]

    classDef source fill:#1f2937,stroke:#60a5fa,color:#f9fafb,stroke-width:2px;
    classDef model fill:#1f2937,stroke:#34d399,color:#f9fafb,stroke-width:2px;
    classDef exp fill:#1f2937,stroke:#fbbf24,color:#f9fafb,stroke-width:2px;
    classDef result fill:#1f2937,stroke:#f87171,color:#f9fafb,stroke-width:2px;

    class BDD,COV,CTRL source;
    class YOLO,SSD model;
    class E1,E2,E2C exp;
    class Result1,Result2 result;
```

---

## 🔒 Data Availability & Privacy Disclaimer

> [!IMPORTANT]
> Local Covilhã dashcam videos/images and `.pt`/`.pth` model weights are **not hosted** in this repository.

This decision is enforced for two reasons:
1. **GDPR Compliance:** Local videos come from YouTube and are used with their authors’ permission. Faces and license plates are blurred before images are saved.
2. **File size:** raw videos are large and, like the weights, are stored outside the repository.

---

## 🎥 Visual Demos

> The demo is in `app.py`, distributed as a separate `.zip` package. `TODO` link and run command.
<img width="480" height="272" alt="demo" src="https://github.com/user-attachments/assets/3ca9e63a-464d-4e57-bdd7-fbf399220282" />

---

## 📊 Experimental Results

### Forgetting on BDD100K

Macro `mAP50-95`. YOLO26n on `eval1500` (1,500 images); SSDLite320 on `val_sel500` (500). Do not compare values across detectors.

| Detector | E1 | E2_ctrl (300 BDD) | E2 (300 Covilhã) |
| :--- | :---: | :---: | :---: |
| YOLO26n | 0.253 | 0.226 | **0.057** |
| SSDLite320 | 0.047 | 0.036 | **0.010** |

> [!IMPORTANT]
> After fine-tuning on the 300 Covilhã images, YOLO26n loses about 77% of its BDD100K performance (0.253 → 0.057), versus 11% in the control (0.226). The gap between the two arms mixes domain change with annotation density: 0.43 boxes per image in Covilhã and 25.7 in the control.

### Covilhã (validation)

Macro `mAP50-95` of `car` and `traffic_sign`; 100 images from 4 videos, 28 boxes. Descriptive results only.

| Detector | E0 (COCO) | E1 (BDD) | E2 | E2_ctrl |
| :--- | :---: | :---: | :---: | :---: |
| YOLO26n | 0.187 | 0.272 | 0.272 | 0.262 |
| SSDLite320 | 0.071 | 0.065 | 0.017 | 0.074 |

Adaptation shows no clear gain. With YOLO26n, E1 scores 0.274 in Covilhã and 0.302 on BDD `val_sel500` (same two classes, single checkpoint): with so few boxes, this neither demonstrates nor rules out domain shift.

---

## 🗂️ Data & Training

**Classes (8):** person, car, bus, truck, crosswalk, lane_line, traffic_light, traffic_sign.

| Set | Images | Use |
| :--- | :---: | :--- |
| BDD `train_bal` | 8,000 | E1 training |
| BDD `ctrl300` | 300 (7,702 boxes) | E2_ctrl |
| BDD `val_sel500` | 500 | learning-rate selection and evaluation |
| BDD `eval1500` | 1,500 | forgetting |
| Covilhã adaptation | 300 (128 boxes), 8 videos | E2 |
| Covilhã validation | 100 (28 boxes), 4 videos | thresholds and evaluation |

Annotated in CVAT. Adaptation images were pre-annotated and hand-corrected; validation was annotated without pre-annotation.

**SSDLite320 (E2 and E2_ctrl):** 2,000 steps, batch 4, SGD, learning rate 0.002, momentum 0.9, weight decay 0.0005.

**YOLO26n:** `TODO` hyperparameters of the evaluated run.

## ⚠️ Limitations

- The test set (6 videos) was not annotated; Covilhã is evaluated on the validation set, which was also used to choose thresholds.
- Local annotations are very sparse and likely incomplete; `crosswalk` and `lane_line` are absent from the adaptation set.
- With 4 videos, the smallest possible sign-test p-value is 0.125.

---

## 📁 Repository Structure

```text
ADAS-Covilha/
├── notebooks/
│   ├── Semana1.ipynb
│   ├── semana2_oficial_.ipynb
│   ├── semana_3_ oficial.ipynb
│   ├── semana_3__oficial_completo.ipynb
│   └── semana_4_completa.ipynb
├── Missao_YOLO_Covilha_Resultados_no_Notebook.ipynb
├── src/
├── tests/
├── results/
├── .gitignore
├── README.md          # 🇵🇹 Português (PT)
├── README.en.md       # 🇬🇧 English
└── README.es.md       # 🇪🇸 Español
```

---

## 🚀 Installation & Usage

### 1. Clone & Install Dependencies

```bash
git clone https://github.com/<your-org>/ADAS-Covilha.git
cd ADAS-Covilha

python -m venv .venv
source .venv/bin/activate  # On Windows PowerShell: .venv\Scripts\Activate.ps1
pip install torch torchvision ultralytics opencv-python numpy pandas
```

### 2. Run Inference Demo

```bash
python -m src.demo --weights path/to/weights.pt --source path/to/video.mp4
```

<details>
<summary><strong>🧪 Run Automated Tests</strong></summary>

```bash
pytest tests/
```

</details>

---

## 👥 Team & Acknowledgments

Developed for the **"Redes Neuronais e Aprendizagem Profunda"** course at **Universidade da Beira Interior (UBI)**, Covilhã, Portugal.

| Team Member | Affiliation |
| :--- | :--- |
| **Tiago Neto** | Universidade da Beira Interior (UBI) |
| **Daniel Jimenez** | Universidade da Beira Interior (UBI) |
| **Joaquin Campillo** | Universidade da Beira Interior (UBI) |
| **Kevin Bermudez** | Universidade da Beira Interior (UBI) |

---

<div align="center">
  <sub>Licensed under the <a href="https://www.gnu.org/licenses/agpl-3.0">GNU Affero General Public License v3.0 (AGPL-3.0)</a>.</sub>
</div>
