
from adas.alerts import AlertsEngine, prioritize_alerts


def simular_cenario(caixas):
    engine = AlertsEngine(growth_threshold=1.5)
    resultados = []

    for bbox in caixas:
        tracks = [{
            "track_id": 1,
            "bbox": bbox,
            "class_name": "car"
        }]

        alerts = engine.update(
            tracks=tracks,
            frame_width=640
        )

        resultados.append(
            any(alert["type"] == "collision" for alert in alerts)
        )

    return resultados


def test_aproximacao():
    resultados = simular_cenario([
        [290, 100, 310, 120],
        [280, 90, 320, 130],
        [270, 80, 330, 140]
    ])
    assert any(resultados)


def test_objeto_parado():
    resultados = simular_cenario([
        [280, 100, 320, 140],
        [280, 100, 320, 140],
        [280, 100, 320, 140]
    ])
    assert not any(resultados)


def test_afastamento():
    resultados = simular_cenario([
        [270, 90, 330, 150],
        [280, 100, 320, 140],
        [290, 110, 310, 130]
    ])
    assert not any(resultados)


def test_prioridade_alertas():
    alerts = [
        {"type": "degraded_conditions"},
        {"type": "red_light"},
        {"type": "collision"},
        {"type": "pedestrian"}
    ]

    ordered = prioritize_alerts(alerts)

    expected = [
        "collision",
        "pedestrian",
        "red_light",
        "degraded_conditions"
    ]

    assert [alert["type"] for alert in ordered] == expected
