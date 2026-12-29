import time
import cv2
from pyzbar.pyzbar import decode
from gpiozero import DigitalInputDevice, DigitalOutputDevice, AngularServo, PWMOutputDevice

# ==========================================
# STERI-MED Raspberry Pi 5 Pin Configuration
# ==========================================
# Magnetic Reed Door Interlock (LOW = Door Closed & Safe)
door_sensor = DigitalInputDevice(17, pull_up=True)

# 275nm UV-C LED Strip MOSFET Gate Control
uvc_mosfet = DigitalOutputDevice(27, initial_value=False)

# Multi-Channel Sorting Chute & Bay Door Servos
chute_servo = AngularServo(18, min_angle=0, max_angle=180, min_pulse_width=0.0005, max_pulse_width=0.0025)
door_servo = AngularServo(19, min_angle=0, max_angle=90, min_pulse_width=0.0005, max_pulse_width=0.0025)

# 4WD Differential Drive Motor Driver Pins
left_pwm = PWMOutputDevice(12, frequency=1000)
left_dir = DigitalOutputDevice(5)
right_pwm = PWMOutputDevice(13, frequency=1000)
right_dir = DigitalOutputDevice(6)

# Prescription Barcode -> Sorting Chute Mapping
WARD_CHUTE_MAP = {
    "RX-WARD-A1": 25,
    "RX-WARD-B2": 70,
    "RX-WARD-C3": 115,
    "RX-WARD-D4": 160,
}

def set_drive(left_speed: float, right_speed: float):
    """Set 4WD rover speed (-1.0 to 1.0)."""
    left_dir.value = 1 if left_speed >= 0 else 0
    right_dir.value = 1 if right_speed >= 0 else 0
    left_pwm.value = min(abs(left_speed), 1.0)
    right_pwm.value = min(abs(right_speed), 1.0)

def scan_prescription_code(timeout_sec: int = 15):
    """Scan prescription QR/barcode via Raspberry Pi Camera Module 3."""
    cap = cv2.VideoCapture(0)
    start_time = time.time()
    verified_code = None

    while time.time() - start_time < timeout_sec:
        ret, frame = cap.read()
        if not ret:
            continue
        for barcode in decode(frame):
            code_data = barcode.data.decode("utf-8").strip()
            if code_data in WARD_CHUTE_MAP:
                verified_code = code_data
                break
        if verified_code:
            break

    cap.release()
    return verified_code

def run_sterilization_cycle(duration_sec: int = 30):
    """Close chamber door and run 275nm UV-C cycle with live door interlock."""
    door_servo.angle = 0  # Lock bay door closed
    time.sleep(0.8)

    if door_sensor.is_active:
        print("[SAFETY ABORT] Chamber door not sealed. UV-C locked out.")
        uvc_mosfet.off()
        return False

    print(f"[STERI-MED] Starting {duration_sec}s UV-C sterilization cycle...")
    uvc_mosfet.on()
    start = time.time()

    while time.time() - start < duration_sec:
        if door_sensor.is_active:
            uvc_mosfet.off()
            print("[EMERGENCY CUTOFF] Chamber door opened during cycle!")
            return False
        time.sleep(0.1)

    uvc_mosfet.off()
    print("[STERI-MED] UV-C sterilization complete.")
    return True

def main():
    print("[STERI-MED] System initialized. Ready for prescription scan.")
    rx_code = scan_prescription_code()
    if not rx_code:
        print("[STERI-MED] No valid prescription detected.")
        return

    target_angle = WARD_CHUTE_MAP[rx_code]
    print(f"[STERI-MED] Verified {rx_code} -> Routing chute to {target_angle} deg")
    chute_servo.angle = target_angle
    time.sleep(1.0)

    if run_sterilization_cycle(duration_sec=30):
        print("[STERI-MED] Sterile payload ready for autonomous ward dispatch.")
        set_drive(0.55, 0.55)
        time.sleep(2.0)
        set_drive(0.0, 0.0)

if __name__ == "__main__":
    main()
