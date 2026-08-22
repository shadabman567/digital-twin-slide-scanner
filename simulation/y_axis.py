import numpy as np
from config.params import DT, SIM_TIME_PID, TARGET_Y
from models.motor import DCMotor
from models.kalman import KalmanFilter
from controllers.pid import PIDController

class YAxisSimulation:
    def __init__(self):
        self.motor = DCMotor()
        self.kalman = KalmanFilter()
        self.pid = PIDController()
        self.t = np.arange(0, SIM_TIME_PID, DT)

    def run(self):
        position = np.zeros(len(self.t))
        estimated = np.zeros(len(self.t))
        error_arr = np.zeros(len(self.t))

        self.motor.reset()
        self.pid.reset()
        self.kalman.reset()

        for i in range(1, len(self.t)):
            noisy = position[i-1] + np.random.normal(0, 0.1)
            est = self.kalman.update(noisy)
            output = self.pid.compute(TARGET_Y, est)
            position[i] = self.motor.step(output)
            estimated[i] = est
            error_arr[i] = TARGET_Y - position[i]

        return self.t, position, estimated, error_arr