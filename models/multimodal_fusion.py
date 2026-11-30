from dataclasses import dataclass


@dataclass
class FusionWeights:
    w_vitals: float = 0.25
    w_radar: float = 0.30
    w_visual: float = 0.30
    w_gaze: float = 0.15


def compute_fused_risk(
    s_vit: float,
    s_rad: float,
    s_vis: float,
    s_gaze: float,
    weights: FusionWeights = FusionWeights(),
    severe_thresh: float = 0.75,
    moderate_thresh: float = 0.60,
    critical_radar_thresh: float = 0.90,
) -> dict:
    score = round(
        weights.w_vitals * s_vit
        + weights.w_radar * s_rad
        + weights.w_visual * s_vis
        + weights.w_gaze * s_gaze,
        3,
    )
    if score >= severe_thresh or s_rad >= critical_radar_thresh:
        severity = "SEVERE"
    elif score >= moderate_thresh:
        severity = "MODERATE"
    else:
        severity = "LOW"
    return {"fused_score": score, "severity": severity}
