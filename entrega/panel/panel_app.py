
# Panel ADAS Covilhã · E1 vs E2 en CPU · generado por el cuaderno de la semana 3
import time, pathlib, numpy as np, gradio as gr
from ultralytics import YOLO

MODELS = {
    "E1 (solo BDD)":   (YOLO(r"/content/drive/.shortcut-targets-by-id/1lzFG5rceqDEfKj3NakTTSA076RUPLhQs/adas-covilha/results/experiment_records/yolo26n_E1_seed0_final/weights/best.pt"), 0.75),
    "E2 (adaptado)":   (YOLO(r"/content/drive/.shortcut-targets-by-id/1lzFG5rceqDEfKj3NakTTSA076RUPLhQs/adas-covilha/results/experiment_records/yolo26n_E2_ck0_seed0/weights/last.pt"), 0.1),
}

def run(img):
    if img is None:
        return None, None, "Sube una imagen."
    outs, txt = [], []
    for name, (m, thr) in MODELS.items():
        t0 = time.perf_counter()
        r = m.predict(img[:, :, ::-1], imgsz=640, conf=thr, device="cpu", verbose=False)[0]
        ms = (time.perf_counter() - t0) * 1000
        outs.append(r.plot()[:, :, ::-1])
        cls = [m.names[int(c)] for c in r.boxes.cls]
        txt.append(f"**{name}** · umbral {thr} · {ms:.0f} ms en CPU · {len(cls)} detecciones: "
                   + ", ".join(f"{c}×{cls.count(c)}" for c in sorted(set(cls))))
    return outs[0], outs[1], "\n\n".join(txt)

demo = gr.Interface(
    fn=run, inputs=gr.Image(label="Imagen difuminada (validación o demo)"),
    outputs=[gr.Image(label="E1 · solo BDD"), gr.Image(label="E2 · adaptado a Covilhã"), gr.Markdown()],
    title="ADAS Covilhã · E1 vs E2",
    description="Solo imágenes anonimizadas. Nunca imágenes del test.",
    examples=[[str(p)] for p in sorted(pathlib.Path(r"/content/drive/.shortcut-targets-by-id/1lzFG5rceqDEfKj3NakTTSA076RUPLhQs/adas-covilha/results/covilha_val_yolo/images/val").glob("*.jpg"))[:4]],
)

if __name__ == "__main__":
    demo.launch()
