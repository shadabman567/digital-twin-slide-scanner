from config.params import KALMAN_Q, KALMAN_R

class KalmanFilter:
    def __init__(self):
        self.Q = KALMAN_Q
        self.R = KALMAN_R
        self.P = 1.0
        self.x = 0.0

    def update(self, measurement):
        self.P = self.P + self.Q
        K = self.P / (self.P + self.R)
        self.x = self.x + K * (measurement - self.x)
        self.P = (1 - K) * self.P
        return self.x

    def reset(self):
        self.P = 1.0
        self.x = 0.0