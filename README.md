# STERI-MED (Sterile Medication & Automated Ward Delivery Rover)

![STERI-MED Banner](Images/banner.png)

An autonomous hospital pharmacy sorting and UV-C sterilization delivery rover powered by a **Raspberry Pi 5** and computer vision. Designed from scratch in **Onshape** and **KiCad** to scan patient prescription barcodes/QR codes, automatically sort doses into a sealed compartment, run an interlocked `275 nm` UV-C sterilization cycle, and navigate safely to hospital wards.

* **3D CAD Source (Onshape):** [View Full STERI-MED Assembly in Onshape](https://cad.onshape.com/documents/ba1eb0aafa1b690f1fec0d7f/w/f9515d78fffb3d8beb65a277/e/e884fa993667d6b293342764?renderMode=0&uiState=6b3456e025fedb416b6e5086)

## Hardware & PCB Previews

### Full 3D CAD Assembly
![Full 3D Model](Images/3d-model1.png)

## System Architecture
* **Mechanical Chassis & Sorting Mechanism (`CAD/`):** Custom 3D-printed 4WD rover chassis with an enclosed `275 nm` UV-C sterilization bay, magnetic reed safety door interlock, four top-loading pill/vial sorting tubes, and a forward LiDAR turret mount.
* **Custom Power & Motor Carrier PCB (`PCB/`):** 2-layer KiCad carrier board integrating `12V -> 5.1V 5A` high-current buck regulation for the Raspberry Pi 5, dual H-bridge DC motor drivers, PWM servo headers, and MOSFET switching for the UV-C LEDs.
* **Vision & Autonomous Navigation (`Firmware/`):** Python OpenCV + ZBar prescription barcode verification, 360° RPLIDAR obstacle avoidance, and real-time safety-interlocked UV-C cycle control.

## Wiring & GPIO Pinout Table

| Subsystem / Header | Pin / Signal | Connects To |
| :--- | :--- | :--- |
| **J1 (Battery XT60)** | `12V DC (3S LiPo)` / `GND` | Main `11.1V–12.6V` Battery Pack + `5A` Fuse |
| **U1 (5.1V 5A Buck)** | `VIN_12V` -> `5.1V / GND` | Raspberry Pi 5 (`5V` Power Rail) |
| **J3 (Door Interlock)** | `GPIO 17` / `GND` | Magnetic Reed Chamber Lid Switch (`LOW = Closed`) |
| **Q1 (UV-C MOSFET)** | `GPIO 27` (`UV_CTRL`) | IRLZ44N Gate -> `12V` `275 nm` UV-C LED Strip |
| **J4 / J5 (Servos)** | `GPIO 18` / `GPIO 19` + `5V` | Multi-Channel Chute Servo & Bay Door Servo |
| **J6 / J7 (Drive Motors)** | `GPIO 12, 5` / `GPIO 13, 6` | Dual H-Bridge Driver -> 4× `12V` Geared Motors |
| **USB / CSI Ports** | `MIPI CSI-2` & `/dev/ttyUSB0` | Raspberry Pi Camera Module 3 + Slamtec RPLIDAR A1 |

## Repository Structure
* `CAD/` — Full Onshape `.STEP` assembly (`STERI-MED_Assembly.step`) and `.STL` mesh (`STERI-MED_Body.stl`)
* `PCB/` — KiCad schematic, 2-layer PCB layout, and manufacturing Gerber + drill files
* `Firmware/` — Raspberry Pi 5 Python vision, sorting, UV-C interlock, and RPLIDAR navigation scripts
* `Images/` — Banner, 3D CAD, schematic, and PCB layout screenshots
* `JOURNAL.md` — Synced Hack Club Fabricate engineering log
