"""Tracker simples baseado em IoU para YOLO26n e SSDlite320."""

from __future__ import annotations


def calcular_iou(box_a, box_b):
    """Calcula IoU entre duas caixas no formato [x1, y1, x2, y2]."""

    x1 = max(box_a[0], box_b[0])
    y1 = max(box_a[1], box_b[1])
    x2 = min(box_a[2], box_b[2])
    y2 = min(box_a[3], box_b[3])

    inter = max(0.0, x2 - x1) * max(0.0, y2 - y1)

    area_a = max(0.0, box_a[2] - box_a[0]) * max(0.0, box_a[3] - box_a[1])
    area_b = max(0.0, box_b[2] - box_b[0]) * max(0.0, box_b[3] - box_b[1])

    uniao = area_a + area_b - inter

    return inter / uniao if uniao > 0 else 0.0


class Tracker:
    """Associa deteções consecutivas através de IoU e mantém IDs."""

    def __init__(self, iou_threshold=0.3, max_age=2):
        if not 0 <= iou_threshold <= 1:
            raise ValueError("iou_threshold deve estar entre 0 e 1")
        if max_age < 0:
            raise ValueError("max_age não pode ser negativo")

        self.iou_threshold = iou_threshold
        self.max_age = max_age
        self.next_id = 1
        self.tracks = {}

    def update(self, detections):
        """
        Recebe:
            [{"bbox": [x1,y1,x2,y2],
              "class_name": "car",
              "confidence": 0.9}]

        Devolve os objetos detetados com track_id.
        """

        for det in detections:
            if "bbox" not in det or "class_name" not in det:
                raise ValueError("Cada deteção precisa de bbox e class_name")

        # Envelhecer os tracks existentes
        for track in self.tracks.values():
            track["missed"] += 1

        # Criar possíveis associações por IoU
        candidatos = []

        for track_id, track in self.tracks.items():
            for i, det in enumerate(detections):
                if track["class_name"] != det["class_name"]:
                    continue

                iou = calcular_iou(track["bbox"], det["bbox"])

                if iou >= self.iou_threshold:
                    candidatos.append((iou, track_id, i))

        # Associação gulosa: maior IoU primeiro
        candidatos.sort(reverse=True)

        tracks_usados = set()
        detections_usadas = set()

        for iou, track_id, i in candidatos:
            if track_id in tracks_usados or i in detections_usadas:
                continue

            det = detections[i]
            track = self.tracks[track_id]

            track["bbox"] = list(det["bbox"])
            track["confidence"] = det.get("confidence", 0.0)
            track["missed"] = 0
            track["age"] += 1

            tracks_usados.add(track_id)
            detections_usadas.add(i)

        # Criar novos tracks para deteções não associadas
        for i, det in enumerate(detections):
            if i in detections_usadas:
                continue

            track_id = self.next_id
            self.next_id += 1

            self.tracks[track_id] = {
                "track_id": track_id,
                "bbox": list(det["bbox"]),
                "class_name": det["class_name"],
                "confidence": det.get("confidence", 0.0),
                "age": 1,
                "missed": 0
            }

        # Remover tracks demasiado antigos
        self.tracks = {
            track_id: track
            for track_id, track in self.tracks.items()
            if track["missed"] <= self.max_age
        }

        # Devolver apenas os tracks detetados neste fotograma
        return [
            dict(track)
            for track in self.tracks.values()
            if track["missed"] == 0
        ]

    def reset(self):
        """Reinicia o estado do tracker."""
        self.tracks.clear()
        self.next_id = 1
