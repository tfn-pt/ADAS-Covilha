"""Estatística por vídeo (Bíblia, passo 16). A unidade de análise é o vídeo."""
from __future__ import annotations
import itertools, math
import numpy as np
from scipy import stats as _st

def signflip_exact(deltas) -> float:
    """p bilateral exato: inverte o sinal de cada delta em todas as 2^n combinações."""
    d = np.asarray(deltas, float); n = len(d)
    if n == 0: raise ValueError("sem vídeos")
    obs = abs(d.sum()); cnt = 0
    for s in itertools.product((1, -1), repeat=n):
        cnt += abs((np.array(s) * d).sum()) >= obs - 1e-12
    return cnt / 2 ** n

def ic_t(deltas, conf=0.95):
    """média e IC t (n-1 graus de liberdade)."""
    d = np.asarray(deltas, float); n = len(d)
    m = d.mean()
    if n < 2: return m, (float("nan"), float("nan"))
    se = d.std(ddof=1) / math.sqrt(n); h = _st.t.ppf((1 + conf) / 2, n - 1) * se
    return m, (m - h, m + h)

def lovo(deltas, ids=None):
    """leave-one-video-out: média dos deltas sem cada vídeo, uma de cada vez."""
    d = np.asarray(deltas, float); ids = list(ids) if ids is not None else list(range(len(d)))
    return {ids[i]: float(np.delete(d, i).mean()) for i in range(len(d))}

def efeito(deltas, delta_macro, alpha=0.05, min_videos=6):
    """Regra de concordância: 'efeito' só se p<alpha por vídeo E o delta macro tem o mesmo sinal;
    com menos de min_videos vídeos o resultado é só descritivo."""
    n = len(deltas)
    if n < min_videos: return "descritivo"
    p = signflip_exact(deltas); m = float(np.mean(deltas))
    if p < alpha and np.sign(m) == np.sign(delta_macro) and m != 0: return "efeito"
    return "não distinguível"
