'''
Model Railroad Lighting Interface (MRLI)

The push button driver library is specified in the parameters dictionary.
The rotary encoder driver library is specified in the parameters dictionary.
'''

import entities
import elements

################## LOGGING ######################

def logger():
      '''Write machine progress somewhere, screen, log, Etc.'''

      if not entities.LOGGING_MESSAGE:
            return

      for message in entities.LOGGING_MESSAGE:
            print(message)

      entities.LOGGING_MESSAGE = []

def log_item(item:str=''):

    entities.LOGGING_MESSAGE.append(item)

def log_waypoint():

    entities.WAYPOINT_END = entities.UTIME.time()
    entities.WAYPOINT_TIME = entities.WAYPOINT_END - entities.WAYPOINT_START
    entities.LOGGING_MESSAGE.append(f'Waypoint Run Time: {entities.WAYPOINT_TIME} seconds')
    entities.LOGGING_MESSAGE.append(f'New Waypoint: {entities.WAYPOINT['DESC']}')
    entities.LOGGING_MESSAGE.append(f'Sound Group: {entities.EFFECT['GROUPS'][entities.CUR_WP]}')
    entities.WAYPOINT_START = entities.UTIME.time()

################## MACHINE ######################

def assign_relay_pins():
    '''The STEMMA relay from Adafruit.'''

    entities.PIN(entities.PICO_PIN['BANK_0_R'], entities.PIN.OUT)
    entities.PIN(entities.PICO_PIN['BANK_1_R'], entities.PIN.OUT)
    entities.PIN(entities.PICO_PIN['BANK_2_R'], entities.PIN.OUT)
    entities.PIN(entities.PICO_PIN['BANK_3_R'], entities.PIN.OUT)
    entities.PIN(entities.PICO_PIN['BANK_4_R'], entities.PIN.OUT)
    entities.PIN(entities.PICO_PIN['SCENIC_R'], entities.PIN.OUT)

def assign_pwm_pins():

    entities.PWM(entities.PIN(entities.PICO_PIN['RED']), freq=entities.PWM_FREQ)
    entities.PWM(entities.PIN(entities.PICO_PIN['GREEN']), freq=entities.PWM_FREQ)
    entities.PWM(entities.PIN(entities.PICO_PIN['BLUE']), freq=entities.PWM_FREQ)
    entities.PWM(entities.PIN(entities.PICO_PIN['WARM']), freq=entities.PWM_FREQ)
    entities.PWM(entities.PIN(entities.PICO_PIN['COOL']), freq=entities.PWM_FREQ)

def set_bank_values(banks:tuple):

    entities.PIN(entities.PICO_PIN['BANK_0_R']).value(banks[0])
    entities.PIN(entities.PICO_PIN['BANK_1_R']).value(banks[1])
    entities.PIN(entities.PICO_PIN['BANK_2_R']).value(banks[2])
    entities.PIN(entities.PICO_PIN['BANK_3_R']).value(banks[3])
    entities.PIN(entities.PICO_PIN['BANK_4_R']).value(banks[4])

def set_scenic_value(value:int=0):

    entities.PIN(entities.PICO_PIN['SCENIC_R']).value(value)

def set_pwm_values():

    pin = entities.PICO_PIN['RED']
    entities.PWM(pin).duty_u16(int(entities.RED))
    pin = entities.PICO_PIN['GREEN']
    entities.PWM(pin).duty_u16(int(entities.GREEN))
    pin = entities.PICO_PIN['BLUE']
    entities.PWM(pin).duty_u16(int(entities.BLUE))
    pin = entities.PICO_PIN['WARM']
    entities.PWM(pin).duty_u16(int(entities.WARM))
    pin = entities.PICO_PIN['COOL']
    entities.PWM(pin).duty_u16(int(entities.COOL))

