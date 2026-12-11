"""Splits por vídeo e anti-fuga (Bíblia, passos 5 e 11)."""
from __future__ import annotations
import csv, unicodedata
from collections import Counter, defaultdict
import numpy as np

ALVO = {"adaptacao": 8, "validacao": 4, "teste": 6, "demo": 1}
ALIAS = {"video": ("video_id", "video", "id", "ficheiro"), "split": ("split", "conjunto"),
         "canal": ("canal", "channel"), "percurso": ("percurso", "route", "trajeto"), "local": ("local", "location")}
SPLITS = {"adaptacao": "adaptacao", "adaptation": "adaptacao", "adapt": "adaptacao", "validacao": "validacao", "val": "validacao",
          "validation": "validacao", "teste": "teste", "test": "teste", "demo": "demo"}

def _n(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().strip().lower()
    return s

def carregar(path):
    """Lê o CSV e devolve linhas normalizadas {video, split, canal, percurso, local} (split None = fora dos splits)."""
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    cols = {_n(c): c for c in rows[0]} if rows else {}
    mapa = {k: next((cols[a] for a in v if a in cols), None) for k, v in ALIAS.items()}
    out = []
    for r in rows:
        g = lambda k: r[mapa[k]].strip() if mapa[k] else ""
        out.append({"video": g("video"), "split": SPLITS.get(_n(g("split"))), "split_raw": g("split"),
                    "canal": g("canal"), "percurso": g("percurso"), "local": g("local")})
    return out, mapa

def verificar(rows, minimo=14, min_teste=6):
    """Devolve (erros, avisos). Erros bloqueiam o G2."""
    err, av = [], []
    ids = [r["video"] for r in rows]
    for v, n in Counter(ids).items():
        if n > 1: err.append(f"vídeo {v} aparece {n} vezes (tem de estar num só split)")
    usados = [r for r in rows if r["split"]]
    for r in rows:
        if r["split_raw"] and not r["split"] and _n(r["split_raw"]) not in ("", "excluido", "fora", "invalido", "descartado"):
            err.append(f"split desconhecido '{r['split_raw']}' em {r['video']}")
    if len(usados) < minimo: err.append(f"só {len(usados)} vídeos válidos (mínimo {minimo})")
    n = Counter(r["split"] for r in usados)
    if n["teste"] < min_teste: av.append(f"{n['teste']} vídeos de teste (<{min_teste}): o teste passa a descritivo")
    for s, alvo in ALVO.items():
        if n[s] != alvo: av.append(f"{s}: {n[s]} vídeos (alvo {alvo})")
    for chave in ("canal", "percurso", "local"):
        por = defaultdict(set)
        for r in usados:
            if r[chave]: por[r[chave]].add(r["split"])
        for valor, ss in por.items():
            if len(ss) > 1:
                msg = f"{chave} '{valor}' em mais de um split: {sorted(ss)}"
                (err if "teste" in ss and chave in ("canal", "percurso") else av).append(msg)
    for r in usados:
        for chave in ("canal", "percurso", "local"):
            if not r[chave]: av.append(f"{r['video']}: falta {chave}")
    return err, av

def dhash64(img_gray):
    import cv2
    s = cv2.resize(img_gray, (9, 8), interpolation=cv2.INTER_AREA).astype(np.int16)
    return (s[:, 1:] > s[:, :-1]).flatten()

def quase_duplicados(hashes_por_split, limiar=6):
    """hashes_por_split: {split: [(nome, hash64)]}. Devolve pares (nome_a, nome_b, distância) entre splits DIFERENTES."""
    pares = []; sp = list(hashes_por_split)
    for i in range(len(sp)):
        for j in range(i + 1, len(sp)):
            A, B = hashes_por_split[sp[i]], hashes_por_split[sp[j]]
            if not A or not B: continue
            ha, hb = np.array([h for _, h in A]), np.array([h for _, h in B])
            d = (ha[:, None, :] != hb[None, :, :]).sum(-1)
            for a, b in zip(*np.where(d <= limiar)): pares.append((A[a][0], B[b][0], int(d[a, b])))
    return pares
