# Resultados finales — Plan B (evaluación sobre validación, test no anotado)

Generado: 2026-12-09T16:47 · manifiesto sha256 e96fe0b6db9b928c

Clases del macro en Covilhã: car, traffic_sign · cajas por vídeo: {'3V8TF3vGWww': 2, 'Ahiyey_zS-Y': 16, 'ZMW5sXM9M9U': 4, 'ixMLuw1jtWA': 4}

## H1 · Brecha de dominio BDD → Covilhã (E1)

| detector   |   macro_BDD_val500 |   macro_Covilha |   brecha (Cov − BDD) |
|:-----------|-------------------:|----------------:|---------------------:|
| yolo26n    |              0.302 |           0.274 |               -0.028 |
| ssdlite320 |              0.063 |           0.065 |                0.001 |


## H2 y H3 · Covilhã, unidad = vídeo

| hipótesis         | detector   |   delta_medio_por_video | IC95_t           |   p_signos |   p_minimo_posible |   delta_macro | concordancia_signo   | LOVO_mismo_signo   |   n_videos | veredicto               |
|:------------------|:-----------|------------------------:|:-----------------|-----------:|-------------------:|--------------:|:---------------------|:-------------------|-----------:|:------------------------|
| H2 · E2 − E1      | yolo26n    |                  -0.012 | [-0.225, +0.201] |       1    |              0.125 |         0     | False                | False              |          4 | descriptivo (<6 vídeos) |
| H3 · E2 − E2_ctrl | yolo26n    |                   0.006 | [-0.206, +0.218] |       1    |              0.125 |         0.01  | True                 | False              |          4 | descriptivo (<6 vídeos) |
| H2 · E2 − E1      | ssdlite320 |                  -0.116 | [-0.359, +0.128] |       0.25 |              0.125 |        -0.047 | True                 | True               |          4 | descriptivo (<6 vídeos) |
| H3 · E2 − E2_ctrl | ssdlite320 |                  -0.087 | [-0.310, +0.137] |       0.25 |              0.125 |        -0.056 | True                 | True               |          4 | descriptivo (<6 vídeos) |


## Covilhã · macro por experimento (todas las imágenes)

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


## Covilhã · estadístico por vídeo (AP ponderado por cajas)

| detector   | exp     |   3V8TF3vGWww |   Ahiyey_zS-Y |   ZMW5sXM9M9U |   ixMLuw1jtWA |
|:-----------|:--------|--------------:|--------------:|--------------:|--------------:|
| yolo26n    | E1      |         0.081 |         0.4   |         0.434 |         0.258 |
| yolo26n    | E2      |         0.198 |         0.473 |         0.374 |         0.079 |
| yolo26n    | E2_ctrl |         0.053 |         0.397 |         0.41  |         0.238 |
| ssdlite320 | E1      |         0     |         0.051 |         0.374 |         0.11  |
| ssdlite320 | E2      |         0.001 |         0.031 |         0.04  |         0     |
| ssdlite320 | E2_ctrl |         0     |         0.064 |         0.337 |         0.019 |


## H4 · Olvido del BDD

| detector   | conjunto              | brazo   |   macro_E1 |   macro_brazo |   delta (brazo − E1) |
|:-----------|:----------------------|:--------|-----------:|--------------:|---------------------:|
| yolo26n    | eval1500 (1 500 img.) | E2      |      0.253 |         0.057 |               -0.196 |
| yolo26n    | eval1500 (1 500 img.) | E2_ctrl |      0.253 |         0.226 |               -0.027 |
| ssdlite320 | val500 (500 img.)     | E2      |      0.047 |         0.01  |               -0.037 |
| ssdlite320 | val500 (500 img.)     | E2_ctrl |      0.047 |         0.036 |               -0.011 |


## Impuesto del difuminado (eval1500, orig − difuminado)

|        |   macro_orig − macro_blur |
|:-------|--------------------------:|
| E1     |                    0.0033 |
| E2     |                    0.0007 |
| E2ctrl |                    0.0029 |


## Impuesto de protocolo

Sonda de protocolo (30 imágenes de eval1500): el equipo anotó 70 cajas y el BDD 657 en las mismas imágenes; macro E1 0,255 con etiquetas BDD frente a 0,340 con las del equipo (impuesto de protocolo −0,085).


## Umbrales de confianza (elegidos en la validación)

| detector   | exp     |   conf |   F1_en_conf |   F1_max | meseta    |
|:-----------|:--------|-------:|-------------:|---------:|:----------|
| yolo26n    | E1      |   0.75 |        0.667 |    0.674 | 0.75–0.80 |
| yolo26n    | E2      |   0.1  |        0.494 |    0.495 | 0.05–0.10 |
| yolo26n    | E2_ctrl |   0.7  |        0.617 |    0.633 | 0.70–0.75 |
| ssdlite320 | E1      |   0.6  |        0.207 |    0.207 | 0.40–0.85 |
| ssdlite320 | E2      |   0.45 |        0.019 |    0.036 | 0.05–0.90 |
| ssdlite320 | E2_ctrl |   0.75 |        0.198 |    0.205 | 0.60–0.90 |


## Latencia en CPU y Pareto

| modelo     |   resolucion |   macro_6obj_BDD |   p50_ms |   p95_ms |
|:-----------|-------------:|-----------------:|---------:|---------:|
| YOLO26n    |          640 |           0.2517 |    104.7 |    168.5 |
| YOLO26n    |          320 |           0.1277 |     34.8 |     56.4 |
| SSDlite320 |          320 |           0.0466 |     63.3 |     94.1 |


## Alertas (exploratorias, sin etiquetas reales de riesgo)

|            |   frames con alerta |
|:-----------|--------------------:|
| pedestrian |                 106 |
| collision  |                  36 |
| red_light  |                   0 |
| degraded   |                   0 |

Clips con alguna alerta de colisión: 6 de 20.

## Catálogo de fallos (validación)

- E1: TP 18 · FP 10 · FN 8
- E2: TP 12 · FP 6 · FN 14


## Cómo leer estos resultados

- Con 4 vídeos, el p mínimo de la prueba de signos es 0,125: **ningún efecto en Covilhã puede declararse**.
- Los umbrales se eligieron en la misma validación: los resultados en Covilhã son optimistas.
- La validación tiene muy pocas cajas; el análisis de errores sugiere objetos sin anotar.
- H4 (olvido) se mide en BDD con 500–1 500 imágenes y es el resultado más sólido.