def get_button(pico_pin:int, params:dict, name:str) ->object:

    mode = getattr(entities.PIN, params['MODE'])
    pull = getattr(entities.PIN, params['PULL'])
    pin = entities.PIN(pico_pin, mode=mode, pull=pull)

    driver = __import__(params['DRIVER']).Button
    button = driver(params=params, pin=pin, name=name)
    log_item(button.get_log())
    button.clear_log()

    return button

def get_encoder(pico_tra:int, pico_trb:int, pico_psh:int=None, params:dict={}) ->object:

    mode = getattr(entities.PIN, params['MODE'])
    pull = getattr(entities.PIN, params['PULL'])
    tra = entities.PIN(pico_tra, mode=mode, pull=pull)
    trb = entities.PIN(pico_trb, mode=mode, pull=pull)
    psh = entities.PIN(pico_psh, mode=mode, pull=pull)

    driver = __import__(params['DRIVER']).Encoder
    encoder = driver(params=params, pin_clk=trb, pin_dt=tra, pin_sw=psh)
    log_item(encoder.get_log())
    encoder.clear_log()

    return encoder

################## DISPLAY LISTS ######################

def make_effects_menu():
    '''Make the effects menu from entities.EFFECTS_MENU_ITEMS.'''

    effects_menu:dict = {}

    menu_items = entities.EFFECTS_MENU_ITEMS

    for index, item in enumerate(menu_items):
        effect = getattr(elements, item[0])
    # use either the EFFECT_NAME or an indexed entry from NAMES
        name = effect['EFFECT_NAME']
        if not effect['USE_NAME']:
            name = effect['NAMES'][item[1]]
        type = 'S'
        if len(effect['WAYPOINTS']) > 1:
            type = 'A'

        effects_menu[index] = (name, item[0], item[1], type)

    entities.EFFECTS_MENU = effects_menu

def get_menu_first_item():
    '''Abstracted to adjust for effects menu layout changes.'''

    index_double = _get_index_double()

    position = len(entities.EFFECTS_MENU) + entities.EFFECTS_HILIGHTED_EFFECT
    entities.EFFECTS_MENU_FIRST_ITEM = index_double[position - entities.EFFECTS_HIGHLIGHT_ROW]

def get_welcome_list() -> list:

    welcome_list: list = []
    char_per_row = entities.MAIN_FORMAT['CHAR_PER_ROW']
    line_format = f'^{char_per_row}s'

    for i in range(entities.MAIN_FORMAT['ROWS']):
        try:
            welcome_list.append(f'{entities.WELCOME_SCREEN[i]:{line_format}}')
        except:
            welcome_list.append('')

    return welcome_list

def get_effects_list() -> list:
    '''Returns a list of effects menu items.'''

    index_double = _get_index_double()
    index_subset = index_double[entities.EFFECTS_MENU_FIRST_ITEM:] # it's only important to chop the beginning
    entities.EFFECTS_HILIGHTED_EFFECT = index_subset[entities.EFFECTS_HIGHLIGHT_ROW]

    menu_list: list = []
    for i in range(entities.MAIN_FORMAT['ROWS']):
        line_prefix = entities.EFFECTS_MENU_ANIMATED_SYMBOL

        x = entities.EFFECTS_MENU.get(index_subset[i])[1]
        y = getattr(elements, x)['WAYPOINTS']
        if len(y) == 1:
            line_prefix = entities.EFFECTS_MENU_STATIC_SYMBOL
        line = f'{line_prefix} {entities.EFFECTS_MENU.get(index_subset[i])[0]}'
        menu_list.append(line)

    return menu_list

def get_status_list() -> list:
    '''The status screen is displayed when the machine state is ANIMATED, STATIC, or EDIT.'''

    status_screen: list = []

    attrib = f'_first_line_{entities.MACHINE_STATE}'
    status_screen.append(globals().get(attrib)())
    
    value = _pwm_percent(entities.RED)
    status_screen.append(f'  Red: {value:.4%}')

    value = _pwm_percent(entities.GREEN)
    status_screen.append(f'Green: {value:.4%}')

    value = _pwm_percent(entities.BLUE)
    status_screen.append(f' Blue: {value:.4%}')

    value = _pwm_percent(entities.WARM)
    status_screen.append(f' Warm: {value:.4%}')

    value = _pwm_percent(entities.COOL)
    status_screen.append(f' Cool: {value:.4%}')

    return status_screen

