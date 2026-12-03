#!/usr/bin/env python3
"""Take one photo, look for colour tags, print JSON for Node-RED."""
import base64, io, json, time
import numpy as np
from picamera2 import Picamera2

MIN_SHARE = 0.01  # a tag must fill at least 1% of the picture

def find_tags(img):
    h, s, v = [np.asarray(c) for c in img.convert("HSV").split()]
    strong = (s > 120) & (v > 60)
    masks = {
        "cart": strong & (h > 140) & (h < 180),   # blue tape
        "bike": strong & ((h < 8) | (h > 245)),   # red tape
    }
    return [name for name, m in masks.items() if m.mean() >= MIN_SHARE]

cam = Picamera2()
cam.configure(cam.create_still_configuration(main={"size": (640, 480)}))
cam.start()
time.sleep(1)  # let exposure settle
img = cam.capture_image("main").convert("RGB")
cam.stop()

buf = io.BytesIO()
img.save(buf, format="JPEG", quality=70)
print(json.dumps({"detections": find_tags(img),
                  "image": base64.b64encode(buf.getvalue()).decode()}))
