import time
import RPi.GPIO as GPIO
GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

import requests

# Create (POST)
create_post = {
    "chat_id": "8911668695",
    "text": "Someone pressed the alert button!"
}

button_pressed = False
while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        print("Someone pressed the alert button!")
        button_pressed = True
        response = requests.post("https://api.telegram.org/bot8989926338:AAFDSQ339webVrr65d54HMwN3dh__v_S6tk/sendMessage", json=create_post)
    elif GPIO.input(7) == GPIO.LOW:
        button_pressed = False
    time.sleep(0.1)

