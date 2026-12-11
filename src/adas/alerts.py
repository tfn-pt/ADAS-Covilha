"""Regras exploratórias de alertas ADAS v0."""

from __future__ import annotations


class AlertsEngine:

    def __init__(
        self,
        corridor_x=(0.25, 0.75),
        growth_threshold=1.5
    ):
        if not 0 <= corridor_x[0] < corridor_x[1] <= 1:
            raise ValueError("corredor inválido")

        if growth_threshold <= 1:
            raise ValueError("growth_threshold deve ser superior a 1")

        self.corridor_x = corridor_x
        self.growth_threshold = growth_threshold
        self.previous_areas = {}

    def update(
        self,
        tracks,
        frame_width,
        traffic_light_color=None,
        degraded=False
    ):
        """
        tracks: objetos devolvidos pelo Tracker.
        frame_width: largura do fotograma.
        traffic_light_color: 'red', 'yellow', 'green' ou None.
        degraded: indicador externo de condições degradadas.
        """

        if frame_width <= 0:
            raise ValueError("frame_width deve ser positivo")

        alerts = []

        for track in tracks:
            track_id = track["track_id"]
            bbox = track["bbox"]
            class_name = track["class_name"]

            x1, y1, x2, y2 = bbox

            width = max(0, x2 - x1)
            height = max(0, y2 - y1)
            area = width * height

            # Alerta de peão
            if class_name == "person":
                alerts.append({
                    "type": "pedestrian",
                    "track_id": track_id,
                    "message": "Peão detetado"
                })

            # Corredor central da imagem
            centro_x = (x1 + x2) / 2
            centro_relativo = centro_x / frame_width

            dentro_corredor = (
                self.corridor_x[0]
                <= centro_relativo
                <= self.corridor_x[1]
            )

            # Crescimento da caixa do mesmo objeto
            area_anterior = self.previous_areas.get(track_id)

            crescimento = (
                area / area_anterior
                if area_anterior and area_anterior > 0
                else 1.0
            )

            if (
                class_name in {"car", "bus", "truck", "person"}
                and dentro_corredor
                and area_anterior is not None
                and crescimento >= self.growth_threshold
            ):
                alerts.append({
                    "type": "collision",
                    "track_id": track_id,
                    "message": "Possível risco de colisão",
                    "area_growth": crescimento
                })

            self.previous_areas[track_id] = area

        # Informação de cor fornecida por outro componente
        if traffic_light_color == "red":
            alerts.append({
                "type": "red_light",
                "track_id": None,
                "message": "Semáforo vermelho identificado"
            })

        # Indicador externo de condições degradadas
        if degraded:
            alerts.append({
                "type": "degraded_conditions",
                "track_id": None,
                "message": "Condições de imagem degradadas"
            })

        return alerts

    def reset(self):
        """Reinicia o histórico de áreas."""
        self.previous_areas.clear()


# Ordem de prioridade dos alertas
ALERT_PRIORITY = {
    "collision": 1,
    "pedestrian": 2,
    "red_light": 3,
    "degraded_conditions": 4
}

def prioritize_alerts(alerts):
    """Ordena os alertas por ordem de prioridade."""
    return sorted(
        alerts,
        key=lambda alert: ALERT_PRIORITY.get(alert["type"], 999)
    )
