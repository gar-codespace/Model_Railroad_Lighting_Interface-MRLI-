'''
Model Railroad Lighting Interface (MRLI)

All the settings for the program are here.
All the packaged libraries are in one place.
'''

__project__ = 'Model Railroad Lighting Automation'
__version__ = '20261201.2.1'
__repo__ = 'https://github.com/gar-codespace/Diorama_Lighting_Automation'

# packaged libraries are kept to a minimum
from machine import Pin as PIN, I2C, PWM, UART
# from machine import Timer as TIMER # Used with hw_rotary_encoder
from micropython import const as CONST
from random import randint as RANDINT
import utime as UTIME
import framebuf as FRAMEBUF
import uasyncio as UASYNCIO


################## HARDWARE ######################

################## RASPI PICO PARAMETERS ######################

LED = PIN('LED', PIN.OUT)
PWM_FREQ = 480
PWM_STEPS = 65535 # 2**16 - 1

################## RASPI PICO PIN ASSIGNMENTS ######################

PICO_PIN = {
        'RED':26, # pwm colors
        'GREEN':27,
        'BLUE':28,
        'WARM':3,
        'COOL':4,

        'SCENIC_R':5, # relays
        'BANK_4_R':6,
        'BANK_3_R':7,
        'BANK_2_R':8,
        'BANK_1_R':9,
        'BANK_0_R':10,

        'SCENIC_B':11, # buttons
        'BANK_4_B':12,
        'BANK_3_B':13,
        'BANK_2_B':14,
        'BANK_1_B':15,
        'BANK_0_B':16,
        'CONF_0_B':22, # encoder button
        
        'PSH':17, # encoder
        'TRA':18, # encoder
        'TRB':19, # encoder

        'COM0':20, # I2C SDA
        'COM1':21, # I2C SCL
        'COM2':0, # UART TX
      #   'COM3':1,
      #   'RESET':2,

        'AVAILABLE':1,
        'AVAILABLE':2,
        'RESERVED':23, # WiFi
        'RESERVED':24, # WiFi
        'LED':'LED',
        }

################## SERIAL COMMUNICATION PROTOCOLS ######################

I2C_0 = {
          'TYPE':'i2c',
          'ID':0,
          'SDA':'COM0',
          'SCL':'COM1',
          'FREQ':400000
        }

UART_0 = {
          'TYPE':'uart',
          'ID':0,
          'TX':'COM2',
          'RX':None,
          'FREQ':9600
        }

################## DISPLAY PARAMETERS ######################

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

OLED_1 = { 
        'NAME':'Main Display',
        'MAKE':'Godiymodules',
        'MODEL':'White OLED Display Screen',
        'DRIVER': 'hw_ssd1306',
        'SIZE':'0.9',
        'BUS':'i2c',
        'ADDRESS': CONST(0x3C),
        'WIDTH': 128,
        'HEIGHT': 64,
        'ROTATE': False,
        'EXTERNAL_VCC':False,
        }

################## DISPLAY DEFINITIONS ######################

DISPLAY_0 = {
            'NAME':'1.3" OLED Display',
            'COM':'I2C_0',
            'PARAMS':'OLED_0',
            }

DISPLAY_1 = {
            'NAME':'0.9" OLED Display',
            'COM':'I2C_0',
            'PARAMS':'OLED_1',
            }

################## SOUND PARAMETERS ######################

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

################## SOUND DEFINITIONS ######################

SOUND_CARD_0 = {
            'NAME': 'Adafruit Sound Effects Card',
            'COM':'UART_0',
            'PARAMS':'SB_0',
            }

################## ENCODER PARAMETERS ######################

ENCODER_0 = {
            'DRIVER': 'hw_rotary_encoder',
            'MODE': 'IN',
            'PULL': 'PULL_UP',
            'DEBOUNCE_MS':50, # filter out pin jitter
            'ENCODER_STEP':1, # filter out pin jitter
            'HALF_STEP':False,# support increment every click for KY040 encoder
            'ONE_STEP_MS':15, # It is a crunch, but it works for now
            'CLICK_MS':400, # detect a single click
            'STEP_MS':200, # detect a multiple press
            'LONG_MS':1000, # detect a long press
            'FAST_MS':50, # detect a fast encoder turn
            }

################## PUSH BUTTON PARAMETERS ######################

BUTTON_0 = {
            'DRIVER': 'hw_push_button',
            'MODE': 'IN',
            'PULL': 'PULL_UP',
            'IRQ_TRIGGER':True, # False for asyncio trigger
            'DEBOUNCE_TIME':40,
            'MULTI_TIME':350,
            'LONG_TIME':800,
            'RELEASED_MSG':'button released',
            'MULTI_MSG':'multiple presses',
            'LONG_MSG':'long press'
            }


################## SOFTWARE CONSTANTS ######################

################## DISPLAY SETTINGS ######################

DISPLAY_BRIGHT = 70
DISPLAY_DIM = 1
MAIN_DISPLAY_BRIGHT = DISPLAY_BRIGHT

MAIN_FORMAT =  {
                'LINE_HEIGHT': 10, # Pixels
                'ROWS': 6,
                'CHAR_PER_ROW':15,
                'X_OFFSET': 2, # Pixels
                'Y_OFFSET': 2, # Pixels
                }

################## TIME BASE ######################

