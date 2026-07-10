from app.tasks import process_frame_batch, run_ai_pipeline


def test_process_frame_batch_returns_metadata():
    result = process_frame_batch(10, [1, 2, 3])
    assert result["video_id"] == 10
    assert result["status"] == "processed"


def test_run_ai_pipeline_lists_expected_stages():
    result = run_ai_pipeline(12)
    assert "tracking" in result["stages"]
