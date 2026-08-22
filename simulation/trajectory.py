import numpy as np
from config.params import SCAN_POINTS, SCAN_X_MAX, SCAN_Y_MAX, DT, SIM_TIME_DIST, TARGET_X, KP, KI, KD
from models.motor import DCMotor
from controllers.pid import PIDController

class TrajectoryPlanner:
    def __init__(self):
        self.motor_x = DCMotor()
        self.motor_y = DCMotor()
        self.pid_x = PIDController()
        self.pid_y = PIDController()

    def generate_scan_path(self):
        x_points = np.linspace(0, SCAN_X_MAX, SCAN_POINTS)
        y_points = np.array([(i % 2) * SCAN_Y_MAX for i in range(SCAN_POINTS)], dtype=float)
        return x_points, y_points

    def run_disturbance_test(self):
        t = np.arange(0, SIM_TIME_DIST, DT)
        position = np.zeros(len(t))

        self.motor_x.reset()
        self.pid_x.reset()

        for i in range(1, len(t)):
            disturbance = 3.0 if 1.0 <= t[i] <= 1.05 else 0.0
            output = self.pid_x.compute(TARGET_X, position[i-1])
            position[i] = self.motor_x.step(output + disturbance)

        return t, position