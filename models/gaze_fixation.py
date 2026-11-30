from collections import deque
import numpy as np


class GazeFixationTracker:
    def __init__(self, window_size: int = 18000, variance_thresh: float = 5.0):
        self.pose_history = deque(maxlen=window_size)
        self.variance_thresh = variance_thresh

    def update_and_check(self, yaw: float, pitch: float, roll: float) -> tuple[bool, float]:
        self.pose_history.append(np.array([yaw, pitch, roll], dtype=np.float32))
        if len(self.pose_history) < self.pose_history.maxlen:
            return False, 0.0
        arr = np.asarray(self.pose_history)
        delta_theta = float(np.sqrt(np.mean(np.sum((arr - np.mean(arr, axis=0)) ** 2, axis=1))))
        return (delta_theta < self.variance_thresh), delta_theta
