from time import sleep
from fusion_hat.pin import Pin, Mode

led = Pin(17, mode=Mode.OUT)  # red LED; change 17 if wired elsewhere
for _ in range(5):
    led.high()
    sleep(0.2)
    led.low()
    sleep(0.2)
