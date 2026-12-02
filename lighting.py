'''
Model Railroad Lighting Interface (MRLI)
'''

import entities
import elements
import model

def set_up_lighting(index:int=0):

# Using effect definition
# entities.EFFECT is created at states.effects_click()
    entities.CUR_WP = index
    entities.NEXT_WP = model.get_next_waypoint(entities.EFFECT['ELEMENTS'])
    entities.EFF_NAME = entities.EFFECT['EFFECT_NAME']
    entities.CLOCK_CYCLE = entities.EFFECT['CLOCK_CYCLE']
    entities.CLOCK_OFFSET = entities.EFFECT['CLOCK_OFFSET']
    entities.WP_DUR = model.get_waypoint_duration(effect=entities.EFFECT, index=entities.CUR_WP)
    entities.STEP_H = model.get_hour_step(effect=entities.EFFECT, index=entities.CUR_WP)
    set_bank_relays(banks=entities.EFFECT['BANKS'])

# Using current element
    waypoint = getattr(elements, entities.EFFECT['ELEMENTS'][entities.CUR_WP])
    entities.WAYPOINT = getattr(elements, entities.EFFECT['ELEMENTS'][entities.CUR_WP])

    entities.CLIP_G = waypoint['GROUP']
    entities.HOUR = waypoint['HOUR']
    entities.WP_NAME = waypoint['NAME']
    _set_color_values(waypoint)
    set_pwm_values()
    # TODO is this in the right spot?
    entities.PIN(entities.PICO_PIN['SCENIC_R']).value(waypoint['SCENIC'])

# Using next element
    next_waypoint = getattr(elements, entities.EFFECT['ELEMENTS'][entities.NEXT_WP])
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
    
def set_bank_relays(banks:tuple):

    entities.PIN(entities.PICO_PIN['BANK_0_R']).value(banks[0])
    entities.PIN(entities.PICO_PIN['BANK_1_R']).value(banks[1])
    entities.PIN(entities.PICO_PIN['BANK_2_R']).value(banks[2])
    entities.PIN(entities.PICO_PIN['BANK_3_R']).value(banks[3])
    entities.PIN(entities.PICO_PIN['BANK_4_R']).value(banks[4])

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

def set_banks_to_0():

    entities.PIN(entities.PICO_PIN['BANK_0_R']).value(0)
    entities.PIN(entities.PICO_PIN['BANK_1_R']).value(0)
    entities.PIN(entities.PICO_PIN['BANK_2_R']).value(0)
    entities.PIN(entities.PICO_PIN['BANK_3_R']).value(0)
    entities.PIN(entities.PICO_PIN['BANK_4_R']).value(0)
    entities.PIN(entities.PICO_PIN['SCENIC_R']).value(0)

################ visual effects methods #################

def fade_lights(begin:str, end:str, dur:int, banks:list):
    '''
    Linear fade between two lighting effect elements.
    lighting.fade_lights2(begin='E01', end='E09', dur=5000, banks=[1, 0, 1, 1, 1])
    '''

    start = getattr(elements, begin)
    finish = getattr(elements, end)

    entities.HOUR = 0
    entities.STEP_H = 0
    entities.WP_DUR = dur / entities.DEFAULT_CYCLE
    entities.SCENIC = finish['SCENIC']

    set_bank_relays(banks)
    _set_color_values(start)
    set_pwm_values()

    entities.STEP_R = model.get_color_step(start['RED'], finish['RED'])
    entities.STEP_G = model.get_color_step(start['GREEN'], finish['GREEN'])
    entities.STEP_B = model.get_color_step(start['BLUE'], finish['BLUE'])
    entities.STEP_W = model.get_color_step(start['WARM'], finish['WARM'])
    entities.STEP_C = model.get_color_step(start['COOL'], finish['COOL'])

    while entities.WP_DUR > 0:

        model.increment_waypoint()
        set_pwm_values()

        entities.UTIME.sleep_ms(entities.DEFAULT_CYCLE)

def run_vfx():
    '''
    Runs the associated visual effect if it exists.
    Sound effects trigger visual effects.
    '''

    vfx = entities.AMBIENCE[entities.CLIP][3]

    try:
        attrib = f'run_{vfx}'
        getattr(VFX, attrib)() # IE run_bolt()
        entities.LOGGING_MESSAGE.append(f'Visual Effect: {vfx}')
    except:
        pass

########## VISUAL EFFECTS ###########

class VFX:
    '''
    Putting the VFX in class VFX is the easy way to get getattr(VFX, attrib)() to work.
    '''

    def run_bolt():
        '''
        Simulated lightning.
        sub_set is a list of random length between 5 and 10 made up
        from randomly selected tuples from entities.LIGHTNING
        '''

    # create a list of random length
        sample_count = len(entities.LIGHTNING) - 1 # The number of entries in entities.LIGHTNING
        sub_set_length = entities.RANDINT(5, 10) # A random number for the length of the subset
        sub_set = []
    # Populate the random list with randomly chosen tuples.
        for _ in range(sub_set_length):
            pick_one = entities.RANDINT(0, sample_count) # Random integer
            sub_set.append(entities.LIGHTNING[pick_one]) # An entry from entities.LIGHTNING picked at random
    # Run the randomly created list
        c = entities.PICO_PIN['COOL']
        for i in sub_set:

            entities.PWM(c).duty_u16(int(i[0]))
            entities.UTIME.sleep_ms(i[1])
    