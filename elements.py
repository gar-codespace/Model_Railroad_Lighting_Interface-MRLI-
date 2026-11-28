EFFECTS_MENU = {# Name             Definition   Index
             0: ('Maintenance',   'MAINTENENCE',0),
             1: ('Daytime',       'DAY',        0),
             2: ('Overcast',      'OVERCAST',   0),
             3: ('Twilight',      'TWLIGHT',    0),
             4: ('Nightime',      'NIGHT',      0),
             5: ('11PM',          'ALL_DAY',    0),
             6: ('3AM',           'ALL_DAY',    2),
             7: ('7AM',           'ALL_DAY',    4),
             8: ('11AM',          'ALL_DAY',    6),
             9: ('3PM',           'ALL_DAY',    8),
            10: ('7PM',           'ALL_DAY',   10),
            11: ('A Cloudy Day',  'CLOUDY',     0),
            12: ('A Stormy Night','STORMY',     0),
            }

################## LIGHTING EFFECT DEFINITIONS ######################

BLACK = {
'EFFECT_NAME': 'All Off',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'ELEMENTS':    ['E01'],
'DURATION':    [100], # duration of waypoint
'RANDOM':      [0],
'BANKS':       [0, 0, 0, 0, 0],
}

MAINTENENCE = {
'EFFECT_NAME':  'Maintenance',
'CLOCK_CYCLE':  250,
'CLOCK_OFFSET': 1,
'ELEMENTS':     ['E02'],
'DURATION':     [100], # duration of waypoint
'RANDOM':       [0],
'BANKS':        [1, 1, 1, 1, 1],
}

DAY = {
'EFFECT_NAME': 'Daytime',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'ELEMENTS':    ['E09'],
'DURATION':    [100], # duration of waypoint
'RANDOM':      [0],
'BANKS':       [1, 0, 1, 1, 1],
}

OVERCAST = {
'EFFECT_NAME': 'Overcast',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'ELEMENTS':    ['E15'],
'DURATION':    [100], # duration of waypoint
'RANDOM':      [0],
'BANKS':       [1, 0, 1, 0, 1],
}

TWILIGHT = {
'EFFECT_NAME': 'Twlight',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'ELEMENTS':    ['E13'],
'DURATION':    [100], # duration of waypoint
'RANDOM':      [0],
'BANKS':       [1, 0, 1, 0, 1],
}

NIGHT = {
'EFFECT_NAME': 'Nighttime',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'ELEMENTS':    ['E03'],
'DURATION':    [100], # duration of waypoint
'RANDOM':      [0],
'BANKS':       [1, 0, 1, 0, 1],
}

ALL_DAY = {
'EFFECT_NAME':  'A Complete Day',
'CLOCK_CYCLE':  250,
'CLOCK_OFFSET':.860, # Smaller is faster
'ELEMENTS':     ['E03','E04','E05','E06','E07','E08','E09','E10','E11','E12','E13','E14'],
'DURATION':     [  120,  120,  120,  120,  120,  120,  120,  120,  120,  120,  120,  120],
'RANDOM':       [   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0],
'BANKS':        [1, 0, 1, 1, 1],
}

STORMY = {
'EFFECT_NAME': 'A Stormy Night',
'CLOCK_CYCLE': 8,
'CLOCK_OFFSET':1,
'ELEMENTS':    ['E16','E16','E04','E04'],
'DURATION':    [  1.0,  1.2,  1.0,  1.2],
'RANDOM':      [   .8,   .8,   .8,   .8],
'BANKS':       [0, 0, 0, 0, 1],
}

CLOUDY = {
'EFFECT_NAME': 'A Cloudy Day',
'CLOCK_CYCLE': 25,
'CLOCK_OFFSET':.8,
'ELEMENTS':    ['E09','E09','E15','E15'],
'DURATION':    [  4.0,  2.5,  2.9,  2.5],
'RANDOM':      [   .8,   .8,   .8,   .8],
'BANKS':       [0, 0, 0, 0, 1],
}

################## LIGHTING EFFECT ELEMENTS ######################

E01 = {
'NAME'  :'Black',
'GROUP' :'A1',
'HOUR'  :0,
'RED'   :0,
'GREEN' :0,
'BLUE'  :0,
'WARM'  :0,
'COOL'  :0,
'SCENIC':0,
}

