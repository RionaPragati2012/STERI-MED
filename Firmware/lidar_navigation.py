import time
from rplidar import RPLidar
from sterimed_controller import set_drive

LIDAR_PORT = "/dev/ttyUSB0"
STOP_DISTANCE_MM = 400.0
TURN_DISTANCE_MM = 650.0
CRUISE_SPEED = 0.50

def evaluate_sector(scan_points):
    """Find minimum distance in front (-30 to +30 deg), left, and right sectors."""
    front_min = float("inf")
    left_min = float("inf")
    right_min = float("inf")

    for _, angle, distance in scan_points:
        if distance <= 0:
            continue
        if angle >= 330 or angle <= 30:
            front_min = min(front_min, distance)
        elif 30 < angle <= 110:
            right_min = min(right_min, distance)
        elif 250 <= angle < 330:
            left_min = min(left_min, distance)

    return front_min, left_min, right_min

def run_autonomous_navigation(duration_sec: int = 30):
    """Run 360-degree RPLIDAR A1 corridor obstacle avoidance."""
    lidar = RPLidar(LIDAR_PORT)
    start_time = time.time()

    try:
        for scan in lidar.iter_scans(max_buf_meas=500):
            if time.time() - start_time >= duration_sec:
                break

            front_dist, left_dist, right_dist = evaluate_sector(scan)

            if front_dist < STOP_DISTANCE_MM:
                set_drive(0.0, 0.0)
                time.sleep(0.15)
                if left_dist >= right_dist:
                    set_drive(-0.40, 0.40)
                else:
                    set_drive(0.40, -0.40)
                time.sleep(0.35)
            elif front_dist < TURN_DISTANCE_MM:
                if left_dist >= right_dist:
                    set_drive(0.25, CRUISE_SPEED)
                else:
                    set_drive(CRUISE_SPEED, 0.25)
            else:
                set_drive(CRUISE_SPEED, CRUISE_SPEED)
    finally:
        set_drive(0.0, 0.0)
        lidar.stop()
        lidar.disconnect()

if __name__ == "__main__":
    run_autonomous_navigation()
