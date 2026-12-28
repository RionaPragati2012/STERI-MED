# STERI-MED (Sterile Medication & Automated Ward Delivery Rover)

An autonomous hospital pharmacy sorting and UV-C sterilization delivery rover powered by a **Raspberry Pi 5** and computer vision.

## Overview
Manual pill sorting and room-to-room medication delivery take up valuable time for nurses and pharmacists while leaving room for human mix-ups or surface contamination. **STERI-MED** solves this by:
* **Scanning Prescriptions:** Uses a Raspberry Pi Camera and computer vision to verify patient QR/barcodes before dispensing.
* **Automated Sorting:** Routes medication cups into a sealed compartment using a servo-driven sorting chute.
* **UV-C Sterilization:** Runs an interlocked `275 nm` UV-C disinfection cycle inside the enclosed bay during transport.
* **Autonomous Navigation:** Uses 360° LiDAR and a 4WD drivetrain to navigate safely to hospital rooms.

## Planned Tech Stack
* **Compute & Vision:** Raspberry Pi 5, Camera Module 3, Python (`OpenCV` + `ZBar`)
* **Navigation & Actuation:** Slamtec RPLIDAR A1, 4× 12V geared DC motors, MG996R servos
* **Hardware & CAD:** Custom Onshape 3D-printed chassis/chute + custom KiCad power & motor carrier PCB

## Status
Currently in active design and prototyping.
