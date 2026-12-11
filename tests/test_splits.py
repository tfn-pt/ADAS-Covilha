import csv, numpy as np
from adas.splits import carregar, verificar, dhash64, quase_duplicados

def _csv(tmp_path, linhas):
    p = tmp_path / "v.csv"
    with open(p, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["video_id", "split", "canal", "percurso", "local"]); w.writerows(linhas)
    return p
def _bom(n=19):
    s = ["adaptacao"]*8 + ["validacao"]*4 + ["teste"]*6 + ["demo"]
    return [[f"v{i}", s[i], f"c{i}", f"p{i}", f"l{i}"] for i in range(n)]

def test_csv_bom(tmp_path):
    rows, _ = carregar(_csv(tmp_path, _bom())); err, av = verificar(rows); assert err == [] and av == []
def test_video_duplicado(tmp_path):
    l = _bom(); l.append(["v0", "teste", "cx", "px", "lx"])
    err, _ = verificar(carregar(_csv(tmp_path, l))[0]); assert any("v0" in e for e in err)
def test_canal_de_teste_noutro_split(tmp_path):
    l = _bom(); l[0][2] = l[15][2]      # canal do 1.º vídeo de adaptação = canal de um vídeo de teste
    err, _ = verificar(carregar(_csv(tmp_path, l))[0]); assert any("canal" in e for e in err)
def test_menos_de_14(tmp_path):
    err, _ = verificar(carregar(_csv(tmp_path, _bom()[:10]))[0]); assert any("mínimo" in e for e in err)
def test_split_desconhecido(tmp_path):
    l = _bom(); l[3][1] = "xpto"
    err, _ = verificar(carregar(_csv(tmp_path, l))[0]); assert any("desconhecido" in e for e in err)
def test_quase_duplicado_detetado():
    rng = np.random.default_rng(0); a = (rng.random((180, 320)) * 255).astype(np.uint8)
    b = np.clip(a.astype(int) + 2, 0, 255).astype(np.uint8); c = (rng.random((180, 320)) * 255).astype(np.uint8)
    h = {"adaptacao": [("a", dhash64(a))], "teste": [("b", dhash64(b)), ("c", dhash64(c))]}
    pares = quase_duplicados(h); assert [(x, y) for x, y, _ in pares] == [("a", "b")]


# ---------- testes sobre os dados reais (saltam se os ficheiros não existirem) ----------
import pathlib, pytest
_ROOT = pathlib.Path(__file__).resolve().parents[1]

def test_splits_reais():
    p = _ROOT / "videos_splits-v1.csv"
    if not p.exists(): pytest.skip("videos_splits-v1.csv não existe")
    err, _ = verificar(carregar(p)[0]); assert err == [], err

def test_near_dup_na_selecao():
    """Nenhuma imagem selecionada pode ter quase-duplicado noutro split (usa results/selection_v1.csv)."""
    import cv2, csv
    sel = _ROOT / "results" / "selection_v1.csv"
    if not sel.exists(): pytest.skip("results/selection_v1.csv ainda não existe (Dia 4 · Passo 11)")
    por = {}
    for r in csv.DictReader(open(sel, newline="")):
        img = cv2.imread(str(_ROOT / "frames" / r["ficheiro"]), cv2.IMREAD_GRAYSCALE)
        por.setdefault(r["split"], []).append((r["ficheiro"], dhash64(img)))
    pares = quase_duplicados(por, limiar=6)
    assert pares == [], f"{len(pares)} pares quase-duplicados entre splits, ex.: {pares[:3]}"
