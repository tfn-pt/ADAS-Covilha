import os
import shutil

def organize_notebooks():
    os.makedirs("notebooks", exist_ok=True)
    
    notebook_mapping = [
        ("Semana1.ipynb", "notebooks/01_Semana1_Setup_Dados.ipynb"),
        ("semana2_oficial_.ipynb", "notebooks/02_Semana2_Treino_E1.ipynb"),
        ("semana_3__oficial.ipynb", "notebooks/03_Semana3_Adaptacao_E2.ipynb"),
        ("semana_4_completa.ipynb", "notebooks/04_Semana4_Avaliacao_Demo.ipynb"),
    ]
    
    for src, dst in notebook_mapping:
        if os.path.exists(src):
            shutil.move(src, dst)
            print(f"✅ Movido: {src} -> {dst}")
        else:
            print(f"⚠️ Ignorado (não encontrado): {src}")

def create_gitignore():
    gitignore_content = (
        "__pycache__/\n*.pyc\n.ipynb_checkpoints/\n"
        "*.pt\n*.pth\n*.tar\n*.jpg\n*.png\n*.mp4\n"
        "results/\nvideos/\nframes/\nbdd/\ntars/\n"
    )
    with open(".gitignore", "w", encoding="utf-8") as f:
        f.write(gitignore_content)
    print("✅ Criado: .gitignore")

def create_readme():
    readme_content = """<div align="center">

<img src="https://via.placeholder.com/150x150.png?text=UBI+Logo" alt="Universidade da Beira Interior Logo" width="150" height="150" />

# **ADAS Covilhã - Domain Adaptation for Autonomous Driving**

**Evaluating Domain Shift & Catastrophic Forgetting on Portugal's Steepest, Narrowest Urban Streets**

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
  <a href="https://pytorch.org/"><img src="https://img.shields.io/badge/PyTorch-2.0%2B-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" /></a>
  <a href="https://docs.ultralytics.com/"><img src="https://img.shields.io/badge/Ultralytics-YOLO26n-00FFFF?style=for-the-badge&logo=yolo&logoColor=black" alt="Ultralytics" /></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/License-AGPL--3.0-blue?style=for-the-badge" alt="License: AGPL-3.0" /></a>
  <img src="https://img.shields.io/badge/Status-Research-8A2BE2?style=for-the-badge" alt="Status: Research" />
</p>

</div>

---

## 📖 Overview

**ADAS Covilhã** is a Deep Learning pipeline evaluating **YOLO26n** (Ultralytics) and **SSDLite320** (Torchvision) for detecting 8 road-object classes (cars, buses, pedestrians, traffic signs, etc.) on the steep, narrow streets of **Covilhã, Portugal**. The project systematically demonstrates **Domain Shift** and **Catastrophic Forgetting** by fine-tuning a BDD100K-trained model on a tiny local dataset (300 images).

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
        COV[(Covilhã Data\\n300 Images)]
        CTRL[(Control Data\\n300 BDD Images)]
    end

    subgraph Experiment E2
        E2[E2: Naive Fine-Tune]
        E2C[E2_ctrl: Controlled]
    end

    BDD --> E1
    E1 --> YOLO
    E1 --> SSD
    
    YOLO --> E2
    YOLO --> E2C
    
    COV -.-> E2
    CTRL -.-> E2C
    
    E2 --> Result1[Catastrophic Forgetting\\nmAP: 0.129]
    E2C --> Result2[Stable Performance\\nmAP: 0.242]
    
    classDef source fill:#1f2937,stroke:#60a5fa,color:#f9fafb,stroke-width:2px;
    classDef model fill:#1f2937,stroke:#34d399,color:#f9fafb,stroke-width:2px;
    classDef exp fill:#1f2937,stroke:#fbbf24,color:#f9fafb,stroke-width:2px;
    classDef result fill:#1f2937,stroke:#f87171,color:#f9fafb,stroke-width:2px;
    
    class BDD,COV,CTRL source;
    class YOLO,SSD model;
    class E1,E2,E2C exp;
    class Result1,Result2 result;