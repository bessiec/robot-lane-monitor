#!/usr/bin/env python3
"""RGB LED: 'cart' = solid green 3 s, 'clear' = solid blue 2 s."""
import sys
from time import sleep
from fusion_hat.pwm import PWM

RED, GREEN, BLUE = 5, 6, 7   # RGB LED pins; change to match your wiring
COMMON_ANODE = False         # set True if colours come out inverted

COLOURS = {"cart": ((0, 100, 0), 3), "clear": ((0, 0, 100), 2)}

mode = sys.argv[1] if len(sys.argv) > 1 else ""
if mode not in COLOURS:
    sys.exit("usage: light.py cart|clear")

leds = [PWM(p) for p in (RED, GREEN, BLUE)]
for led in leds:
    led.freq(200)

def show(rgb):
    for led, v in zip(leds, rgb):
        led.pulse_width_percent(100 - v if COMMON_ANODE else v)

rgb, seconds = COLOURS[mode]
show(rgb)
sleep(seconds)
show((0, 0, 0))
