from adas.tracker import Tracker, calcular_iou


def test_iou_caixas_iguais():
    assert calcular_iou([0, 0, 10, 10], [0, 0, 10, 10]) == 1.0


def test_iou_sem_intersecao():
    assert calcular_iou([0, 0, 10, 10], [20, 20, 30, 30]) == 0.0


def test_mantem_id_entre_fotogramas():
    tracker = Tracker()

    primeiro = tracker.update([
        {"bbox": [0, 0, 100, 100], "class_name": "car", "confidence": 0.9}
    ])

    segundo = tracker.update([
        {"bbox": [5, 5, 105, 105], "class_name": "car", "confidence": 0.9}
    ])

    assert primeiro[0]["track_id"] == segundo[0]["track_id"]


def test_nova_classe_recebe_novo_id():
    tracker = Tracker()

    primeiro = tracker.update([
        {"bbox": [0, 0, 100, 100], "class_name": "car"}
    ])

    segundo = tracker.update([
        {"bbox": [0, 0, 100, 100], "class_name": "person"}
    ])

    assert primeiro[0]["track_id"] != segundo[0]["track_id"]


def test_track_desaparece_depois_de_max_age():
    tracker = Tracker(max_age=1)

    tracker.update([
        {"bbox": [0, 0, 100, 100], "class_name": "car"}
    ])

    tracker.update([])
    tracker.update([])

    assert len(tracker.tracks) == 0


def test_reset():
    tracker = Tracker()

    tracker.update([
        {"bbox": [0, 0, 100, 100], "class_name": "car"}
    ])

    tracker.reset()

    assert len(tracker.tracks) == 0
    assert tracker.next_id == 1