def get_empty_list() -> list:

    return ['' for _ in range(entities.MAIN_FORMAT['ROWS'])]

def _first_line_animated():
    '''The first line of the status screen is the time or effect or waypoint name.'''
    '''Can't import datetime for some reason.'''

    char_per_row = entities.MAIN_FORMAT['CHAR_PER_ROW']
    line_format = f'^{char_per_row}s' # Center on screen

    if entities.EFFECT['USE_NAME']:
        name = entities.EFFECT['NAMES'][entities.CUR_WP]
        return f'{name:{line_format}}'
    else:
        if int(entities.HOUR) >= 24:
            entities.HOUR = 0

        hour = f'0{int(entities.HOUR)}'[-2:]
        minute = f'0{int((entities.HOUR - int(entities.HOUR))*60.0)}'[-2:]

        return f' Hour: {hour}:{minute}'

def _first_line_static():
    '''The first line of the status screen is the effect name.'''

    name = entities.CURRENT_EFFECT[0]
    char_per_row = entities.MAIN_FORMAT['CHAR_PER_ROW']
    line_format = f'^{char_per_row}s' # Center on screen

    return f'{name:{line_format}}'

def _first_line_edit():
    '''The first line of the status screen is the effect name.'''

    name = entities.CURRENT_EFFECT[0]
    char_per_row = entities.MAIN_FORMAT['CHAR_PER_ROW']
    line_format = f'^{char_per_row}s' # Center on screen

    return f'{name:{line_format}}'

def _pwm_percent(pwm) ->float:
    '''Convert a pwm value to decimal percentage.'''

    return pwm / entities.PWM_STEPS

def _get_index_double() ->tuple:
    '''IE (0, 1, 2, 3, 4, 0, 1, 2, 3 , 4)'''
    
    index_double = tuple(range(len(entities.EFFECTS_MENU)))
    index_double = index_double + index_double

    return index_double

def effects_get_hilight():

    rect = entities.EFFECTS_RECT
    hilight_height = entities.MAIN_FORMAT['LINE_HEIGHT']
    hilight_row = entities.EFFECTS_HIGHLIGHT_ROW * hilight_height
    rect[1] = hilight_row

    return rect

def static_get_hilight():

    rect = entities.STATIC_RECT
    hilight_height = entities.MAIN_FORMAT['LINE_HEIGHT']
    hilight_row = entities.STATIC_SELECT_ROW * hilight_height
    rect[1] = hilight_row

    return rect

def edit_get_hilight():

    rect = entities.EDIT_RECT
    hilight_height = entities.MAIN_FORMAT['LINE_HEIGHT']
    hilight_row = entities.STATIC_SELECT_ROW * hilight_height
    rect[1] = hilight_row

    return rect

def animated_get_underscore():
    '''Underscore the first line where appropriate.'''

def static_get_underscore():
    '''Underscore the first line where appropriate.'''

def edit_get_underscore():
    '''Underscore the first line where appropriate.'''

def get_hour_step():

    effect = entities.EFFECT
    index = entities.CUR_WP

    try:
        step_h = (effect['DURATION'][index] / entities.WP_DUR) / 60
    except:
        step_h = 0

    return step_h

################## SOUND CLIPS ######################

def get_audio_track(track_name:str=None, format:str=None) -> dict:
    '''Randomly pick a sound track from the current ambient sounds group.'''

    if not track_name:

        ambient_group = getattr(elements, entities.EFFECT['GROUPS'][entities.CUR_WP])

        pick_one = entities.RANDINT(0, len(ambient_group) - 1)
        track_name = ambient_group[pick_one]

    track = getattr(elements, track_name)
    clip_name = track.get(format)
    entities.TRACK = track

    log_item(f'Sound Clip: {track['NAME']}')
    
    return clip_name

