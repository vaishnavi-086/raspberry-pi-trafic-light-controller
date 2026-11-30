"""
Raspberry Pi Pico 2 W - Traffic Light Controller
Controls Red, Yellow, and Green LEDs using GPIO digital outputs and timed state transitions.
"""

from machine import Pin
import time

# GPIO Pin Assignments (BCM numbering)
RED_PIN = 21
YELLOW_PIN = 20
GREEN_PIN = 16

# State Durations (in seconds)
GREEN_DURATION = 5
YELLOW_DURATION = 2
RED_DURATION = 5

# Initialize GPIO pins as digital outputs
red_led = Pin(RED_PIN, Pin.OUT)
yellow_led = Pin(YELLOW_PIN, Pin.OUT)
green_led = Pin(GREEN_PIN, Pin.OUT)


def set_lights(red_state: int, yellow_state: int, green_state: int) -> None:
    """Set digital output states (1 = ON, 0 = OFF) for the three traffic LEDs."""
    red_led.value(red_state)
    yellow_led.value(yellow_state)
    green_led.value(green_state)


def run_traffic_cycle() -> None:
    """Run the continuous traffic light control loop."""
    set_lights(0, 0, 0)
    print("Traffic Light Controller Started. Press Ctrl+C to stop.")

    try:
        while True:
            # Green Phase
            print("GREEN - GO")
            set_lights(0, 0, 1)
            time.sleep(GREEN_DURATION)

            # Yellow Phase
            print("YELLOW - SLOW DOWN")
            set_lights(0, 1, 0)
            time.sleep(YELLOW_DURATION)

            # Red Phase
            print("RED - STOP")
            set_lights(1, 0, 0)
            time.sleep(RED_DURATION)

    except KeyboardInterrupt:
        set_lights(0, 0, 0)
        print("\nTraffic Light Controller Stopped.")


if __name__ == "__main__":
    run_traffic_cycle()
