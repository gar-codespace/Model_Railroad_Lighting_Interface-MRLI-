'''
Model Railroad Lighting Interface (MRLI)

These are the functions called from run_lighting_effect and run_ambient_effect in controller.MRLI.
'''

import entities
import elements
import model
import lighting


class States:
    '''String enum seems like overkill.'''

    WELCOME = 'welcome'
    EFFECTS = 'effects'
    ANIMATED = 'animated'
    STATIC = 'static'
    EDIT = 'edit'
    PAUSED = 'paused'
    STANDBY = 'standby'


entities.MACHINE_STATE = States.WELCOME
entities.STANDBY_TOGGLE = States.WELCOME

def _into_standby():

    entities.EVENT_TRACK = entities.STANDBY_IN_CLIP

    model.set_bank_values((0, 0, 0, 0, 0))

    entities.STANDBY_TOGGLE = entities.MACHINE_STATE
    entities.MACHINE_STATE = States.STANDBY
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')


########### MACHINE_STATE: WELCOME


def welcome_anti_clockwise():
    entities.MACHINE_STATE = States.EFFECTS
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    return model.get_effects_list()

def welcome_clockwise():
    entities.MACHINE_STATE = States.EFFECTS
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    return model.get_effects_list()

def welcome_click():
    entities.MACHINE_STATE = States.EFFECTS
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    return model.get_effects_list()

def welcome_toggle():
    '''Puts machine in standby.'''

    entities.MACHINE_STATE = States.EFFECTS
    _into_standby()

    return model.get_empty_list()


########### MACHINE_STATE: EFFECTS


def effects_anti_clockwise():
    '''Scrolls the effects menu.'''

    entities.EFFECTS_MENU_FIRST_ITEM -= 1
    if entities.EFFECTS_MENU_FIRST_ITEM < 0:
        entities.EFFECTS_MENU_FIRST_ITEM = len(entities.EFFECTS_MENU) - 1

    return model.get_effects_list()

def effects_clockwise():
    '''Scrolls the effects menu.'''

    entities.EFFECTS_MENU_FIRST_ITEM += 1
    if entities.EFFECTS_MENU_FIRST_ITEM > len(entities.EFFECTS_MENU) - 1:
        entities.EFFECTS_MENU_FIRST_ITEM = 0

    return model.get_effects_list()

def effects_click():
    '''Select an effect.'''

    entities.CURRENT_EFFECT = entities.EFFECTS_MENU.get(entities.EFFECTS_HILIGHTED_EFFECT)
    entities.EFFECT = getattr(elements, entities.CURRENT_EFFECT[1])
    entities.CUR_WP = entities.CURRENT_EFFECT[2]

    entities.MACHINE_STATE = States.STATIC
    if len(entities.EFFECT['WAYPOINTS']) > 1:
        entities.MACHINE_STATE = States.ANIMATED

    lighting.set_up_lighting()
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')
    entities.LOGGING_MESSAGE.append(f'Selected Effect: {entities.EFFECT['EFFECT_NAME']}')
    entities.WAYPOINT_START = entities.UTIME.time() # Waypoint duration timer.

    return model.get_status_list()

def effects_get_hilight():

    rect = entities.EFFECTS_RECT
    hilight_height = entities.MAIN_FORMAT['LINE_HEIGHT']
    hilight_row = entities.EFFECTS_HIGHLIGHT_ROW * hilight_height
    rect[1] = hilight_row

    return rect

def effects_toggle():
    '''Puts machine in standby.'''

    _into_standby()

    return model.get_empty_list()


########### MACHINE_STATE: ANIMATED


def animated_select_clip():
    '''Selects the paused sound clip.'''

    entities.EVENT_TRACK = entities.PAUSE_CLIP

def animated_click():
    '''Pause effect.'''

    entities.MAIN_DISPLAY_BRIGHT = entities.DISPLAY_DIM
    entities.MACHINE_STATE = States.PAUSED
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

def animated_click2():
    '''Return to the effects menu.'''
    
    entities.MACHINE_STATE = States.EFFECTS
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    return model.get_effects_list()

def animated_increment_waypoint():

    model.increment_waypoint()

def animated_set_next_waypoint():

    if entities.WP_DUR <= 1:

        entities.WAYPOINT_END = entities.UTIME.time()
        entities.WAYPOINT_TIME = entities.WAYPOINT_END - entities.WAYPOINT_START

        entities.CUR_WP = model.get_next_waypoint()
        lighting.set_up_lighting()

        entities.LOGGING_MESSAGE.append(f'Waypoint Run Time: {entities.WAYPOINT_TIME} seconds')
        entities.LOGGING_MESSAGE.append(f'New Waypoint: {entities.WAYPOINT['NAME']}')
        entities.LOGGING_MESSAGE.append(f'Sound Group: {entities.WAYPOINT['GROUP']}')

        entities.WAYPOINT_START = entities.UTIME.time()

def animated_toggle():
    '''Puts machine in standby.'''

    _into_standby()

    return model.get_empty_list()

def animated_play_sound():
    '''Sound FX clips play in this state.'''

def animated_run_vfx():
    '''Visual effects run in this state.'''

def animated_first_line():
    '''The first line of the status screen is the time or effect or waypoint name.'''
    '''Can't import datetime for some reason.'''

    char_per_row = entities.MAIN_FORMAT['CHAR_PER_ROW']
    line_format = f'^{char_per_row}s' # Center on screen

    # name = entities.EFFECT['EFFECT_NAME'] # Either one can be used.
    name = entities.WAYPOINT["NAME"]
    
    text = f'{name:{line_format}}'

    if entities.WAYPOINT['HOUR'] != 0:

        if int(entities.HOUR) >= 24:
            entities.HOUR = 0

        hour = f'0{int(entities.HOUR)}'[-2:]
        minute = f'0{int((entities.HOUR - int(entities.HOUR))*60.0)}'[-2:]

        text = f' Hour: {hour}:{minute}'

    return text

