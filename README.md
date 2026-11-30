# Raspberry Pi Traffic Light Controller

A hardware-based automated traffic light control system built using a **Raspberry Pi Pico 2 W** (RP2350 microcontroller) on an Edge-AI-Pi-DevKit, programmed in **MicroPython**, and deployed from a **Linux (Ubuntu)** terminal environment.

---

## Core Concepts Demonstrated
* **GPIO (General Purpose Input/Output):** Configures digital output pins (`GP16`, `GP20`, `GP21`) at 3.3V logic levels to drive individual LEDs cleanly without signal overlap.
* **Deterministic Timing:** Implements fixed state durations (`5s` Green $\rightarrow$ `2s` Yellow $\rightarrow$ `5s` Red) inside a continuous control loop.
* **Linux Host Workflow:** Uses an Ubuntu Linux terminal and `mpremote` over the USB CDC serial device interface (`/dev/ttyACM0`) to deploy code to flash memory (`:main.py`) and monitor real-time execution logs.

---

## Hardware & Software Requirements

### Hardware
* Raspberry Pi Pico 2 W (mounted on Edge-AI-Pi-DevKit)
* Onboard Traffic Light LED Module (`LEDS1`: Red, Amber/Yellow, Green)
* Female-to-Female Jumper Wires
* Micro-USB / USB-C Data Cable

### Software
* **Firmware:** MicroPython (for Raspberry Pi Pico 2 W)
* **Host OS:** Ubuntu Linux (Native or WSL2 with `usbipd-win`)
* **CLI Deployment Tool:** `mpremote` (`pip install mpremote`)

---

## Circuit Connections

| LED Color | Dev Kit Label | Raspberry Pi Pico GPIO | Logic State (`1` = ON) | Duration |
| :--- | :--- | :--- | :--- | :--- |
| **Green** | `GRN` (`D3`) | `GP16` | Active-High | 5 seconds |
| **Yellow (Amber)** | `AMB` (`D2`) | `GP20` | Active-High | 2 seconds |
| **Red** | `RED` (`D1`) | `GP21` | Active-High | 5 seconds |

---

## State Machine & Timing Logic

```text
+-------------------+      5 sec      +----------------------+      2 sec      +------------------+
|    GREEN - GO     | --------------> |  YELLOW - SLOW DOWN  | --------------> |    RED - STOP    |
| (GP16=1, 20=0, 21=0)|               | (GP16=0, 20=1, 21=0) |               | (GP16=0, 20=0, 21=1)|
+-------------------+                 +----------------------+                 +------------------+
          ^                                                                             |
          |                                   5 sec                                     |
          +-----------------------------------------------------------------------------+
```

---

## Setup & Deployment (Linux Terminal)

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/raspberry-pi-traffic-light-controller.git
   cd raspberry-pi-traffic-light-controller
   ```

2. **Connect the Raspberry Pi Pico 2 W and verify the serial port:**
   ```bash
   ls /dev/ttyACM*
   sudo chmod 666 /dev/ttyACM0
   ```

3. **Install `mpremote` (if not already installed):**
   ```bash
   pip install mpremote
   ```

4. **Upload as `main.py` for standalone execution and run:**
   ```bash
   python3 -m mpremote connect /dev/ttyACM0 fs cp traffic_light.py :main.py
   python3 -m mpremote connect /dev/ttyACM0 run traffic_light.py
   ```

---

## Sample Serial Output

```text
Traffic Light Controller Started. Press Ctrl+C to stop.
GREEN - GO
YELLOW - SLOW DOWN
RED - STOP
GREEN - GO
YELLOW - SLOW DOWN
RED - STOP
```
