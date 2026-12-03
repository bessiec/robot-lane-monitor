# Robot Lane Monitor

A small Node-RED demo on a Raspberry Pi that watches delivery lanes. I once visited a huge factor that had two lanes, one for humans on bikes getting around, and a robot-only delivery lane with self-driving carts ferrying deliveries around the warehouse, so I made a use case scenario to experiment with this dev platform.

A delivery cart is counted, a status for lane clear gets shown, and an errant bike in the robot lane raises an alert. Results show on a FlowFuse Dashboard and LEDs light up on a breadboard attached to a Raspberry Pi with a Fusion Hat +.

![Editor and dashboard during a bike alert](screenshots/bike-alert.png)

## Demo

A 30-second run on the Pi: clicking the Simulate buttons updates the dashboard and the LEDs.

<!-- Replace this line: drag media/demo.mp4 into this spot in GitHub's README editor -->

<p>
  <img src="screenshots/pi-green.jpg" width="320" alt="Delivery: RGB LED solid green">
  <img src="screenshots/pi-blue.jpg" width="320" alt="Lane clear: RGB LED solid blue">
</p>

*Left: a delivery turns the RGB LED green. Right: lane clear turns it blue.*

## Why I built it

I visited a factory with two lanes: one for people on bikes, one for robot carts making deliveries. I wondered how you would know when that separation breaks down. This is a concept demo of that idea, not a safety system.

## How it works

```
Simulate buttons (or camera) -> Lane rules -> Dashboard
                                           -> Event record
                                           -> LEDs
```

- **Inject nodes** (the Simulate buttons) send a message whose `msg.payload` says what was seen.
- **Lane rules** (a function node) decides clear, delivery or intrusion, keeps counts in context, and builds a standard event record: site, area, lane, asset, event, time and source.
- **Dashboard nodes** show the status, counts and last event record.
- **Exec nodes** run Python scripts for the LEDs:
  - Delivery: solid green for 3 seconds
  - Lane clear: solid blue for 2 seconds
  - Bike in the robot lane: red LED blinks

### The three lane states

**Delivery:** status shows "Delivery passing", the delivery count goes up, and *Green or blue light* runs (the process number under it).

![A delivery cart passing](screenshots/delivery.png)

**Bike in the robot lane:** status shows the alert, the alert count goes up, and *Blink red LED* runs. This is the screenshot at the top.

**Lane clear:** status returns to "Lane clear" and the blue light runs. The last event record stays on screen until the next event.

![The lane back to clear](screenshots/lane-clear.png)

The site, area and lane names are set at the top of *Lane rules*, so the same flow could be reused for another lane.

![The Lane rules function node: lane settings at the top, msg.payload read on line 5, counts kept in context](screenshots/lane-rules.png)

## Hardware

- Raspberry Pi 4 with a SunFounder Fusion HAT+
- Red LED on GPIO 17, RGB LED on PWM pins 5, 6 and 7
- Optional: Raspberry Pi camera (see Status)

## Setup

1. Install Node-RED:
   ```
   bash <(curl -sL https://github.com/node-red/linux-installers/releases/latest/download/install-update-nodered-deb)
   ```
2. Install the dashboard add-on:
   ```
   cd ~/.node-red
   npm install @flowfuse/node-red-dashboard
   node-red-restart
   ```
3. Copy `led.py`, `light.py` and `detect.py` to `/home/pi/flowlane/`.
4. Import `robot-lane-flow.json` in the Node-RED editor and click **Deploy**.
5. Open the dashboard at `http://<pi-address>:1880/dashboard/lane` and click the Simulate buttons in the editor.

## Files

| File | Purpose |
| --- | --- |
| `robot-lane-flow.json` | The Node-RED flow |
| `led.py` | Blinks the red LED |
| `light.py` | Shows green or blue on the RGB LED |
| `detect.py` | Takes a photo and looks for blue or red colour tags (needs a working camera) |

## Status

- The flow, dashboard and LEDs work on my Pi.
- The camera is not detected yet, so the demo runs on simulated events. The camera path is built but untested on hardware.

## What I observed about Node-RED

- **Fast to start:** one command to install, one to add the dashboard.
- **Easy reuse:** my Python scripts plugged in through exec nodes without changes.
- **Security is opt-in:** the installer warns that it is off by default. The editor and dashboard use plain http with no login.
- **Failures are quiet:** with no camera, the error shows only as a small label in the editor and a debug message. The dashboard looks normal.

![A camera error visible only in the editor](screenshots/quiet-failure.png)

Still to test: whether counts survive a restart, and how this would scale to many devices.

## Next steps

- Get the camera working, then try real object detection
- Alert acknowledgement and a recent-events list
- Managing several lanes and devices from one place

## Notes

Built with AI assistance for the flow and scripts. Tested on my own Raspberry Pi.
