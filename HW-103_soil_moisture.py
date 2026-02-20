from gpiozero import DigitalInputDevice
from time import sleep

# הגדרת החיישן על GPIO 17
sensor = DigitalInputDevice(26)

try:
    while True:
        if sensor.value == 0:
            print("האדמה רטובה!")
        else:
            print("האדמה יבשה - צריך להשקות")
        sleep(1)
except KeyboardInterrupt:
    pass
