import matplotlib.pyplot as plt
import numpy as np
from config.params import RESULTS_DIR

class Plotter:
    def plot_x_axis(self, t, position, estimated, error_arr):
        plt.figure(figsize=(12, 4))
        plt.subplot(1, 3, 1)
        plt.plot(t, position, 'b', linewidth=2, label='Actual')
        plt.axhline(y=10.0, color='r', linestyle='--', label='Target')
        plt.title("X-Axis Position Control")
        plt.xlabel("Time (s)")
        plt.ylabel("Position (mm)")
        plt.legend()
        plt.grid(True)

        plt.subplot(1, 3, 2)
        plt.plot(t, estimated, 'g', linewidth=2, label='Kalman Estimate')
        plt.plot(t, position, 'b', alpha=0.5, linewidth=1, label='Actual')
        plt.title("Kalman Filter Estimation")
        plt.xlabel("Time (s)")
        plt.ylabel("Position (mm)")
        plt.legend()
        plt.grid(True)

        plt.subplot(1, 3, 3)
        plt.plot(t, error_arr, 'r', linewidth=2)
        plt.title("Position Error")
        plt.xlabel("Time (s)")
        plt.ylabel("Error (mm)")
        plt.grid(True)

        plt.tight_layout()
        plt.savefig(RESULTS_DIR + "x_axis.png")
        plt.show()

    def plot_y_axis(self, t, position, estimated, error_arr):
        plt.figure(figsize=(12, 4))
        plt.subplot(1, 3, 1)
        plt.plot(t, position, 'b', linewidth=2, label='Actual')
        plt.axhline(y=8.0, color='r', linestyle='--', label='Target')
        plt.title("Y-Axis Position Control")
        plt.xlabel("Time (s)")
        plt.ylabel("Position (mm)")
        plt.legend()
        plt.grid(True)

        plt.subplot(1, 3, 2)
        plt.plot(t, estimated, 'g', linewidth=2, label='Kalman Estimate')
        plt.plot(t, position, 'b', alpha=0.5, linewidth=1, label='Actual')
        plt.title("Kalman Filter Estimation")
        plt.xlabel("Time (s)")
        plt.ylabel("Position (mm)")
        plt.legend()
        plt.grid(True)

        plt.subplot(1, 3, 3)
        plt.plot(t, error_arr, 'r', linewidth=2)
        plt.title("Position Error")
        plt.xlabel("Time (s)")
        plt.ylabel("Error (mm)")
        plt.grid(True)

        plt.tight_layout()
        plt.savefig(RESULTS_DIR + "y_axis.png")
        plt.show()

    def plot_trajectory(self, x_points, y_points):
        plt.figure(figsize=(8, 6))
        plt.plot(x_points, y_points, 'b-o', linewidth=2, markersize=8, label='Scan Path')
        plt.title("X-Y Stage Scan Trajectory\n(MorphoLens Slide Scanner Pattern)")
        plt.xlabel("X Position (mm)")
        plt.ylabel("Y Position (mm)")
        plt.grid(True)
        plt.legend()
        plt.tight_layout()
        plt.savefig(RESULTS_DIR + "trajectory.png")
        plt.show()

    def plot_disturbance(self, t, position):
        plt.figure(figsize=(8, 4))
        plt.plot(t, position, 'b', linewidth=2, label='Position')
        plt.axhline(y=10.0, color='r', linestyle='--', label='Target')
        plt.axvline(x=1.0, color='orange', linestyle='--', label='Disturbance')
        plt.title("Disturbance Rejection - PID Recovery")
        plt.xlabel("Time (s)")
        plt.ylabel("Position (mm)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(RESULTS_DIR + "disturbance.png")
        plt.show()

    def plot_fault(self, signal, faults, threshold):
        plt.figure(figsize=(10, 4))
        plt.plot(signal, 'b', linewidth=1, label='Sensor Signal')
        plt.axhline(y=threshold, color='r', linestyle='--', linewidth=2, label='Threshold (3σ)')
        plt.fill_between(range(len(signal)), threshold, signal,
                         where=faults, color='red', alpha=0.4, label='Fault Detected')
        plt.title("Fault Detection - 3 Sigma Method")
        plt.xlabel("Sample")
        plt.ylabel("Position (mm)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(RESULTS_DIR + "fault_detection.png")
        plt.show()