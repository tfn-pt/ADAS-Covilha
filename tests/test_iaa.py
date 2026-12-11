from adas.iaa import iou, golden, iaa
def coco(boxes):
    return {"images": [{"id": 1, "file_name": "a.jpg"}], "categories": [{"id": 1, "name": "car"}, {"id": 2, "name": "person"}],
            "annotations": [{"id": i, "image_id": 1, "category_id": c, "bbox": b} for i, (c, b) in enumerate(boxes)]}
def test_iou(): assert iou([0, 0, 10, 10], [0, 0, 10, 10]) == 1 and iou([0, 0, 10, 10], [20, 20, 5, 5]) == 0
def test_golden_igual():
    r = golden(coco([(1, [0, 0, 10, 10])]), coco([(1, [1, 1, 10, 10])])); assert r["car"]["f1"] == 1.0
def test_golden_classe_errada():
    r = golden(coco([(1, [0, 0, 10, 10])]), coco([(2, [0, 0, 10, 10])])); assert r["car"]["fn"] == 1 and r["person"]["fp"] == 1
def test_iaa_tres_iguais(): assert iaa([coco([(1, [0, 0, 10, 10])])]*3)["global"] == 1.0
def test_iaa_um_discorda():
    a = coco([(1, [0, 0, 10, 10])]); b = coco([(1, [100, 100, 10, 10])])
    assert iaa([a, a, b])["global"] < 1.0
