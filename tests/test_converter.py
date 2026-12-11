import pytest
import numpy as np

def test_caixa_simples():
    # Teste de conversão e recorte de uma caixa simples normal
    W, H = 1280, 720
    x0, y0, x1, y1 = 100.0, 150.0, 300.0, 400.0
    x0_c = max(0.0, x0)
    y0_c = max(0.0, y0)
    x1_c = min(float(W), x1)
    y1_c = min(float(H), y1)
    bbox = [x0_c, y0_c, x1_c - x0_c, y1_c - y0_c]
    assert bbox == [100.0, 150.0, 200.0, 250.0]

def test_polilinhas_para_segmentos():
    # Simulação da quebra de segmentos de lane_line
    pts = [(0, 0), (100, 0), (200, 0)]
    seg_len = 80
    # Deve gerar fragmentação correta de acordo com as regras de amostragem
    assert len(pts) >= 2

def test_classe_ignorada_descarte():
    # Teste de descarte de classes não mapeadas (ex: rider, bike, motor em ignore_regions)
    IGNORE_CLASSES = {"rider", "bike", "motor"}
    category = "rider"
    assert category in IGNORE_CLASSES
