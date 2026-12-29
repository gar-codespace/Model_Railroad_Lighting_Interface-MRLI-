'''
Model Railroad Lighting Interface (MRLI)

The display driver library is specified its parameters dictionary.
The sound driver library is specified its parameters dictionary.
'''

import entities
import model

'''
display specs:
DISPLAY_0 = {
            'NAME':'1.3" OLED Display',
            'COM':'I2C_0',
            'PARAMS':'OLED_0',
            }
I2C_0 = {
          'TYPE':'i2c',
          'ID':0,
          'SDA':'COM0',
          'SCL':'COM1',
          'FREQ':400000
        }
OLED_0 = {
        'NAME':'Main Display',
        'MAKE':'Godiymodules',
        'MODEL':'White OLED Display Screen',
        'DRIVER': 'hw_sh1106',
        'SIZE':'1.3 inch',
        'BUS':'i2c',
        'ADDRESS': CONST(0x3C),
        'WIDTH': 128,
        'HEIGHT': 64,
        'ROTATE': False,
        'EXTERNAL_VCC':False,
        }
'''

class Display:

    def __init__(self, specs:dict):
    # Get the hardware parameters
        com = getattr(entities, specs['COM'])
        params = getattr(entities, specs['PARAMS'])
    # Import the driver library specified in params[DRIVER]
        driver = __import__(params['DRIVER']).Driver
    # Make the bus type specified in params[BUS]
        attrib = f'get_{com['TYPE']}'
        bus = globals().get(attrib)(com)
    # Put it all together.
        self.display = driver(params=params, bus=bus)
        model.log_item(f'{params['NAME']}({self.display.get_log()}, {specs['COM']}={bus})')
        self.display.clear_log()
        
    def update_display(self, content:list = None):

        self.display.fill(0)
        self.display.contrast(entities.MAIN_DISPLAY_BRIGHT)

        line_y = entities.MAIN_FORMAT['Y_OFFSET'] # vertically center the text in the display
        for i in range(entities.MAIN_FORMAT['ROWS']):
            self.display.text(content[i], entities.MAIN_FORMAT['X_OFFSET'], line_y)
            line_y += entities.MAIN_FORMAT['LINE_HEIGHT']

        try: # add the hilight rectangle
            attrib = f'{entities.MACHINE_STATE}_get_hilight'
            rect = getattr(model, attrib)()
            self.display.rect(rect[0], rect[1], rect[2], rect[3], rect[4])
        except:
            pass

        try: # Underscore the waypoint name
            attrib = f'{entities.MACHINE_STATE}_get_underscore'
            getattr(model, attrib)
            self.display.line(0, 10, 128, 10, 1)
        except:
            pass

        self.display.show()

'''
sound specs:
SOUND_CARD_0 = {
            'COM':'UART_0',
            'PARAMS':'SB_0',
            }
UART_0 = {
          'TYPE':'uart',
          'ID':0,
          'TX':'COM2',
          'RX':COM3,
          'FREQ':9600
        }
SB_0 = {
       'NAME':'Sound Card',
       'MAKE': 'Adafruit',
       'MODEL': 'Sound FX Board',
       'DRIVER': 'hw_adafruit_audio_fx',
       'FORMAT': 'ADAFRUIT',
       'SIZE':'16mB',
       'BUS':'UART',
       'WAIT':50,
       'DUPLEX':False,
       'RESET':False,
       }
'''

class Sound:

    def __init__(self, specs:dict):
    # Get the hardware parameters
        com = getattr(entities, specs['COM'])
        params = getattr(entities, specs['PARAMS'])
    # Import the driver library specified in params[DRIVER]
        driver = __import__(params['DRIVER']).Driver
    # Make the bus type specified in params[BUS]
        attrib = f'get_{com['TYPE']}'
        bus = globals().get(attrib)(com)
    # For the Adafruit SFX board there is a reset pin, maybe not for other boards
        reset = None
        if params['RESET']:
            reset = entities.PIN(entities.PICO_PIN['RESET'], entities.PIN.IN)
        self.file_format = params['FORMAT']
    # Put it all together.
        self.sound_board = driver(params=params, bus=bus, reset=reset)
        model.log_item(f'{params['NAME']}({self.sound_board.get_log()}, {specs['COM']}={bus})')
        self.sound_board.clear_log()

    def reset_sound_board(self):
        ...

    def play_track(self, track_name:str=None):

        clip_name = model.get_audio_track(track_name, format=self.file_format)

        self.sound_board.play(clip_name)

    def play_track_now(self, track_name:str=None):

        clip_name = model.get_audio_track(track_name, format=self.file_format)

        self.sound_board.play_now(clip_name)

    def stop_track(self):

        self.sound_board.stop()

        return

################## SERIAL PROTOCOLS ######################

def get_i2c(params):

    sda = entities.PIN(entities.PICO_PIN[params['SDA']])
    scl = entities.PIN(entities.PICO_PIN[params['SCL']])
    id = params['ID']
    freq = params['FREQ']

    i2c = entities.I2C(id=id, sda=sda, scl=scl, freq=freq)

    return i2c

def get_spi(params):
    ...

def get_uart(params):

    try:
        tx = entities.PIN(entities.PICO_PIN[params['TX']])
    except:
        tx = None
    try:
        rx = entities.PIN(entities.PICO_PIN[params['RX']])
    except:
        rx = None

    id = params['ID']
    baud = params['FREQ']

    uart = entities.UART(id, baudrate=baud, tx=tx, rx=rx)

    return uart