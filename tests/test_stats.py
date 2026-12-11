import math, numpy as np, pytest
from adas.stats import signflip_exact, ic_t, lovo, efeito

def test_p_minimo_n6():            # Bíblia: com 6 vídeos, p mínimo = 2/64 = 0,031
    assert signflip_exact([1]*6) == pytest.approx(2/64)
def test_p_minimo_n5():            # com 5 vídeos, 2/32 = 0,0625 -> nunca < 0,05
    assert signflip_exact([1]*5) == pytest.approx(0.0625)
def test_simetrico_da_p_um():
    assert signflip_exact([1, -1, 2, -2]) == 1.0
def test_ic_t_conhecido():
    m, (lo, hi) = ic_t([1, 2, 3, 4, 5])
    assert m == 3 and lo == pytest.approx(3 - 2.7764451 * math.sqrt(2.5) / math.sqrt(5), abs=1e-4)
def test_lovo():
    r = lovo([1, 2, 3], ["a", "b", "c"]); assert r == {"a": 2.5, "b": 2.0, "c": 1.5}
def test_regra_concordancia():
    assert efeito([1]*6, +0.5) == "efeito"
    assert efeito([1]*6, -0.5) == "não distinguível"   # macro discorda do sinal
    assert efeito([1]*5, +0.5) == "descritivo"          # <6 vídeos
    assert efeito([1, -1, 1, -1, 1, -1], 0.1) == "não distinguível"
