from picamera2 import Picamera2
import cv2
import numpy as np
from gpiozero import Servo
from time import sleep
import time
cam = Picamera2()
cam.start()
pan = Servo(26, initial_value = None)
#pan: 0 to 1
time.sleep(2)
base = Servo(17, initial_value = None)
#base: -1 to 0
tilt = Servo(6, initial_value = None)
#tilt: 0.4 to 1
grab = Servo(5, initial_value = None)
#grab: 0 to 1
color1 = None
color2 = None
def capture():
    frame = cam.capture_array()
    return frame

def red(x):
    lower = np.array([100, 0, 0, 0])
    upper = np.array([255, 80, 80, 255])
    mask = cv2.inRange(x, lower, upper)
    contour, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    high = None
    center = None
    biggest = None
    cx = None
    cy = None
    if len(contour) > 0:
        for a in contour:
            blob = cv2.contourArea(a)
            if high == None or blob > high:
                high = blob
                biggest = a
        center = cv2.moments(biggest)
    if center is not None:
        if center["m00"] > 0:
            cx = center["m10"] / center["m00"]
            cy = center["m01"] / center["m00"]
    print ("red", cx, cy)
    return cx, cy
def green(x):
    lower = np.array([0, 100, 0, 0])
    upper = np.array([80, 255, 80, 255])
    mask = cv2.inRange(x, lower, upper)
    contour, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    high = None
    center = None
    biggest = None
    cx = None
    cy = None
    if len(contour) > 0:
        for a in contour:
            blob = cv2.contourArea(a)
            if high == None or blob > high:
                high = blob
                biggest = a
        center = cv2.moments(biggest)
    if center is not None:
        if center["m00"] > 0:
            cx = center["m10"] / center["m00"]
            cy = center["m01"] / center["m00"]
    print ("green", cx, cy)
    return cx, cy
def blue(x):
    lower = np.array([0, 0, 120, 0])
    upper = np.array([80, 100, 255, 255])
    mask = cv2.inRange(x, lower, upper)
    contour, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    high = None
    center = None
    biggest = None
    cx = None
    cy = None
    if len(contour) > 0:
        for a in contour:
            blob = cv2.contourArea(a)
            if high == None or blob > high:
                high = blob
                biggest = a
        center = cv2.moments(biggest)
    if center is not None:
        if center["m00"] > 0:
            cx = center["m10"] / center["m00"]
            cy = center["m01"] / center["m00"]
    print ("blue", cx, cy)
    return cx, cy
pan.value = 0
time.sleep(5)
pic1 = capture()
red1 = red(pic1)
blue1 = blue(pic1)
green1 = green(pic1)
pan.value = 1
time.sleep(5)
pic2 = capture()
pan.value = None
cam.stop()
cam.close()
red2 = red(pic2)
blue2 = blue(pic2)
green2 = green(pic2)
if red1[0] is not None:
    color1 = red
elif blue1[0] is not None:
    color1 = blue
elif green1[0] is not None:
    color1 = green
if red2[0] is not None:
    color2 = red
elif blue2[0] is not None:
    color2 = blue
elif green2[0] is not None:
    color2 = green
if color1 == color2 and color1 and color2 is not None:
  print("Match")
  base.value = 0 #base is at normal
  sleep(3)
  tilt.value = 1 #tilt is at normal
  sleep(3)
  tilt.value = 0.4 #tilts downward
  sleep(3)
  grab.value = 0 #claw stretches
  sleep(3)
  grab.value = 1 #claw grabs the item
  sleep(3)
  tilt.value = 1 #tilt comes back to normal
  sleep(3)
  base.value = -1 #base swings to the dropoff location
  sleep(3)
  tilt.value = 0.4  #tilts downward with the object
  sleep(3)
  grab.value = 0 #claw stretches/releases the object
  sleep(3)
  tilt.value = 1 #tilt is back to its normal
  sleep(3)
  base.value = 0 #base swings bac to normal
  sleep(3)
  grab.value = 1 #claw closes
  sleep(3)
else:
    print("Nah")
