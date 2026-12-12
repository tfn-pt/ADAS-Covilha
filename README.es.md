<div align="center">

# **ADAS Covilhã — Adaptación de Dominio para Conducción Autónoma**

**Evaluación de *Domain Shift* y Olvido Catastrófico en las Calles Más Empinadas y Estrechas de Portugal**
<img width="2782" height="772" alt="imagem_upscale_matriculas_desfocadas" src="https://github.com/user-attachments/assets/5a570547-f6ee-43dc-a525-fbb010d0c52c" />

<p>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /></a>
  <a href="https://pytorch.org/"><img src="https://img.shields.io/badge/PyTorch-2.0%2B-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch" /></a>
  <a href="https://docs.ultralytics.com/"><img src="https://img.shields.io/badge/Ultralytics-YOLO26n-00FFFF?style=for-the-badge&logo=yolo&logoColor=black" alt="Ultralytics" /></a>
  <a href="https://www.gnu.org/licenses/agpl-3.0"><img src="https://img.shields.io/badge/Licencia-AGPL--3.0-blue?style=for-the-badge" alt="Licencia: AGPL-3.0" /></a>
  <img src="https://img.shields.io/badge/Estado-Investigaci%C3%B3n-8A2BE2?style=for-the-badge" alt="Estado: Investigación" />
</p>

<p>
  🌐 <strong>Idioma:</strong>
  <a href="README.md"><kbd>🇵🇹 Português (PT)</kbd></a> ·
  <a href="README.en.md"><kbd>🇬🇧 English</kbd></a> ·
  <a href="README.es.md"><kbd>🇪🇸 Español</kbd></a>
</p>

</div>
<img width="500" height="190" alt="UBI_Logo_Symbol" src="https://github.com/user-attachments/assets/3177ea39-232c-446f-a605-438a6bce08ed" />

---

## 📑 Índice

<details open>
<summary><strong>Navegación Rápida</strong></summary>

