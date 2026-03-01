# Raspberry Pi Fan Control
A python script to toggle the state of a GPIO that controls whatever fan(s) are wired up.
My circuit specifically uses a 2N2222 transistor to toggle power to 2 5v fans. It's 
incredibly simple and uses a temporary file to store state of the GPIO pin...


```
$ ./pifanctrl.py
Usage: fan_control.py [on|off|status|toggle]

Commands:
  on      - Turn the fan on
  off     - Turn the fan off
  status  - Check current fan state
  toggle  - Toggle fan state (on->off or off->on)


$ ./pifanctrl.py status
Fan is currently ON

$ ./pifanctrl.py off
/home/ubuntu/pifanctrl/./pifanctrl.py:13: RuntimeWarning: This channel is already in use, continuing anyway.  Use GPIO.setwarnings(False) to disable warnings.
  GPIO.setup(FAN_PIN, GPIO.OUT)
Fan is now OFF

$ ./pifanctrl.py on
/home/ubuntu/pifanctrl/./pifanctrl.py:13: RuntimeWarning: This channel is already in use, continuing anyway.  Use GPIO.setwarnings(False) to disable warnings.
  GPIO.setup(FAN_PIN, GPIO.OUT)
Fan is now ON
```