E02 = {
'NAME'  :'Very Bright',
'GROUP' :'A1',
'RED'   :0,
'GREEN' :0,
'BLUE'  :0,
'WARM'  :0.99,
'COOL'  :0.99,
'SCENIC':1,
}

E03 = {
'NAME'  :'23:00',
'GROUP' :'D1',
'HOUR'  :23,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :.001,
'WARM'  :0.00,
'COOL'  :.001,
'SCENIC':1,
}

E04 = {
'NAME'  :'01:00',
'GROUP' :   'D1',
'HOUR'  :      1,
'RED'   :   0.00,
'GREEN' :   0.00,
'BLUE'  :  .0005,
'WARM'  :   0.00,
'COOL'  :   .001,
'SCENIC':      1,
}

E05 = {
'NAME'  :'03:00',
'GROUP' :   'D1',
'HOUR'  :      3,
'RED'   :   0.00,
'GREEN' :   0.00,
'BLUE'  :   0.00,
'WARM'  :   0.00,
'COOL'  :   .001,
'SCENIC':      1,
}

E06 = {
'NAME'  :'05:00',
'GROUP' :   'C1',
'HOUR'  :      5,
'RED'   :   .000,
'GREEN' :   0.00,
'BLUE'  :   0.00,
'WARM'  :   .000,
'COOL'  :   0.00,
'SCENIC':      1,
}

E07 = {
'NAME'  :'07:00',
'GROUP' :   'B1',
'HOUR'  :      7,
'RED'   :   .004,
'GREEN' :   .006,
'BLUE'  :   0.00,
'WARM'  :   .005,
'COOL'  :   0.00,
'SCENIC':      1,
}

E08 = {
'NAME'  :'09:00',
'GROUP' :   'B1',
'HOUR'  :      9,
'RED'   :   0.02,
'GREEN' :   0.02,
'BLUE'  :   0.00,
'WARM'  :   0.12,
'COOL'  :   0.01,
'SCENIC':      0,
}

E09 = {
'NAME'  :'11:00',
'GROUP' :   'B1',
'HOUR'  :     11,
'RED'   :   0.00,
'GREEN' :   0.00,
'BLUE'  :   0.00,
'WARM'  :   0.18,
'COOL'  :   0.02,
'SCENIC':      0,
}

E10 = {
'NAME'  :'13:00',
'GROUP' :   'B1',
'HOUR'  :     .0, 
'RED'   :   0.00,
'GREEN' :   0.00,
'BLUE'  :   0.00,
'WARM'  :   0.18,
'COOL'  :   0.03,
'SCENIC':      0,
}

E11 = {
'NAME'  :'15:00',
'GROUP' :'B1',
'HOUR'  :15,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :0.00,
'WARM'  :0.22,
'COOL'  :0.02,
'SCENIC':0,
}

E12 = {
'NAME'  :'17:00',
'GROUP' :'C1',
'HOUR'  :17,
'RED'   :.003,
'GREEN' :.002,
'BLUE'  :0.00,
'WARM'  :0.10,
'COOL'  :.001,
'SCENIC':1,
}

E13 = {
'NAME'  :'19:00',
'GROUP' :'C1',
'HOUR'  :19,
'RED'   :.006,
'GREEN' :.004,
'BLUE'  :0.00,
'WARM'  :.005,
'COOL'  :0.00,
'SCENIC':1,
}

E14 = {
'NAME'  :'21:00',
'GROUP' :'D1',
'HOUR'  :21,
'RED'   :.003,
'GREEN' :.002,
'BLUE'  :0.00,
'WARM'  :.003,
'COOL'  :.000,
'SCENIC':1,
}

E15 = {
'NAME'  :'Overcast',
'GROUP' :'B1',
'HOUR'  :0,
'RED'   :0,
'GREEN' :0,
'BLUE'  :0,
'WARM'  :.004,
'COOL'  :.008,
'SCENIC':1,
}

E16 = {
'NAME'  :'Moonless',
'GROUP' :'B1',
'HOUR'  :0,
'RED'   :0,
'GREEN' :0,
'BLUE'  :.002,
'WARM'  :.000,
'COOL'  :.000,
'SCENIC':1,
}