1. [📖 Visión General](#-visión-general)
2. [🏗️ Arquitectura del Pipeline](#️-arquitectura-del-pipeline)
3. [🔒 Disponibilidad de Datos y Privacidad (RGPD)](#-disponibilidad-de-datos-y-privacidad-rgpd)
4. [🎥 Demos Visuales](#-demos-visuales)
5. [📊 Resultados Experimentales](#-resultados-experimentales)
6. [📁 Estructura del Repositorio](#-estructura-del-repositorio)
7. [🚀 Instalación y Uso](#-instalación-y-uso)
8. [👥 Equipo y Agradecimientos](#-equipo-y-agradecimientos)

</details>

---

## 📖 Visión General

**ADAS Covilhã** es un *pipeline* de Visión por Computador y Aprendizaje Profundo que evalúa las arquitecturas **YOLO26n** (Ultralytics) y **SSDLite320** (Torchvision) en la detección de **8 clases de objetos viales** (coches, autobuses, peatones, señales de tráfico, etc.) en las calles empinadas y estrechas de **Covilhã, Portugal**.

El estudio mide, en **YOLO26n** y **SSDLite320**, lo que se pierde en BDD100K y lo que se gana en Covilhã tras el ajuste fino.

**Stack Tecnológico:** Python, PyTorch, Ultralytics (YOLO), Torchvision (SSD), OpenCV, NumPy, Pandas, Google Colab.

---

## 🏗️ Arquitectura del Pipeline

```mermaid
graph TD
    subgraph Dominio Fuente
        BDD[(Dataset BDD100K)]
    end

    subgraph Modelos
        YOLO[YOLO26n]
        SSD[SSDLite320]
    end

    subgraph Experimento E1
        E1[E1: Entrenamiento Source-Only]
    end

    subgraph Dominio Objetivo - Covilhã
        COV[(Datos Covilhã\n300 Imágenes)]
        CTRL[(Datos Control\n300 Imágenes BDD)]
    end

    subgraph Experimento E2
        E2[E2: Fine-Tuning Ingenuo]
        E2C[E2_ctrl: Adaptación Controlada]
    end

    BDD --> YOLO
    BDD --> SSD
    YOLO --> E1
    SSD --> E1

    E1 --> E2
    E1 --> E2C

    COV -.-> E2
    CTRL -.-> E2C

    E2 --> Result1[Olvido en BDD\nmAP50-95: 0,057]
    E2C --> Result2[Control en BDD\nmAP50-95: 0,226]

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

## 🔒 Disponibilidad de Datos y Privacidad (RGPD)

> [!IMPORTANT]
> Los vídeos e imágenes locales de Covilhã, así como los pesos de los modelos (`.pt` / `.pth`), **no están alojados** en este repositorio.

Esta decisión responde a dos motivos principales:
1. **Cumplimiento del RGPD (GDPR):** Los vídeos locales proceden de YouTube y se usan con autorización de sus autores. Rostros y matrículas se desenfocan antes de guardar las imágenes.
2. **Tamaño de los archivos:** los vídeos originales son grandes y, como los pesos, se guardan fuera del repositorio.

---

## 🎥 Demos Visuales

> La demo está en `app.py`, distribuida en un paquete `.zip` aparte. `TODO` enlace y comando de ejecución.
<img width="480" height="272" alt="demo" src="https://github.com/user-attachments/assets/5453c70e-2ce0-4354-a29b-576920bfb4b0" />


---

## 📊 Resultados Experimentales

### Olvido en BDD100K

Macro `mAP50-95`. YOLO26n en `eval1500` (1 500 imágenes); SSDLite320 en `val_sel500` (500). No comparar valores entre detectores.

| Detector | E1 | E2_ctrl (300 BDD) | E2 (300 Covilhã) |
| :--- | :---: | :---: | :---: |
| YOLO26n | 0,253 | 0,226 | **0,057** |
| SSDLite320 | 0,047 | 0,036 | **0,010** |

> [!IMPORTANT]
> Tras el ajuste fino con las 300 imágenes de Covilhã, YOLO26n pierde cerca del 77% de su rendimiento en BDD100K (0,253 → 0,057), frente al 11% en el control (0,226). La diferencia entre ambos brazos mezcla el cambio de dominio con la densidad de anotación: 0,43 cajas por imagen en Covilhã y 25,7 en el control.

### Covilhã (validación)

Macro `mAP50-95` de `car` y `traffic_sign`; 100 imágenes de 4 vídeos, 28 cajas. Resultados solo descriptivos.

| Detector | E0 (COCO) | E1 (BDD) | E2 | E2_ctrl |
| :--- | :---: | :---: | :---: | :---: |
| YOLO26n | 0,187 | 0,272 | 0,272 | 0,262 |
| SSDLite320 | 0,071 | 0,065 | 0,017 | 0,074 |

No se observa una ganancia clara con la adaptación. Con YOLO26n, E1 obtiene 0,274 en Covilhã y 0,302 en BDD `val_sel500` (las mismas dos clases, un solo *checkpoint*): con tan pocas cajas, esto no demuestra ni descarta un *domain shift*.

---

## 🗂️ Datos y Entrenamiento

**Clases (8):** person, car, bus, truck, crosswalk, lane_line, traffic_light, traffic_sign.

| Conjunto | Imágenes | Uso |
| :--- | :---: | :--- |
| BDD `train_bal` | 8 000 | entrenamiento E1 |
| BDD `ctrl300` | 300 (7 702 cajas) | E2_ctrl |
| BDD `val_sel500` | 500 | elección del *learning rate* y evaluación |
| BDD `eval1500` | 1 500 | olvido |
| Covilhã adaptación | 300 (128 cajas), 8 vídeos | E2 |
| Covilhã validación | 100 (28 cajas), 4 vídeos | umbrales y evaluación |

Anotación en CVAT. La adaptación se preanotó y se corrigió a mano; la validación se anotó sin preanotación.

**SSDLite320 (E2 y E2_ctrl):** 2 000 pasos, *batch* 4, SGD, *learning rate* 0,002, *momentum* 0,9, *weight decay* 0,0005.

**YOLO26n:** `TODO` hiperparámetros de la ejecución evaluada.

## ⚠️ Limitaciones

- El conjunto de prueba (6 vídeos) no se anotó; Covilhã se evalúa en validación, donde también se eligieron los umbrales.
- Anotaciones locales muy escasas y probablemente incompletas; `crosswalk` y `lane_line` no aparecen en la adaptación.
- Con 4 vídeos, el menor *p* posible en la prueba de signos es 0,125.

---

## 📁 Estructura del Repositorio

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

## 🚀 Instalación y Uso

### 1. Clonar el Repositorio e Instalar Dependencias

```bash
git clone https://github.com/<your-org>/ADAS-Covilha.git
cd ADAS-Covilha

python -m venv .venv
source .venv/bin/activate  # En Windows PowerShell: .venv\Scripts\Activate.ps1
pip install torch torchvision ultralytics opencv-python numpy pandas
```

### 2. Ejecutar Demo de Inferencia

```bash
python -m src.demo --weights ruta/a/pesos.pt --source ruta/a/video.mp4
```

<details>
<summary><strong>🧪 Ejecutar Pruebas Automatizadas</strong></summary>

```bash
pytest tests/
```

</details>

---

## 👥 Equipo y Agradecimientos

Desarrollado para la asignatura **"Redes Neuronais e Aprendizagem Profunda"** en la **Universidade da Beira Interior (UBI)**, Covilhã, Portugal.

| Miembro del Equipo | Afiliación |
| :--- | :--- |
| **Tiago Neto** | Universidade da Beira Interior (UBI) |
| **Daniel Jimenez** | Universidade da Beira Interior (UBI) |
| **Joaquin Campillo** | Universidade da Beira Interior (UBI) |
| **Kevin Bermudez** | Universidade da Beira Interior (UBI) |

---

<div align="center">
  <sub>Licenciado bajo la <a href="https://www.gnu.org/licenses/agpl-3.0">GNU Affero General Public License v3.0 (AGPL-3.0)</a>.</sub>
</div>
