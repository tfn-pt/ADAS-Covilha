from adas.alerts import AlertsEngine


def test_alerta_peao():
    engine = AlertsEngine()

    tracks = [
        {
            "track_id": 1,
            "bbox": [300, 100, 350, 200],
            "class_name": "person"
        }
    ]

    alerts = engine.update(tracks, frame_width=640)

    assert any(a["type"] == "pedestrian" for a in alerts)


def test_alerta_colisao():
    engine = AlertsEngine(growth_threshold=1.5)

    primeiro = [
        {
            "track_id": 1,
            "bbox": [280, 100, 320, 140],
            "class_name": "car"
        }
    ]

    segundo = [
        {
            "track_id": 1,
            "bbox": [270, 90, 330, 150],
            "class_name": "car"
        }
    ]

    engine.update(primeiro, frame_width=640)
    alerts = engine.update(segundo, frame_width=640)

    assert any(a["type"] == "collision" for a in alerts)


def test_alerta_semaforo_vermelho():
    engine = AlertsEngine()

    alerts = engine.update(
        tracks=[],
        frame_width=640,
        traffic_light_color="red"
    )

    assert any(a["type"] == "red_light" for a in alerts)


def test_alerta_condicoes_degradadas():
    engine = AlertsEngine()

    alerts = engine.update(
        tracks=[],
        frame_width=640,
        degraded=True
    )

    assert any(a["type"] == "degraded_conditions" for a in alerts)


def test_sem_alertas_quando_condicoes_nao_se_verificam():
    engine = AlertsEngine()

    tracks = [
        {
            "track_id": 1,
            "bbox": [10, 100, 50, 140],
            "class_name": "car"
        }
    ]

    alerts = engine.update(
        tracks=tracks,
        frame_width=640,
        traffic_light_color="green",
        degraded=False
    )

    assert alerts == []


def test_reset_alertas():
    engine = AlertsEngine()

    engine.update(
        tracks=[
            {
                "track_id": 1,
                "bbox": [280, 100, 320, 140],
                "class_name": "car"
            }
        ],
        frame_width=640
    )

    engine.reset()

    assert engine.previous_areas == {}
