'''
Model Railroad Lighting Interface (MRLI)
'''

import entities
import peripherals
import states
import model
import lighting


class MRLI:
    '''
    The MRLI display initializes with the welcome screen.
    The lights fade in.
    A 'welcome' sound clip is played.
    '''

    def __init__(self):

        entities.LOGGING_MESSAGE.append(f'Project: {entities.__project__}')
        entities.LOGGING_MESSAGE.append(f'Version: {entities.__version__}')
# Initialize The Pico
    # The relays that turn the led banks on or off
        model.assign_relay_pins()
    # Sets pico pins to pwm
        model.assign_pwm_pins()
    # Front panel buttons
        self.bC = model.get_button(pico_pin=entities.PICO_PIN['CONF_0_B'], params=entities.BUTTON_0, name='STANDBY')
        self.b0 = model.get_button(pico_pin=entities.PICO_PIN['BANK_0_B'], params=entities.BUTTON_0, name='BANK_0')
        self.b1 = model.get_button(pico_pin=entities.PICO_PIN['BANK_1_B'], params=entities.BUTTON_0, name='BANK_1')
        self.b2 = model.get_button(pico_pin=entities.PICO_PIN['BANK_2_B'], params=entities.BUTTON_0, name='BANK_2')
        self.b3 = model.get_button(pico_pin=entities.PICO_PIN['BANK_3_B'], params=entities.BUTTON_0, name='BANK_3')
        self.b4 = model.get_button(pico_pin=entities.PICO_PIN['BANK_4_B'], params=entities.BUTTON_0, name='BANK_4')
        self.bS = model.get_button(pico_pin=entities.PICO_PIN['SCENIC_B'], params=entities.BUTTON_0, name='SCENIC')

        self.bC.on(event=self.bC.RELEASE, callback=self._cb_conf_release)
        self.b0.on(event=self.b0.RELEASE, callback=self._cb_bank_release)
        self.b1.on(event=self.b1.RELEASE, callback=self._cb_bank_release)
        self.b2.on(event=self.b2.RELEASE, callback=self._cb_bank_release)
        self.b3.on(event=self.b3.RELEASE, callback=self._cb_bank_release)
        self.b4.on(event=self.b4.RELEASE, callback=self._cb_bank_release)
        self.bS.on(event=self.bS.RELEASE, callback=self._cb_bank_release)
    # Rotary Encoder
        self.e0 = model.get_encoder(pico_tra=entities.PICO_PIN['TRA'], pico_trb=entities.PICO_PIN['TRB'], pico_psh=entities.PICO_PIN['PSH'], params=entities.ENCODER_0)

        self.e0.on(event=self.e0.CW, callback=self._cb_clockwise)
        self.e0.on(event=self.e0.ACW, callback=self._cb_anti_clockwise)
        self.e0.on(event=self.e0.CLICK, callback=self._cb_click)
        self.e0.on(event=self.e0.MULTI, callback=self._cb_multi)

    def boot(self):
# Initialize the interface
        
        self.main_display = peripherals.Display(entities.DISPLAY_0) # Big OLED
        # self.main_display = peripherals.Display(entities.DISPLAY_1) # Small OLED
        self.sound = peripherals.Sound(entities.SOUND_CARD_0)
        model.logger()
# Start the interface
        model.make_effects_menu()
        model.get_menu_first_item()
        entities.CURRENT_EFFECT = entities.EFFECTS_MENU.get(entities.EFFECTS_HILIGHTED_EFFECT)
        self.main_display.update_display(model.get_welcome_list())
        self.sound.play_track(track_name=entities.EVENT_TRACK)
        lighting.fade_lights(begin='W01', end='W09', dur=5000, banks=[1, 0, 1, 1, 1])

