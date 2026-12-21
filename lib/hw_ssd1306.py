'''
Model Railroad Lighting Interface (MRLI)

Hardware library for an SSD1306 OLED, I2C interface.

params:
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

__fork__ = 'https://github.com/stlehmann/micropython-ssd1306/blob/master/ssd1306.py'
__author__ = 'Greg Ritacco'

import entities


# SSD1306 Commands
SET_DISP = entities.CONST(0xAE)
SET_DISP_CLK_DIV = entities.CONST(0xD5)
SET_MUX_RATIO = entities.CONST(0xA8)
SET_DISP_OFFSET = entities.CONST(0xD3)
SET_DISP_START_LINE = entities.CONST(0x40)
SET_CHARGE_PUMP = entities.CONST(0x8D)
SET_SEG_REMAP = entities.CONST(0xA0)
SET_COM_OUT_DIR = entities.CONST(0xC0)
SET_COM_PIN_CFG = entities.CONST(0xDA)
SET_CONTRAST = entities.CONST(0x81)
SET_PRECHARGE = entities.CONST(0xD9)
SET_VCOM_DESEL = entities.CONST(0xDB)
SET_ENTIRE_ON = entities.CONST(0xA4)
SET_NORM_INV = entities.CONST(0xA6)

SET_PAGE_ADDR = entities.CONST(0x22)
SET_COL_ADDR = entities.CONST(0x21)
SET_MEM_ADDR = entities.CONST(0x20)

# Subclassing FrameBuffer provides support for graphics primitives
# http://docs.micropython.org/en/latest/pyboard/library/framebuf.html
class SSD1306(entities.FRAMEBUF.FrameBuffer):
    def __init__(self, width, height, external_vcc):
        self.width = width
        self.height = height
        self.external_vcc = external_vcc
        self.pages = self.height // 8
        self.buffer = bytearray(self.pages * self.width)
        super().__init__(self.buffer, self.width, self.height, entities.FRAMEBUF.MONO_VLSB)
        self.init_display()

    def init_display(self):

        init_commands = [
            SET_DISP | 0x00,  # off
            SET_DISP_CLK_DIV | 0x00,
            SET_MUX_RATIO | self.height - 1,
            SET_DISP_OFFSET | 0x00,
            SET_DISP_START_LINE | 0x00,
            SET_CHARGE_PUMP | 0x10 if self.external_vcc else 0x14,
            SET_SEG_REMAP | 0x01,  # column addr 127 mapped to SEG0
            SET_COM_OUT_DIR | 0x08,  # scan from COM[N] to COM0
            SET_COM_PIN_CFG | 0x02 if self.width > 2 * self.height else 0x12,
            SET_CONTRAST | 0xFF,  # maximum
            SET_PRECHARGE | 0x22 if self.external_vcc else 0xF1,
            SET_VCOM_DESEL | 0x30,  # 0.83*Vcc
            SET_ENTIRE_ON,  # output follows RAM contents
            SET_NORM_INV,  # not inverted
            SET_MEM_ADDR,
            SET_DISP | 0x01,
        ]

        for cmd in init_commands:
            self._write_cmd(cmd)
            entities.UTIME.sleep_ms(1)

        self.fill(0)
        self.show()

    def poweroff(self):
        self.write_cmd(SET_DISP | 0x00)

    def poweron(self):
        self.write_cmd(SET_DISP | 0x01)

    def contrast(self, contrast):
        self.write_cmd(SET_CONTRAST)
        self.write_cmd(contrast)

    def invert(self, invert):
        self.write_cmd(SET_NORM_INV | (invert & 1))

    def show(self):
        x0 = 0
        x1 = self.width - 1
        if self.width == 64:
            # displays with width of 64 pixels are shifted by 32
            x0 += 32
            x1 += 32
        self.write_cmd(SET_COL_ADDR)
        self.write_cmd(x0)
        self.write_cmd(x1)
        self.write_cmd(SET_PAGE_ADDR)
        self.write_cmd(0)
        self.write_cmd(self.pages - 1)
        self.write_data(self.buffer)


class Driver(SSD1306):
    def __init__(self, width=None, height=None, bus=None, addr=None, external_vcc=False):
        self.i2c = bus
        self.addr = addr
        self.temp = bytearray(2)
        self.write_list = [b"\x40", None]  # Co=0, D/C#=1
        super().__init__(width, height, external_vcc)

    def write_cmd(self, cmd):
        self.temp[0] = 0x80  # Co=1, D/C#=0
        self.temp[1] = cmd
        self.i2c.writeto(self.addr, self.temp)

    def write_data(self, buf):
        self.write_list[1] = buf
        self.i2c.writevto(self.addr, self.write_list)
