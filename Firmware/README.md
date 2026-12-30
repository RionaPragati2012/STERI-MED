# STERI-MED Raspberry Pi 5 Firmware

## Installation
```bash
sudo apt update && sudo apt install -y libzbar0 python3-opencv
pip install -r requirements.txt
```

## Hardware GPIO Mapping
* **GPIO 17:** Magnetic Reed Door Interlock (`LOW = Closed / Safe`)
* **GPIO 27:** 275 nm UV-C Sterilization MOSFET Gate (`HIGH = ON`)
* **GPIO 18 / 19:** Sorting Chute & Chamber Door PWM Servos
* **GPIO 12, 5 / GPIO 13, 6:** Left & Right 4WD Motor Driver PWM + Direction
* **`/dev/ttyUSB0`:** Slamtec RPLIDAR A1M8 Serial Stream
