'''
Model Railroad Lighting Interface (MRLI)
'''

import entities
import elements
import model

def set_up_lighting():

# Using effect definition
  # entities.EFFECT is created at states.effects_click() - model.get_effect()
  # entities.CUR_WP is created at states.effects_click()
  # entities.CUR_WP is also created at animated_set_next_waypoint()
    entities.NEXT_WP = model.get_next_waypoint()
    entities.CLOCK_CYCLE = entities.EFFECT['CLOCK_CYCLE']
    entities.WP_DUR = model.get_waypoint_duration()
    entities.STEP_H = model.get_hour_step()
    model.set_bank_values(banks=entities.EFFECT['BANKS'])

# Using current waypoint
    waypoint = getattr(elements, entities.EFFECT['WAYPOINTS'][entities.CUR_WP])
    entities.WAYPOINT = waypoint

    entities.HOUR = waypoint['HOUR']
    _set_color_values(waypoint)
    model.set_pwm_values()
    model.set_scenic_value(waypoint['SCENIC'])

# Using next waypoint
    next_waypoint = getattr(elements, entities.EFFECT['WAYPOINTS'][entities.NEXT_WP])
    entities.STEP_R = model.get_color_step(waypoint['RED'], next_waypoint['RED'])
    entities.STEP_G = model.get_color_step(waypoint['GREEN'], next_waypoint['GREEN'])
    entities.STEP_B = model.get_color_step(waypoint['BLUE'], next_waypoint['BLUE'])
    entities.STEP_W = model.get_color_step(waypoint['WARM'], next_waypoint['WARM'])
    entities.STEP_C = model.get_color_step(waypoint['COOL'], next_waypoint['COOL'])

def _set_color_values(element):

    entities.RED   = int(element['RED'] * entities.PWM_STEPS)
    entities.GREEN = int(element['GREEN'] * entities.PWM_STEPS)
    entities.BLUE  = int(element['BLUE'] * entities.PWM_STEPS)
    entities.WARM  = int(element['WARM'] * entities.PWM_STEPS)
    entities.COOL  = int(element['COOL'] * entities.PWM_STEPS)

def toggle_bank(name):
    '''Toggles the named LED bank on or off in machine state STATIC or EDIT.'''

    relay = f'{name}_R'
    entities.PIN(entities.PICO_PIN[relay]).toggle()

################ visual effects methods #################

def fade_lights(fade:str):
    '''
    Fade between two lighting effect waypoints.
    IE: lighting.fade_lights(fade='WELCOME').
    fade is defined in elements.
    '''

    parameters:dict = getattr(elements, fade)
    start:dict = getattr(elements, parameters['BEGIN'])
    finish:dict = getattr(elements, parameters['END'])
    ease = model.get_ease(dur=parameters['DUR'], ease_type=parameters['EASE'])

    entities.STEP_H = 0
    entities.WP_DUR = len(ease)

    model.set_bank_values(parameters['BANKS'])
    model.set_scenic_value(finish['SCENIC'])
    _set_color_values(start)
    model.set_pwm_values()

    entities.STEP_R = model.get_color_step(start['RED'], finish['RED'])
    entities.STEP_G = model.get_color_step(start['GREEN'], finish['GREEN'])
    entities.STEP_B = model.get_color_step(start['BLUE'], finish['BLUE'])
    entities.STEP_W = model.get_color_step(start['WARM'], finish['WARM'])
    entities.STEP_C = model.get_color_step(start['COOL'], finish['COOL'])

    for i in ease:
        model.animated_increment_waypoint()
        model.set_pwm_values()
        entities.UTIME.sleep_ms(i)

def run_bolt():
    '''
    Simulated lightning.
    sub_set is a list of random length between 5 and 10 made up
    from randomly selected tuples from entities.LIGHTNING
    '''

# create a list of random length
    sample_count = len(elements.LIGHTNING) - 1 # The number of entries in entities.LIGHTNING
    sub_set_length = entities.RANDINT(5, 10) # A random number for the length of the subset
    sub_set = []
# Populate the random list with randomly chosen tuples.
    for _ in range(sub_set_length):
        pick_one = entities.RANDINT(0, sample_count) # Random integer
        sub_set.append(elements.LIGHTNING[pick_one]) # An entry from entities.LIGHTNING picked at random
        sub_set.append((0, 40)) # End with lights off
# Run the randomly created list
    c = entities.PICO_PIN['COOL']
    for i in sub_set:

        entities.PWM(c).duty_u16(int(i[0]))
        entities.UTIME.sleep_ms(i[1])

def run_vfx():
    '''
    Runs the associated visual effect if it exists.
    Sound effects trigger visual effects.
    '''

    vfx = entities.TRACK['VFX']

    try:
        attrib = f'run_{vfx}'
        globals().get(attrib)()
        entities.LOGGING_MESSAGE.append(f'Visual Effect: {vfx}')
    except:
        pass
