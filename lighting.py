'''
Model Railroad Lighting Interface (MRLI)
'''

import entities
import elements
import model


def set_up_effect():
    '''Load initial values into the Working Buffer.'''

    if entities.CURRENT_EFFECT[1] == 'SINGLES':
        entities.WORKING_BUFFER = entities.SINGLES
    else:
        entities.WORKING_BUFFER = getattr(entities, entities.CURRENT_EFFECT[1])
        entities.CLOCK_CYCLE = entities.WORKING_BUFFER['CLOCK_CYCLE']
        entities.CLOCK_OFFSET = entities.WORKING_BUFFER['CLOCK_OFFSET']

    entities.CUR_WP = entities.CURRENT_EFFECT[2]

    _lighting_effect_boiler_plate(entities.CUR_WP)

def set_next_waypoint():

    _lighting_effect_boiler_plate(entities.NEXT_WP)

def _lighting_effect_boiler_plate(index):
    '''Common to set_up_effect and set_next_waypoint.'''

    current_waypoint_name = entities.WP_NAME
    _get_waypoint_name(index)
    _get_sfx_group(index)
    _get_hour(index)

    if not current_waypoint_name == entities.WP_NAME:
        entities.LOGGING_MESSAGE.append(f'Waypoint Run Time: {entities.WAYPOINT_RUN_TIME} seconds')
        entities.LOGGING_MESSAGE.append(f'New Waypoint: {entities.WP_NAME}')
        entities.LOGGING_MESSAGE.append(f'Sound Group: {entities.CLIP_G}')

    _set_color_values(index)
    _set_up_banks(index)

    model.get_waypoint_duration(index)
    model.get_next_waypoint(index)
    model.get_color_steps()
    model.get_hour_steps()

    set_bank_relays()
    set_pwm_values()

def _get_waypoint_name(index):

    entities.WP_NAME = entities.WORKING_BUFFER['NAME'][index]

def _get_sfx_group(index):

    entities.CLIP_G = entities.WORKING_BUFFER['GROUP'][index]

def _get_hour(index):

    entities.HOUR = entities.WORKING_BUFFER['HOUR'][index]
    entities.TIME = entities.WORKING_BUFFER['TIME'][index]

def _set_color_values(index):
    
    entities.RED   = int(entities.WORKING_BUFFER['RED'][index] * entities.PWM_STEPS)
    entities.GREEN = int(entities.WORKING_BUFFER['GREEN'][index] * entities.PWM_STEPS)
    entities.BLUE  = int(entities.WORKING_BUFFER['BLUE'][index] * entities.PWM_STEPS)
    entities.WARM  = int(entities.WORKING_BUFFER['WARM'][index] * entities.PWM_STEPS)
    entities.COOL  = int(entities.WORKING_BUFFER['COOL'][index] * entities.PWM_STEPS)

def _set_color_values2(element):

    entities.RED   = int(element['RED'] * entities.PWM_STEPS)
    entities.GREEN = int(element['GREEN'] * entities.PWM_STEPS)
    entities.BLUE  = int(element['BLUE'] * entities.PWM_STEPS)
    entities.WARM  = int(element['WARM'] * entities.PWM_STEPS)
    entities.COOL  = int(element['COOL'] * entities.PWM_STEPS)
    
def _set_up_banks(index):

    entities.BANK_0 = entities.WORKING_BUFFER['BANK_0'][index]
    entities.BANK_1 = entities.WORKING_BUFFER['BANK_1'][index]
    entities.BANK_2 = entities.WORKING_BUFFER['BANK_2'][index]
    entities.BANK_3 = entities.WORKING_BUFFER['BANK_3'][index]
    entities.BANK_4 = entities.WORKING_BUFFER['BANK_4'][index]
    entities.SCENIC = entities.WORKING_BUFFER['SCENIC'][index]

def _set_up_banks2(banks:list):

    entities.BANK_0 = banks[0]
    entities.BANK_1 = banks[1]
    entities.BANK_2 = banks[2]
    entities.BANK_3 = banks[3]
    entities.BANK_4 = banks[4]

def set_bank_relays():

    entities.PIN(entities.PICO_PIN['BANK_0_R']).value(entities.BANK_0)
    entities.PIN(entities.PICO_PIN['BANK_1_R']).value(entities.BANK_1)
    entities.PIN(entities.PICO_PIN['BANK_2_R']).value(entities.BANK_2)
    entities.PIN(entities.PICO_PIN['BANK_3_R']).value(entities.BANK_3)
    entities.PIN(entities.PICO_PIN['BANK_4_R']).value(entities.BANK_4)
    entities.PIN(entities.PICO_PIN['SCENIC_R']).value(entities.SCENIC)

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

# def fade_lights(begin:str='Black', end:str=None):
#     '''
#     Fades between two waypoints in the SINGLES dictionary only.
#     Effect run time is the TIME value in the begin waypoint.
#     '''

#     entities.CUR_WP = entities.WORKING_BUFFER['NAME'].index(begin)
#     entities.NEXT_WP = entities.WORKING_BUFFER['NAME'].index(end)
#     start_duration = entities.WORKING_BUFFER['TIME'][entities.CUR_WP] * 60000  # minutes * 60 sec/min * 1000 ms/sec = milliseconds
#     entities.WP_DUR = start_duration / entities.DEFAULT_CYCLE

#     _set_color_values(entities.CUR_WP)
#     set_pwm_values()
#     _set_up_banks(entities.NEXT_WP)
#     set_bank_relays()

#     model.get_color_steps()
#     while entities.WP_DUR > 0:

#         model.increment_waypoint()
#         set_pwm_values()

#         entities.UTIME.sleep_ms(entities.DEFAULT_CYCLE)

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

    _set_up_banks2(banks)
    set_bank_relays()
    _set_color_values2(start)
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
'''
Putting the VFX in class VFX is the easy way to get getattr(VFX, attrib)() to work.
'''

class VFX:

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
    