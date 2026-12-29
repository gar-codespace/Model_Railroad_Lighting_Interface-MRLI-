'''
Model Railroad Lighting Interface (MRLI)

Hardware library for the Adafruit Audio FX Sound Board.
For this project the RX pin on the Pico is optional.
'''
'''
TODO If the UART pin is connected to ground to set the board to uart mode,
reset does not work. Only power cycling
will reset the board when it is in UART mode.
Look into this some more.
'''
'''
params:
SB_0 = {
       'NAME':'Sound Card',
       'MAKE': 'Adafruit',
       'MODEL': 'Sound FX Board',
       'FORMAT': 'ADAFRUIT',
       'DRIVER': 'hw_adafruit_audio_fx',
       'SIZE':'16mB',
       'BUS':'UART',
       'WAIT':50,
       'DUPLEX':False,
       'RESET':False,
       }}
'''

__fork__ = 'https://github.com/mmabey/Adafruit_Soundboard_uPy/tree/master'
__author__ = 'Greg Ritacco'

import entities


class CMD:

    NUMBER = '#' # Play a file by number
    NAME = 'P' # Play a file by name
    UP = '+' # Volume up
    DOWN = '-' # Volume down
    PAUSE = '='
    UNPAUSE = '>'
    STOP = 'q'
    POSITION = 't' # Give current time of playback and total time of track
    SIZE = 's' # Current track size and total size
    LIST = 'L'


class Driver:

    def __init__(self, params:dict, bus:object, reset:entities.PIN=None):

        self.uart = bus
        self.params = params
        self.duplex = params['DUPLEX']
        self.wait = params['WAIT']
        self.reset = reset
        self.log_message = f'{params['MAKE']} {params['MODEL']} {params['SIZE']}'

    def get_log(self):

        return self.log_message
    
    def clear_log(self):

        self.log_message = None 
   
    def _flush_uart_input(self):
        '''Read any available data from the UART bus until none is left.'''

        if not self.duplex:
            return
        while self.uart.any():
            self.uart.read()

    def _get_reply(self):

        if self.duplex:
            entities.UTIME.sleep_ms(self.wait)
            return self.uart.read()

    def reset_board(self):
        '''TODO Retest this.'''

        if self.reset:
            self.reset.value(0)
            self.reset(entities.PIN.OUT)
            entities.UTIME.sleep_ms(self.wait)
            self.reset(entities.PIN.IN)
            entities.UTIME.sleep_ms(1000)  # Give the board some time to boot

        return self._get_reply()
        
    def _send_simple(self, command):

        self._flush_uart_input()

        self.uart.write(f'{command}\n'.encode('utf-8'))

        return self._get_reply()

    def set_volume(self):

        pass

    def play(self, clip_name:str=None):

        if isinstance(clip_name, int):
            command = CMD.NUMBER

        if isinstance(clip_name, str):
            command = CMD.NAME

        self._send_simple(f'{command}{clip_name}')

        return self._get_reply()
        
    def play_now(self, clip_name):

        self.stop()
        entities.UTIME.sleep_ms(self.wait)
        self.play(clip_name)          

        return self._get_reply()

    def stop(self):

        self._send_simple(CMD.STOP)
        
        return self._get_reply()
        
# These are untested

    def increment_up(self):

        self._send_simple(CMD.UP)

        return self._get_reply()
        
    def increment_down(self):

        self._send_simple(CMD.DOWN)

        return self._get_reply()
        
    def pause(self):

        self._send_simple(CMD.PAUSE)

        return self._get_reply()
        
    def unpause(self):

        self._send_simple(CMD.UNPAUSE)

        return self._get_reply()
