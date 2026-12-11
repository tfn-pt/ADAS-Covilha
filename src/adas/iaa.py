"""Concordância entre caixas (golden20 e IAA). Caixas COCO [x, y, w, h]; match por classe com IoU >= 0.5."""
from __future__ import annotations
import itertools
from collections import defaultdict

def iou(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1]); x1, y1 = min(a[0]+a[2], b[0]+b[2]), min(a[1]+a[3], b[1]+b[3])
    i = max(0, x1-x0) * max(0, y1-y0); u = a[2]*a[3] + b[2]*b[3] - i
    return i / u if u > 0 else 0.0

def agrupar(coco):
    """{(image_file_name, classe): [bbox,...]} a partir de um COCO."""
    nome = {i["id"]: i["file_name"] for i in coco["images"]}; cat = {c["id"]: c["name"] for c in coco["categories"]}
    d = defaultdict(list)
    for a in coco["annotations"]: d[(nome[a["image_id"]], cat[a["category_id"]])].append(a["bbox"])
    return d

def comparar(ref, outro, thr=0.5):
    """Match guloso por IoU. Devolve {classe: {tp, fp, fn}} tratando 'ref' como verdade."""
    res = defaultdict(lambda: {"tp": 0, "fp": 0, "fn": 0})
    for k in set(ref) | set(outro):
        classe = k[1]; R, O = list(ref.get(k, [])), list(outro.get(k, [])); usados = set()
        pares = sorted(((iou(r, o), i, j) for i, r in enumerate(R) for j, o in enumerate(O)), reverse=True)
        ri = set()
        for v, i, j in pares:
            if v >= thr and i not in ri and j not in usados: ri.add(i); usados.add(j); res[classe]["tp"] += 1
        res[classe]["fn"] += len(R) - len(ri); res[classe]["fp"] += len(O) - len(usados)
    return dict(res)

def f1(r):
    tp, fp, fn = r["tp"], r["fp"], r["fn"]; d = 2*tp + fp + fn
    return 2*tp / d if d else 1.0

def golden(coco_ref, coco_conv, thr=0.5):
    """golden20: à mão (ref) vs conversor. Passa se cada classe tiver F1 >= 0.9 (limiar combinado: ajustar se preciso)."""
    r = comparar(agrupar(coco_ref), agrupar(coco_conv), thr); return {c: {**v, "f1": round(f1(v), 3)} for c, v in r.items()}

def iaa(cocos, thr=0.5):
    """IAA: F1 médio entre todos os pares de anotadores, por classe e global."""
    ag = [agrupar(c) for c in cocos]; por = defaultdict(list); glob = []
    for a, b in itertools.combinations(range(len(ag)), 2):
        r = comparar(ag[a], ag[b], thr); tot = {"tp": 0, "fp": 0, "fn": 0}
        for c, v in r.items():
            por[c].append(f1(v)); [tot.__setitem__(k, tot[k] + v[k]) for k in tot]
        glob.append(f1(tot))
    return {"global": round(sum(glob)/len(glob), 3), "por_classe": {c: round(sum(v)/len(v), 3) for c, v in por.items()}}
