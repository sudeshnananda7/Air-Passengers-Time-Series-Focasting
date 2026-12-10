## \file main.py
## \brief Blink example using MicroPython on a microcontroller board.
##
## This script demonstrates how to control the built-in red, green, and blue LEDs
## on a microcontroller using the `pyb` module. Each LED blinks in sequence.

import pyb

## \brief Initialize the built-in red LED.
redLED = pyb.LED(1)

## \brief Initialize the built-in green LED.
greenLED = pyb.LED(2)

## \brief Initialize the built-in blue LED.
blueLED = pyb.LED(3)

## \brief Infinite loop to blink the red, green, and blue LEDs in sequence.
while True:
    ## Turn on the red LED.
    redLED.on()
    ## Wait for 1 second (1000 milliseconds).
    pyb.delay(1000)
    ## Turn off the red LED.
    redLED.off()
    pyb.delay(1000)

    ## Turn on the green LED.
    greenLED.on()
    pyb.delay(1000)
    ## Turn off the green LED.
    greenLED.off()
    pyb.delay(1000)

    ## Turn on the blue LED.
    blueLED.on()
    pyb.delay(1000)
    ## Turn off the blue LED.
    blueLED.off()
    pyb.delay(1000)
