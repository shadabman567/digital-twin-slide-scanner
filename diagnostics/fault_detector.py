import numpy as np
from config.params import FAULT_THRESHOLD_SIGMA

class FaultDetector:
    def __init__(self):
        self.mean = None
        self.std = None
        self.threshold = None

    def calibrate(self, normal_data):
        self.mean = np.mean(normal_data)
        self.std = np.std(normal_data)
        self.threshold = self.mean + FAULT_THRESHOLD_SIGMA * self.std

    def detect(self, signal):
        if self.threshold is None:
            raise Exception("Calibrate first!")
        faults = signal > self.threshold
        fault_count = np.sum(faults)
        return faults, fault_count

    def get_threshold(self):
        return self.threshold