# This code allows us to control a servo motor connected to an Arduino Nano using Python. 
# It sweeps the servo from 0 to 180 degrees and back continuously until interrupted.

import pyfirmata2
import time

# Connect to Arduino Nano
board = pyfirmata2.Arduino('COM3')

# Configure pin D9 for servo control
servo = board.get_pin('d:9:s')

print("Starting servo sweep...")

try:
    while True:

        # Sweep from 0 to 180 degrees
        for angle in range(0, 181, 5):
            servo.write(angle)
            time.sleep(0.05)

        # Sweep from 180 back to 0 degrees
        for angle in range(180, -1, -5):
            servo.write(angle)
            time.sleep(0.05)

except KeyboardInterrupt:
    print("Stopping servo")

finally:
    board.exit()