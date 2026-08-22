import numpy as np
from simulation.x_axis import XAxisSimulation
from simulation.y_axis import YAxisSimulation
from simulation.trajectory import TrajectoryPlanner
from diagnostics.fault_detector import FaultDetector
from visualization.plotter import Plotter
from config.params import NORMAL_SAMPLES, FAULT_SAMPLES, FAULT_START, FAULT_END, FAULT_MAGNITUDE

print("=" * 50)
print("Digital Twin - Precision Slide Scanner")
print("=" * 50)

plotter = Plotter()

print("\n[1/5] Running X-Axis Simulation...")
x_sim = XAxisSimulation()
t, pos_x, est_x, err_x = x_sim.run()
plotter.plot_x_axis(t, pos_x, est_x, err_x)

print("[2/5] Running Y-Axis Simulation...")
y_sim = YAxisSimulation()
t, pos_y, est_y, err_y = y_sim.run()
plotter.plot_y_axis(t, pos_y, est_y, err_y)

print("[3/5] Running Trajectory Planning...")
traj = TrajectoryPlanner()
x_points, y_points = traj.generate_scan_path()
plotter.plot_trajectory(x_points, y_points)

print("[4/5] Running Disturbance Rejection Test...")
t_dist, pos_dist = traj.run_disturbance_test()
plotter.plot_disturbance(t_dist, pos_dist)

print("[5/5] Running Fault Detection...")
np.random.seed(42)
normal_signal = np.random.normal(10, 0.2, NORMAL_SAMPLES)
fault_signal = np.random.normal(10, 0.2, FAULT_SAMPLES)
fault_signal[FAULT_START:FAULT_END] += FAULT_MAGNITUDE
full_signal = np.concatenate([normal_signal, fault_signal])

detector = FaultDetector()
detector.calibrate(normal_signal)
faults, count = detector.detect(full_signal)
print(f"Faults detected: {count} samples")
plotter.plot_fault(full_signal, faults, detector.get_threshold())

print("\n" + "=" * 50)
print("PROJECT COMPLETE! Results saved in results/")
print("=" * 50)