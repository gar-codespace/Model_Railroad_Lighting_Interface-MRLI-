'''
Model Railroad Lighting Interface (MRLI)

Code to control of 5 banks of RGBWC strip lights & toggle a scenic lighting bus.
Includes ambient sound effects and visual effects.
Written to run on a Raspi Pico 2. WiFi not utilized.
Copyright 2026 Greg Ritacco
'''

__author__ = 'Greg Ritacco'

import entities
import controller


async def interface():

    mrli = controller.MRLI()
    mrli.boot()

    while True:
        
        await entities.UASYNCIO.gather(
                                      mrli.run_lighting_effect(),
                                      mrli.run_ambient_effect(),
                                      mrli.poll_the_controls(),
                                      )

entities.UASYNCIO.run(interface())
