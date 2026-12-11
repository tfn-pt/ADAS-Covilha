# Data card · ADAS Covilhã

## Origen
- **Vídeos locales:** 19 vídeos de YouTube grabados en Covilhã y Serra da Estrela,
  usados con autorización de sus autores (prueba guardada en `docs/`). Se excluyeron 3 vídeos
  (sin calle urbana o demasiado cortos).
- **BDD100K:** imágenes públicas de conducción (train y val oficiales), etiquetas `det_20` y `lane`.
- **GTSRB:** previsto para el clasificador de señales; **no usado** (el clasificador no se implementó).

## Reparto por vídeo (`videos_splits-v1.csv`, tag splits-v1)
| split     |   videos |   canales |   duracion_min |
|:----------|---------:|----------:|---------------:|
| adaptacao |        8 |         5 |          108.8 |
| demo      |        1 |         1 |           31.6 |
| excluido  |        3 |         3 |           28.8 |
| teste     |        6 |         6 |           92.2 |
| validacao |        4 |         2 |           20.7 |

Ningún vídeo, canal o recorrido de test aparece en otro conjunto.

## Conjuntos derivados
| Conjunto | Origen | Uso | Tamaño |
|---|---|---|---|
| train_bal | BDD train | E1 | 8 000 |
| ctrl300 | BDD train | E2_ctrl | 300 |
| val_sel500 | BDD train | LR del E1; olvido (H4) | 500 |
| eval1500 | BDD val | H4 e impuesto del difuminado | 1 500 |
| Adaptación | 8 vídeos locales | E2 y curva n | 300 imágenes, 128 cajas |
| Validación | 4 vídeos locales | Umbrales y evaluación final (Plan B) | 100 imágenes, 28 cajas |
| Test | 6 vídeos locales | **No anotado → no usado** | ~150 imágenes |
| Sonda de protocolo | eval1500 | Impuesto de protocolo | 30 imágenes |

Cajas en la validación por clase: {'traffic_sign': 6, 'crosswalk': 2, 'car': 17, 'bus': 1, 'person': 2}

## Anotación
- Guía de anotación v1 (`docs/annotation_guide.md`), 8 clases. Herramienta: CVAT, export COCO.
- La adaptación se preanotó con un detector y se corrigió a mano; la validación se anotó **sin** preanotación.
- **Densidad muy baja:** 128 cajas en 300 imágenes de adaptación y 28 en 100 de validación. En la sonda de protocolo
  el equipo anotó 70 cajas donde el BDD tiene 657 (≈11 %). Ni crosswalk ni lane_line aparecen en la adaptación.

## Privacidad
- Rostros y matrículas difuminados antes de guardar ninguna imagen; revisión humana al 100 % (`anon_qa.csv`).
- Impuesto del difuminado medido en eval1500: ≈0,003 de macro (despreciable).
- [COMPLETAR] Confirmar que la carpeta `videos/` del Drive (vídeos en bruto) se ha borrado antes de la entrega.

## Limitaciones conocidas
- Sesgo geográfico y temporal: pocos canales, varios vídeos de serra (no urbanos); un vídeo de test de 2012 de baja calidad.
- Anotaciones locales incompletas (ver arriba): las métricas en Covilhã penalizan detecciones correctas no anotadas.
- El test no se anotó.
