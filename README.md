

# **ADAS Covilhã — Adaptação de Domínio para Condução Autónoma**

**Avaliação de *Domain Shift* e Esquecimento Catastrófico nas Ruas Mais Íngremes e Estreitas de Portugal**
<img width="2782" height="772" alt="imagem_upscale_matriculas_desfocadas" src="https://github.com/user-attachments/assets/b9ca5f31-f042-40bc-b502-d2fb116d03b1" />


<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
  <a href="https://pytorch.org/"><img src="https://img.shields.io/badge/PyTorch-2.0%2B-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" /></a>
  <a href="https://docs.ultralytics.com/"><img src="https://img.shields.io/badge/Ultralytics-YOLO26n-00FFFF?style=for-the-badge&logo=yolo&logoColor=black" alt="Ultralytics" /></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/Licen%C3%A7a-AGPL--3.0-blue?style=for-the-badge" alt="Licença: AGPL-3.0" /></a>
  <img src="https://img.shields.io/badge/Estado-Investiga%C3%A7%C3%A3o-8A2BE2?style=for-the-badge" alt="Estado: Investigação" />
</p>

<p>
  🌐 <strong>Idioma:</strong>
  <a href="README.md"><kbd>🇵🇹 Português (PT)</kbd></a> ·
  <a href="README.en.md"><kbd>🇬🇧 English</kbd></a> ·
  <a href="README.es.md"><kbd>🇪🇸 Español</kbd></a>
</p>

</div>

<img width="500" height="190" alt="UBI_Logo_Symbol" src="https://github.com/user-attachments/assets/253b31e3-0dd3-4732-abb8-069d43579dfd" />

---

## 📑 Índice

<details open>
<summary><strong>Navegação Rápida</strong></summary>

