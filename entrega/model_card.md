# Model card · ADAS Covilhã

## Modelos
| Modelo | Arquitectura | Preentrenado | Entrada |
|---|---|---|---|
| YOLO26n | Ultralytics YOLO26 nano (2,4 M parámetros) | COCO | 640 px |
| SSDlite320 | torchvision SSDlite320 MobileNetV3-Large | COCO | 320 px |

Variantes (todas listadas con su hash en `docs/final_manifest.yaml`):
- **E0:** pesos originales de COCO (5 clases comunes).
- **E1:** ajuste con BDD100K (train_bal, 8 000 imágenes, 8 clases). YOLO 2 seeds, SSDlite 1 seed.
- **E2:** E1 + 300 imágenes locales de Covilhã (~2 000 pasos, batch 4). YOLO 2 checkpoints × 3 seeds; SSDlite 3 seeds.
- **E2_ctrl:** E1 + 300 imágenes BDD nuevas, mismo entrenamiento que E2 (control).
- **Curva n:** E2 con 50, 100 y 200 imágenes (YOLO, 3 seeds).

## Uso previsto
Investigación académica sobre adaptación de dominio en detección para ADAS. **No apto para conducción real ni para
ninguna decisión de seguridad.** No mide distancias ni velocidades.

## Clases
person, car, bus, truck, crosswalk, lane_line, traffic_light, traffic_sign. Las marcas viales (crosswalk, lane_line)
se evalúan aparte (AP@50). El clasificador de color de semáforo y de tipo de señal **no se implementó**.

## Resultados (Plan B: validación Covilhã, test no anotado)
| detector   | exp     |   macro (media) |   desv. entre seeds |   n_runs |   AP car |   AP traffic_sign |
|:-----------|:--------|----------------:|--------------------:|---------:|---------:|------------------:|
| yolo26n    | E0      |           0.187 |             nan     |        1 |    0.375 |             0     |
| yolo26n    | E1      |           0.272 |               0.002 |        2 |    0.446 |             0.099 |
| yolo26n    | E2      |           0.272 |               0.058 |        6 |    0.436 |             0.109 |
| yolo26n    | E2_ctrl |           0.262 |               0.014 |        6 |    0.438 |             0.087 |
| ssdlite320 | E0      |           0.071 |             nan     |        1 |    0.142 |             0     |
| ssdlite320 | E1      |           0.065 |             nan     |        1 |    0.129 |             0     |
| ssdlite320 | E2      |           0.017 |               0.007 |        3 |    0.012 |             0.023 |
| ssdlite320 | E2_ctrl |           0.074 |               0.022 |        3 |    0.108 |             0.04  |

Olvido del BDD (H4):
| detector   | conjunto              | brazo   |   macro_E1 |   macro_brazo |   delta (brazo − E1) |
|:-----------|:----------------------|:--------|-----------:|--------------:|---------------------:|
| yolo26n    | eval1500 (1 500 img.) | E2      |      0.253 |         0.057 |               -0.196 |
| yolo26n    | eval1500 (1 500 img.) | E2_ctrl |      0.253 |         0.226 |               -0.027 |
| ssdlite320 | val500 (500 img.)     | E2      |      0.047 |         0.01  |               -0.037 |
| ssdlite320 | val500 (500 img.)     | E2_ctrl |      0.047 |         0.036 |               -0.011 |

Conclusión: la adaptación con las 300 imágenes locales disponibles **no mejora** la detección en Covilhã de forma
distinguible y **provoca un olvido fuerte** del BDD (y la pérdida total de las marcas viales). El control muestra que
no es la receta de entrenamiento: la causa más probable son las anotaciones locales escasas.

## Umbrales de confianza (elegidos en la validación)
| detector   | exp     |   conf |   F1_en_conf |   F1_max | meseta    |
|:-----------|:--------|-------:|-------------:|---------:|:----------|
| yolo26n    | E1      |   0.75 |        0.667 |    0.674 | 0.75–0.80 |
| yolo26n    | E2      |   0.1  |        0.494 |    0.495 | 0.05–0.10 |
| yolo26n    | E2_ctrl |   0.7  |        0.617 |    0.633 | 0.70–0.75 |
| ssdlite320 | E1      |   0.6  |        0.207 |    0.207 | 0.40–0.85 |
| ssdlite320 | E2      |   0.45 |        0.019 |    0.036 | 0.05–0.90 |
| ssdlite320 | E2_ctrl |   0.75 |        0.198 |    0.205 | 0.60–0.90 |

## Latencia (CPU de Colab, 2 threads, batch 1)
| modelo     |   resolucion |   macro_6obj_BDD |   p50_ms |   p95_ms |
|:-----------|-------------:|-----------------:|---------:|---------:|
| YOLO26n    |          640 |           0.2517 |    104.7 |    168.5 |
| YOLO26n    |          320 |           0.1277 |     34.8 |     56.4 |
| SSDlite320 |          320 |           0.0466 |     63.3 |     94.1 |

## Limitaciones
- Validación de 4 vídeos y ~28 cajas: resultados descriptivos, sin inferencia estadística posible.
- Umbrales elegidos en la misma validación que se usa para evaluar (optimista).
- Alertas por reglas sin etiquetas reales de riesgo: solo exploratorias. Semáforo en rojo y condiciones degradadas sin evaluar.
- Latencia medida en Colab, no en el ordenador de referencia.

## Licencia
Código AGPL-3.0 (heredada de Ultralytics). [COMPLETAR] Licencias de datos: BDD100K (uso académico), vídeos con autorización.
