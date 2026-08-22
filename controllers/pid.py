from config.params import KP, KI, KD, DT

class PIDController:
    def __init__(self):
        self.kp = KP
        self.ki = KI
        self.kd = KD
        self.integral = 0.0
        self.prev_error = 0.0

    def compute(self, target, current):
        error = target - current
        self.integral += error * DT
        derivative = (error - self.prev_error) / DT
        output = self.kp * error + self.ki * self.integral + self.kd * derivative
        self.prev_error = error
        return output

    def reset(self):
        self.integral = 0.0
        self.prev_error = 0.0