1. [📖 Visão Geral](#-visão-geral)
2. [🏗️ Arquitetura da Pipeline](#️-arquitetura-da-pipeline)
3. [🔒 Disponibilidade de Dados e Privacidade (RGPD)](#-disponibilidade-de-dados-e-privacidade-rgpd)
4. [🎥 Demos Visuais](#-demos-visuais)
5. [📊 Resultados Experimentais](#-resultados-experimentais)
6. [📁 Estrutura do Repositório](#-estrutura-do-repositório)
7. [🚀 Instalação e Utilização](#-instalação-e-utilização)
8. [👥 Equipa e Agradecimentos](#-equipa-e-agradecimentos)

</details>

---

## 📖 Visão Geral

O projeto **ADAS Covilhã** implementa uma *pipeline* de Visão por Computador e Aprendizagem Profunda para avaliar as arquiteturas **YOLO26n** (Ultralytics) e **SSDLite320** (Torchvision) na deteção de **8 classes de objetos rodoviários** (automóveis, autocarros, peões, sinais de trânsito, entre outros) nas ruas íngremes e estreitas da **Covilhã, Portugal**.

O estudo mede, em **YOLO26n** e **SSDLite320**, o que se perde no BDD100K e o que se ganha na Covilhã após ajuste fino.

**Stack Tecnológica:** Python, PyTorch, Ultralytics (YOLO), Torchvision (SSD), OpenCV, NumPy, Pandas, Google Colab.

---

## 🏗️ Arquitetura da Pipeline

```mermaid
graph TD
    subgraph Domínio Fonte
        BDD[(Dataset BDD100K)]
    end

    subgraph Modelos
        YOLO[YOLO26n]
        SSD[SSDLite320]
    end

    subgraph Experiência E1
        E1[E1: Treino Source-Only]
    end

    subgraph Domínio Alvo - Covilhã
        COV[(Dados Covilhã\n300 Imagens)]
        CTRL[(Dados Controlo\n300 Imagens BDD)]
    end

    subgraph Experiência E2
        E2[E2: Fine-Tuning Ingénuo]
        E2C[E2_ctrl: Adaptação Controlada]
    end

    BDD --> YOLO
    BDD --> SSD
    YOLO --> E1
    SSD --> E1

    E1 --> E2
    E1 --> E2C

    COV -.-> E2
    CTRL -.-> E2C

    E2 --> Result1[Esquecimento no BDD\nmAP50-95: 0,057]
    E2C --> Result2[Controlo no BDD\nmAP50-95: 0,226]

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

## 🔒 Disponibilidade de Dados e Privacidade (RGPD)

> [!IMPORTANT]
> Os vídeos e imagens locais da Covilhã, bem como os pesos dos modelos (`.pt` / `.pth`), **não se encontram alojados** neste repositório.

Esta decisão resulta de dois requisitos fundamentais:
1. **Conformidade com o RGPD (GDPR):** Os vídeos locais vêm do YouTube e são usados com autorização dos autores. Rostos e matrículas são desfocados antes de guardar as imagens.
2. **Tamanho dos ficheiros:** os vídeos originais são grandes e, tal como os pesos, são guardados fora do repositório.

---

## 🎥 Demos Visuais

> A demonstração está em `app.py`, distribuída num pacote `.zip` à parte. `TODO` ligação e comando de execução.
<img width="480" height="272" alt="demo" src="https://github.com/user-attachments/assets/30187c06-0d66-49ca-b93e-37b5a081198b" />

---

## 📊 Resultados Experimentais

### Esquecimento no BDD100K

Macro `mAP50-95`. YOLO26n no `eval1500` (1 500 imagens); SSDLite320 no `val_sel500` (500). Não comparar valores entre detetores.

| Detetor | E1 | E2_ctrl (300 BDD) | E2 (300 Covilhã) |
| :--- | :---: | :---: | :---: |
| YOLO26n | 0,253 | 0,226 | **0,057** |
| SSDLite320 | 0,047 | 0,036 | **0,010** |

> [!IMPORTANT]
> Após o ajuste fino nas 300 imagens da Covilhã, o YOLO26n perde cerca de 77% do desempenho no BDD100K (0,253 → 0,057), contra 11% no controlo (0,226). A diferença entre os dois braços mistura a mudança de domínio com a densidade de anotação: 0,43 caixas por imagem na Covilhã e 25,7 no controlo.

### Covilhã (validação)

Macro `mAP50-95` de `car` e `traffic_sign`; 100 imagens de 4 vídeos, 28 caixas. Resultados apenas descritivos.

| Detetor | E0 (COCO) | E1 (BDD) | E2 | E2_ctrl |
| :--- | :---: | :---: | :---: | :---: |
| YOLO26n | 0,187 | 0,272 | 0,272 | 0,262 |
| SSDLite320 | 0,071 | 0,065 | 0,017 | 0,074 |

Não se observa um ganho claro com a adaptação. Com o YOLO26n, o E1 obtém 0,274 na Covilhã e 0,302 no BDD `val_sel500` (mesmas duas classes, um só *checkpoint*): com tão poucas caixas, isto não demonstra nem exclui *domain shift*.

---

## 🗂️ Dados e Treino

**Classes (8):** person, car, bus, truck, crosswalk, lane_line, traffic_light, traffic_sign.

| Conjunto | Imagens | Uso |
| :--- | :---: | :--- |
| BDD `train_bal` | 8 000 | treino E1 |
| BDD `ctrl300` | 300 (7 702 caixas) | E2_ctrl |
| BDD `val_sel500` | 500 | escolha do *learning rate* e avaliação |
| BDD `eval1500` | 1 500 | esquecimento |
| Covilhã adaptação | 300 (128 caixas), 8 vídeos | E2 |
| Covilhã validação | 100 (28 caixas), 4 vídeos | limiares e avaliação |

Anotação em CVAT. A adaptação foi pré-anotada e corrigida à mão; a validação foi anotada sem pré-anotação.

**SSDLite320 (E2 e E2_ctrl):** 2 000 passos, *batch* 4, SGD, *learning rate* 0,002, *momentum* 0,9, *weight decay* 0,0005.

**YOLO26n:** `TODO` hiperparâmetros da execução avaliada.

## ⚠️ Limitações

- O conjunto de teste (6 vídeos) não foi anotado; a Covilhã é avaliada na validação, onde também se escolheram os limiares.
- Anotações locais muito esparsas e provavelmente incompletas; `crosswalk` e `lane_line` não aparecem na adaptação.
- Com 4 vídeos, o menor *p* possível no teste de sinais é 0,125.

---

## 📁 Estrutura do Repositório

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

## 🚀 Instalação e Utilização

### 1. Clonar o Repositório e Instalar Dependências

```bash
git clone https://github.com/<your-org>/ADAS-Covilha.git
cd ADAS-Covilha

python -m venv .venv
source .venv/bin/activate  # Em Windows PowerShell: .venv\Scripts\Activate.ps1
pip install torch torchvision ultralytics opencv-python numpy pandas
```

### 2. Executar Inferência de Demonstração

```bash
python -m src.demo --weights caminho/para/pesos.pt --source caminho/para/video.mp4
```

<details>
<summary><strong>🧪 Executar Testes Automatizados</strong></summary>

```bash
pytest tests/
```

</details>

---

## 👥 Equipa e Agradecimentos

Trabalho desenvolvido no âmbito da unidade curricular **"Redes Neuronais e Aprendizagem Profunda"** na **Universidade da Beira Interior (UBI)**, Covilhã, Portugal.

| Membro da Equipa | Afiliação |
| :--- | :--- |
| **Tiago Neto** | Universidade da Beira Interior (UBI) |
| **Daniel Jimenez** | Universidade da Beira Interior (UBI) |
| **Joaquin Campillo** | Universidade da Beira Interior (UBI) |
| **Kevin Bermudez** | Universidade da Beira Interior (UBI) |

---

<div align="center">
  <sub>Distribuído sob a licença <a href="https://www.gnu.org/licenses/agpl-3.0">GNU Affero General Public License v3.0 (AGPL-3.0)</a>.</sub>
</div>
