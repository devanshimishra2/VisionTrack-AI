import pytest

from app.schemas.ai import PipelineRequest
from app.services.ai import build_pipeline_plan, build_search_intent


def test_pipeline_plan_includes_optional_stages():
    result = build_pipeline_plan(PipelineRequest(video_id=42, analyze_faces=True))
    stages = [stage.stage for stage in result.stages]
    assert "face_analysis" in stages
    assert "report_generation" in stages


@pytest.mark.parametrize("query, expected", [
    ("Show all white SUVs after 8 PM", "vehicle_search"),
    ("Find abandoned object near gate", "abandoned_object_search"),
    ("crowd around the entrance", "crowd_analysis"),
])
def test_search_intent_detection(query, expected):
    intent = build_search_intent(query)
    assert intent["intent"] == expected