def get_clip_duration() -> int:
    '''Clip length in milliseconds.'''

    return entities.TRACK['DURATION'] * 1000

def get_pad() -> int:
    '''A random ammount of time between sound clips (ms).'''

    return entities.RANDINT(entities.PAD_MIN, entities.PAD_MAX)

################## LIGHTING EFFECTS ######################

def get_waypoint_duration():

    effect = entities.EFFECT
    index = entities.CUR_WP

# Convert duration to milliseconds
    duration = effect['DURATION'][index] # real time minutes
    duration *= 60 # real time seconds
    duration *= 1000 # real time milliseconds

# Adjustment for asyncio overhead
    duration *= entities.EFFECT['CLOCK_OFFSET']

# Apply the random factor
    random = effect['RANDOM'][index]
    d_max = duration # milliseconds
    d_min = duration * (random) # milliseconds
    duration = entities.RANDINT(int(d_max - d_min), int(d_max)) # milliseconds

# Scale the duration for model railroads
    duration /= entities.FAST_TIME_CLOCK # milliseconds

# The waypoint duration expressed in cycles
    return int(duration / entities.EFFECT['CLOCK_CYCLE']) # milliseconds / ms per cycle = cycles

def get_next_waypoint():

    waypoints = entities.EFFECT['WAYPOINTS']

    next_index = entities.CUR_WP + 1
    if len(waypoints) - 1 < next_index:
        next_index = 0

    return next_index

def get_color_step(start:float, finish:float):

    step = start - finish # decimal percent
    step *= entities.PWM_STEPS # pwm steps
    try:
        step /= entities.WP_DUR
    except:
        step = 0

    return step

def set_pwm_color(cw:bool):
    '''In state: EDIT. Manually changing the color values.'''

    color = entities.EDIT_SCREEN_ITEMS[entities.STATIC_SELECT_ROW]
    pwm_color_value = getattr(entities, color) # PWM expression

    if cw:
        pwm_color_value += entities.EDIT_PWM_STEPS # PWM expression
    else:
        pwm_color_value -= entities.EDIT_PWM_STEPS # PWM expression

    y = min(max(0, pwm_color_value), entities.PWM_STEPS) # PWM expression

    setattr(entities, color, y) # writes the new value to entities.<color>

def get_effect():

    entities.EFFECT = getattr(elements, entities.CURRENT_EFFECT[1])

def get_banks():

    effect = getattr(elements, entities.CURRENT_EFFECT[1])

    return effect['BANKS']

def animated_increment_waypoint():

        entities.RED -= entities.STEP_R
        entities.GREEN -= entities.STEP_G
        entities.BLUE -= entities.STEP_B
        entities.WARM -= entities.STEP_W
        entities.COOL -= entities.STEP_C

        entities.HOUR += entities.STEP_H
        entities.WP_DUR -= 1

def get_ease(dur:int=3500, ease_type:str=None):
    '''Creates a linear or exponential lighting fade.'''
# Used within lighting.fade_lights(fade:str)

    e = 2.718282
    # scale_factor = 0.370
    scale_factor = 0.373
    base = 1
    if ease_type == 'IN' or 'OUT':
        base = e * scale_factor
        
# Make the curve
    steps = dur / entities.DEFAULT_CYCLE
    exponent = steps/2
    curve:list = []
    for _ in range(0, steps):
        step = base**exponent
        curve.append(int(entities.DEFAULT_CYCLE * step))
        exponent -= 1
    # print(sum(curve))
# Trim the curve
    ease = []
    for i in curve[::-1]:
        if i in (0, 1, 2):
            continue
        if sum(ease) < dur:
            ease.append(i)
    # print(sum(ease))
    # print(ease)

    if ease_type == 'OUT':
        return ease[::-1]
    else:
        return ease
