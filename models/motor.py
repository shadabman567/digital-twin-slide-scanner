import numpy as np
from config.params import MOTOR_GAIN, MOTOR_TAU, DT

class DCMotor:
    def __init__(self):
        self.gain = MOTOR_GAIN
        self.tau = MOTOR_TAU
        self.position = 0.0
        self.velocity = 0.0

    def step(self, control_input):
        control_input = np.clip(control_input, -100, 100)
        self.position += control_input * self.gain * DT
        return self.position

    def reset(self):
        self.position = 0.0
        self.velocity = 0.0