FAST_TIME_CLOCK = 8 # used in model railroading to compress time.
DEFAULT_CYCLE = 20 # milliseconds used for awaits ETC

# ################## NAVIGATION ######################

########### MACHINE_STATE: WELCOME
WELCOME_SCREEN = ['M.U.T.T.', 'Metropolitan', 'Union ', 'Transfer', 'Terminal'] # 6 lines maximum, 15 char per line

########### MACHINE_STATE: EFFECTS
# EFFECTS_MENU = {# Name            Definition   Index
#              0: ('Maintenance',   'MAINT',0),
#              1: ('Daytime',       'DAY',        0),
#              2: ('Overcast',      'OVERCAST',   0),
#              3: ('Twilight',      'TWILIGHT',    0),
#              4: ('Nightime',      'NIGHT',      0),
#              5: ('11PM',          'ALL_DAY',    0),
#              6: ('3AM',           'ALL_DAY',    2),
#              7: ('7AM',           'ALL_DAY',    4),
#              8: ('11AM',          'ALL_DAY',    6),
#              9: ('3PM',           'ALL_DAY',    8),
#             10: ('7PM',           'ALL_DAY',   10),
#             11: ('A Cloudy Day',  'CLOUDY',     0),
#             12: ('A Stormy Night','STORMY',     0),
#             }

EFFECTS_MENU:dict = {}
MENU_ITEMS = (('MAINT',0), ('DAY',0), ('OVERCAST',0), ('TWILIGHT',0), ('NIGHT',0), ('ALL_DAY',0), ('ALL_DAY',2), ('ALL_DAY',4), ('ALL_DAY',6), ('ALL_DAY',8), ('ALL_DAY',10), ('CLOUDY',2), ('STORMY',0))

EFFECTS_HIGHLIGHT_ROW = 2 # which row is hilighted
EFFECTS_MENU_STATIC_SYMBOL = '|'
EFFECTS_MENU_ANIMATED_SYMBOL = '>'
EFFECTS_RECT = [0, 'y', 128, 12, 1]

########### MACHINE_STATE: STATIC
STATIC_SELECT_ROW = 3 # In STATIC state, the encoder moves the rectangle up and down
STATIC_RECT = [0, 'y', 128, 12, 1]

########### MACHINE_STATE: EDIT
EDIT_ROUNDING_VALUE = 4
EDIT_SCREEN_ITEMS = [
                 'first line',
                 'RED',
                 'GREEN',
                 'BLUE',
                 'WARM',
                 'COOL'
                ]
EDIT_RECT = [54, 'y', 74, 12, 1]
EDIT_PWM_TICKS = 20 # How many ticks per indent of the rotary encoder when changing color values.
                    # Smaller is finer control.

################## AUDIO SETTINGS ######################

PAD_MIN = 2000 # Pad is the time between ambient sound (ms)
PAD_MAX = 15000 # maximum time between ambient sounds (ms)
WELCOME_CLIP = 'TRACK10'
STANDBY_IN_CLIP = 'TRACK23'
STANDBY_OUT_CLIP = 'TRACK09'
PAUSE_CLIP = 'TRACK23'
UNPAUSE_CLIP = 'TRACK09'


################## PROGRAM VARIABLES ######################
'''These values are changed by the program as it runs.'''

MACHINE_STATE:str  = None
STANDBY_TOGGLE:str = None

LOGGING_MESSAGE:list = []
LOGGING_MESSAGE.append(f'Project: {__project__}')
LOGGING_MESSAGE.append(f'Version: {__version__}')

EFFECTS_HILIGHTED_EFFECT = 1 # EFFECTS_MENU key and default effect.
EFFECTS_MENU_FIRST_ITEM:int # calculated on startup by model.get_menu_first_item().
# CURRENT_EFFECT = EFFECTS_MENU[EFFECTS_HILIGHTED_EFFECT] # Also used as the default effect.

WAYPOINT_START = 0 # Used for the waypoint duration measurement.
WAYPOINT_END   = 0 # Used for the waypoint duration measurement.
WAYPOINT_TIME  = 0 # Time the waypoint actually ran (seconds).

EFFECT  :dict = None # The current effect definition dictionary.
WAYPOINT:dict = None # The current waypoint dictionary.

CLOCK_CYCLE   = 250 # Milliseconds. WP_DUR * CLOCK_CYCLE = waypoint time.
CUR_WP  :int  = None # Current waypoint (index).
NEXT_WP :int  = 0 # Index of the next waypoint.
HOUR  :float  = 0.0 # Fast time clock display.
SCENIC  :int  = 1 # The scenic lights are on or off.
WP_DUR  :int  = 1 # Waypoint duration (number of cycles).
 
RED     :int  = 32500 # PWM value
GREEN   :int  = 32500
BLUE    :int  = 32500
WARM    :int  = 32500
COOL    :int  = 32500
STEP_R  :int  = 0 # How much in pwm steps does each color change per CLOCK_CYCLE.
STEP_G  :int  = 0 # Can be positive, negative or zero.
STEP_B  :int  = 0
STEP_W  :int  = 0
STEP_C  :int  = 0
STEP_H:float  = 0.0 # Increment the hour.

TRACK    :dict = None # current sound clip dictionary.
EVENT_TRACK:str = WELCOME_CLIP # Track played one time on event.
