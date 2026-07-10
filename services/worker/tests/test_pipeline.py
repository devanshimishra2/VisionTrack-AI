from app.pipeline import build_pipeline_plan, build_search_intent


def test_worker_pipeline_includes_tracking_and_ocr():
    pipeline = build_pipeline_plan(7, analyze_faces=True)
    stages = [stage["stage"] for stage in pipeline["stages"]]

    assert "tracking" in stages
    assert "ocr" in stages
    assert "face_analysis" in stages


def test_worker_search_intent_maps_white_suv():
    intent = build_search_intent("Show all white SUVs after 8 PM")

    assert intent["intent"] == "vehicle_search"
    assert intent["vehicle_color"] == "white"
