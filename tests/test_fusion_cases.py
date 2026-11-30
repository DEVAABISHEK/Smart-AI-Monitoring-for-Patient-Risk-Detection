from models.multimodal_fusion import compute_fused_risk


def test_restroom_fall_override():
    res = compute_fused_risk(s_vit=0.40, s_rad=0.95, s_vis=0.0, s_gaze=0.0)
    assert res["severity"] == "SEVERE"


def test_false_alarm_suppression():
    res = compute_fused_risk(s_vit=0.10, s_rad=0.05, s_vis=0.70, s_gaze=0.10)
    assert res["severity"] == "LOW"