def animated_get_underscore():
    '''Underscore the first line where appropriate.'''


########### MACHINE_STATE: STATIC


def static_anti_clockwise():
    '''Scroll a color to edit.'''

    row = entities.STATIC_SELECT_ROW + 1
    entities.STATIC_SELECT_ROW = min(row, 5)

    return model.get_status_list()

def static_clockwise():
    '''Scroll a color to edit.'''

    row = entities.STATIC_SELECT_ROW - 1
    entities.STATIC_SELECT_ROW = max(1, row)

    return model.get_status_list()

def static_click():
    '''Select a color to edit.'''

    entities.MACHINE_STATE = States.EDIT
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    return model.get_status_list()

def static_click2():
    '''Return to the effects menu.'''
    
    entities.MACHINE_STATE = States.EFFECTS
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    return model.get_effects_list()

def static_get_hilight():

    rect = entities.STATIC_RECT
    hilight_height = entities.MAIN_FORMAT['LINE_HEIGHT']
    hilight_row = entities.STATIC_SELECT_ROW * hilight_height
    rect[1] = hilight_row

    return rect

def static_get_underscore():
    '''Underscore the first line where appropriate.'''

def static_toggle():
    '''Puts machine in standby.'''

    _into_standby()

    return model.get_empty_list()

def static_bank(name, index):
    '''Toggles the named LED bank on or off.'''

    relay = f'{name}_R'

    entities.PIN(entities.PICO_PIN[relay]).toggle()
    entities.SINGLES[name][index] = entities.PIN(entities.PICO_PIN[relay]).value()

def static_play_sound():
    '''Sound FX clips play in this state.'''

def static_first_line():
    '''The first line of the status screen is the effect name.'''

    name = entities.CURRENT_EFFECT[0]
    char_per_row = entities.MAIN_FORMAT['CHAR_PER_ROW']
    line_format = f'^{char_per_row}s' # Center on screen

    return f'{name:{line_format}}'


########### MACHINE_STATE: EDIT


def edit_anti_clockwise():
    '''Reduce the selected colors brightness.'''

    color = entities.EDIT_SCREEN_ITEMS[entities.STATIC_SELECT_ROW]

    pwm_color_value = getattr(entities, color) # PWM expression
    pwm_color_value -= entities.EDIT_PWM_TICKS # PWM expression
    pwm_color_value = max(pwm_color_value, 0) # PWM expression

    setattr(entities, color, pwm_color_value) # writes the new value to entities.<color>
    model.set_pwm_values()

    return model.get_status_list()

def edit_clockwise():
    '''Increase the selected colors brightness.'''
    
    color = entities.EDIT_SCREEN_ITEMS[entities.STATIC_SELECT_ROW]

    pwm_color_value = getattr(entities, color) # PWM expression
    pwm_color_value += entities.EDIT_PWM_TICKS # PWM expression
    pwm_color_value = min(pwm_color_value, entities.PWM_STEPS) # PWM expression

    setattr(entities, color, pwm_color_value) # writes the new value to entities.<color>

    model.set_pwm_values()

    return model.get_status_list()

def edit_click():
    '''Return to the static menu.'''

    entities.MACHINE_STATE = States.STATIC
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    return model.get_status_list()

def edit_get_hilight():

    rect = entities.EDIT_RECT
    hilight_height = entities.MAIN_FORMAT['LINE_HEIGHT']
    hilight_row = entities.STATIC_SELECT_ROW * hilight_height
    rect[1] = hilight_row

    return rect

def edit_get_underscore():
    '''Underscore the first line where appropriate.'''

def edit_toggle():
    '''Puts machine in standby.'''

    _into_standby()

    return model.get_empty_list()

def edit_bank(name, index):
    '''Toggles the named LED bank on or off.'''

    relay = f'{name}_R'

    entities.PIN(entities.PICO_PIN[relay]).toggle()
    entities.SINGLES[name][index] = entities.PIN(entities.PICO_PIN[relay]).value()

def edit_play_sound():
    '''Sound FX clips play in this state.'''

def edit_first_line():
    '''The first line of the status screen is the effect name.'''

    name = entities.CURRENT_EFFECT[0]
    char_per_row = entities.MAIN_FORMAT['CHAR_PER_ROW']
    line_format = f'^{char_per_row}s' # Center on screen

    return f'{name:{line_format}}'


########### MACHINE_STATE: PAUSED


def paused_select_clip():

    entities.EVENT_TRACK = entities.UNPAUSE_CLIP

def paused_click():
    '''Unpause animated effect.'''

    entities.MACHINE_STATE = States.ANIMATED
    entities.MAIN_DISPLAY_BRIGHT = entities.DISPLAY_BRIGHT
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    return model.get_status_list()

########### MACHINE_STATE: STANDBY


def standby_toggle():
    '''Takes the machine out of standby.'''

    entities.EVENT_TRACK = entities.STANDBY_OUT_CLIP

    effect = getattr(elements, entities.CURRENT_EFFECT[1])

    model.set_bank_values(effect['BANKS'])
    entities.MACHINE_STATE = entities.STANDBY_TOGGLE
    entities.LOGGING_MESSAGE.append(f'Machine State: {entities.MACHINE_STATE}')

    if entities.MACHINE_STATE == 'effects':
        return model.get_effects_list()
    else:
         return model.get_status_list()
