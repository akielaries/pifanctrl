#!/usr/bin/env python3

import RPi.GPIO as GPIO
import sys
import os

FAN_PIN = 16  # GPIO pin (BCM numbering)
STATE_FILE = "/tmp/fan_state.txt"

def init_gpio():
    """Initialize GPIO without warnings"""
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(FAN_PIN, GPIO.OUT)
    GPIO.setwarnings(False)

def get_current_state():
    """Read the last known fan state from file"""
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r') as f:
            return f.read().strip()
    return "unknown"

def save_state(state):
    """Save the current fan state to file"""
    with open(STATE_FILE, 'w') as f:
        f.write(state)

def fan_on():
    """Turn the fan on"""
    init_gpio()
    GPIO.output(FAN_PIN, GPIO.HIGH)
    save_state("on")
    print("Fan is now ON")

def fan_off():
    """Turn the fan off"""
    init_gpio()
    GPIO.output(FAN_PIN, GPIO.LOW)
    save_state("off")
    print("Fan is now OFF")

def fan_status():
    """Check the current fan state"""
    state = get_current_state()
    if state == "on":
        print("Fan is currently ON")
    elif state == "off":
        print("Fan is currently OFF")
    else:
        print("Fan state is unknown (not yet controlled)")

def print_usage():
    """Print usage information"""
    print("Usage: fan_control.py [on|off|status|toggle]")
    print()
    print("Commands:")
    print("  on      - Turn the fan on")
    print("  off     - Turn the fan off")
    print("  status  - Check current fan state")
    print("  toggle  - Toggle fan state (on->off or off->on)")

def main():
    if len(sys.argv) != 2:
        print_usage()
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "on":
        fan_on()
    elif command == "off":
        fan_off()
    elif command == "status":
        fan_status()
    elif command == "toggle":
        state = get_current_state()
        if state == "on":
            fan_off()
        else:
            fan_on()
    else:
        print(f"Error: Unknown command '{command}'")
        print()
        print_usage()
        sys.exit(1)

if __name__ == "__main__":
    main()
