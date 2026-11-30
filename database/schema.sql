CREATE TABLE IF NOT EXISTS patient (
    patient_id VARCHAR(32) PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    ward_bed_no VARCHAR(32) NOT NULL,
    risk_profile VARCHAR(32) NOT NULL,
    cctv_consent BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE IF NOT EXISTS sensor_node (
    node_id VARCHAR(32) PRIMARY KEY,
    patient_id VARCHAR(32) REFERENCES patient(patient_id),
    modality_type VARCHAR(32) NOT NULL,
    sampling_hz INTEGER NOT NULL,
    room_zone VARCHAR(64) NOT NULL
);

CREATE TABLE IF NOT EXISTS vitals_log (
    log_id BIGSERIAL PRIMARY KEY,
    node_id VARCHAR(32) REFERENCES sensor_node(node_id),
    heart_rate_bpm REAL,
    hrv_rmssd REAL,
    accel_svm REAL,
    timestamp_ms BIGINT NOT NULL
);

CREATE TABLE IF NOT EXISTS radar_vision_log (
    frame_id BIGSERIAL PRIMARY KEY,
    node_id VARCHAR(32) REFERENCES sensor_node(node_id),
    z_centroid_m REAL,
    gaze_delta_theta REAL,
    action_prob REAL,
    timestamp_ms BIGINT NOT NULL
);

CREATE TABLE IF NOT EXISTS alert_event (
    alert_id VARCHAR(36) PRIMARY KEY,
    patient_id VARCHAR(32) REFERENCES patient(patient_id),
    risk_category VARCHAR(64) NOT NULL,
    fused_score REAL NOT NULL,
    ack_status BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