################ methods in main - await entities.UASYNCIO.gather ##################
# How do these work without using async def ...?

    def run_lighting_effect(self):

        while(True):

            try: # set next waypoint only for animated effects
                attrib = f'{entities.MACHINE_STATE}_set_next_waypoint'
                getattr(states, attrib)() # IE states.aniamated_set_next_waypoint()
            except:
                pass

            try: # increment_waypoint only for animated effects
                attrib = f'{entities.MACHINE_STATE}_increment_waypoint'
                getattr(states, attrib)() # IE states.animated_increment_waypoint()
                model.set_pwm_values()
                self.main_display.update_display(model.get_status_list())
            except:
                pass

            model.logger()
            
            await entities.UASYNCIO.sleep_ms(entities.CLOCK_CYCLE)

    def run_ambient_effect(self):
        '''Ambient sound clips play when the state is ANIMATED, STATIC, or EDIT.'''

        while(True):

            try: # Play a sound clip
                attrib = f'{entities.MACHINE_STATE}_play_sound'
                getattr(states, attrib)() # IE states.animated_play_sound(), used as a boolean
                self.sound.play_track()
            except:
                pass

            try: # Run a visual effect
                attrib = f'{entities.MACHINE_STATE}_run_vfx'
                getattr(states, attrib)() # IE states.animated_run_vfx(), used as a boolean
                lighting.run_vfx()
            except:
                pass

            model.logger()
            wait = model.get_clip_duration() + model.get_pad()
            await entities.UASYNCIO.sleep_ms(wait)            

    def poll_the_controls(self):

        while(True):

            self.e0.poll()
            self.bC.poll()
            self.b0.poll()
            self.b1.poll()
            self.b2.poll()
            self.b3.poll()
            self.b4.poll()
            self.bS.poll() # that's an s not a five

            await entities.UASYNCIO.sleep_ms(entities.DEFAULT_CYCLE)

################# callbacks ##################

    def _cb_clockwise(self, clicks):

        try:
            attrib = f'{entities.MACHINE_STATE}_clockwise'
            display_content = getattr(states, attrib)() # IE states.welcome_clockwise()
            self.main_display.update_display(display_content)
        except:
            pass        

    def _cb_anti_clockwise(self, clicks):
        
        try:
            attrib = f'{entities.MACHINE_STATE}_anti_clockwise'
            display_content = getattr(states, attrib)() # IE states.welcome_anti_clockwise()
            self.main_display.update_display(display_content)
        except:
            pass

    def _cb_click(self, clicks):
        '''Encoder single click.'''

        try: # Plays either the pause or unpaused sound clip
            attrib = f'{entities.MACHINE_STATE}_select_clip'
            getattr(states, attrib)() # IE states.animated_select_clip()
            self.sound.play_track_now(track_name=entities.EVENT_TRACK)
        except:
            pass

        try:
            attrib = f'{entities.MACHINE_STATE}_click'
            display_content = getattr(states, attrib)() # IE states.welcome_click()
            self.main_display.update_display(display_content)
        except:
            pass

    def _cb_multi(self, clicks):
        '''Encoder multi clicks.'''
 
        try:
            attrib = f'{entities.MACHINE_STATE}_click2'
            display_content = getattr(states, attrib)() # IE states.welcome_click2()
            self.main_display.update_display(display_content)
        except:
            pass

    def _cb_conf_release(self, name, message):
        '''The 'confirm' button on the display module toggles standby.'''

        try:
            attrib = f'{entities.MACHINE_STATE}_toggle_standby'
            display_content = getattr(states, attrib)() # IE states.standby_toggle_standby()
            self.main_display.update_display(display_content)
        except:
            pass

        self.sound.play_track_now(track_name=entities.EVENT_TRACK)

    def _cb_back_release(self, name, message):
        '''The 'back' button on the display module.'''

    def _cb_bank_release(self, name, message):
        '''The scenic and 5 LED bank buttons.'''

        try:
            attrib = f'{entities.MACHINE_STATE}_bank' # IE states.edit_bank(name, index)
            getattr(states, attrib)(name)
        except:
            pass
