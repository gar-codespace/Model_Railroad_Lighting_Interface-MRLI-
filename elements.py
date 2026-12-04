'''
Model Railroad Lighting Interface (MRLI)
The elements and groups of elements that make up all the effects.
Lighting effect waypoints are combined into an effect definition.
Sound groups are made from the clips in AMBIENCE.
'''

################## LIGHTING EFFECT DEFINITIONS ######################

BLACK = {
'EFFECT_NAME': 'All Off',
'CLOCK_CYCLE': 250, # Duration of asyncio await in milliseconds. Can be different for each effect definition.
'CLOCK_OFFSET':1, # Adjusts for asyncio overhead. Smaller = faster.
'WAYPOINTS':   ['E01'],
'DURATION':    [0], # Real time minutes
'RANDOM':      [0], # Decimal percent
'BANKS':       (0, 0, 0, 0, 0), # The 5 rgbwc led banks
}

MAINT = {
'EFFECT_NAME': 'Maintenance',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['E02'],
'DURATION':    [0],
'RANDOM':      [0],
'BANKS':       (1, 1, 1, 0, 1),
}

DAY = {
'EFFECT_NAME': 'Daytime',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['E15'],
'DURATION':    [0],
'RANDOM':      [0],
'BANKS':       (1, 0, 1, 1, 1),
}

OVERCAST = {
'EFFECT_NAME': 'Overcast',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['E16'],
'DURATION':    [0],
'RANDOM':      [0],
'BANKS':       (1, 0, 1, 0, 1),
}

TWILIGHT = {
'EFFECT_NAME': 'Twlight',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['E13'],
'DURATION':    [0],
'RANDOM':      [0],
'BANKS':       (1, 0, 1, 0, 1),
}

NIGHT = {
'EFFECT_NAME': 'Nighttime',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['E03'],
'DURATION':    [0],
'RANDOM':      [0],
'BANKS':       (1, 0, 1, 0, 1),
}

ALL_DAY = {
'EFFECT_NAME': 'A Complete Day',
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':.860,
'WAYPOINTS':   ['E03','E04','E05','E06','E07','E08','E09','E10','E11','E12','E13','E14'],
'DURATION':    [  120,  120,  120,  120,  120,  120,  120,  120,  120,  120,  120,  120],
'RANDOM':      [   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0,   .0],
'BANKS':       (1, 0, 1, 1, 1),
}

STORMY = {
'EFFECT_NAME': 'A Stormy Night',
'CLOCK_CYCLE': 8,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['E17','E17','E18','E18'],
'DURATION':    [  1.0,  1.2,  1.0,  1.2],
'RANDOM':      [   .8,   .8,   .8,   .8],
'BANKS':       [0, 0, 0, 0, 1],
}

CLOUDY = {
'EFFECT_NAME': 'A Cloudy Day',
'CLOCK_CYCLE': 25,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['E15','E15','E16','E16'],
'DURATION':    [  4.0,  2.5,  2.9,  2.5],
'RANDOM':      [   .8,   .8,   .8,   .8],
'BANKS':       [1, 0, 1, 1, 1],
}

################## LIGHTING EFFECT WAYPOINTS ######################

E01 = {
'NAME'  :'Black',
'GROUP' :'A1', # Sound clip group
'HOUR'  :0, # Time of day if used
'RED'   :0, # Decinmal percent
'GREEN' :0,
'BLUE'  :0,
'WARM'  :0,
'COOL'  :0,
'SCENIC':0, # Toggle
}

E02 = {
'NAME'  :'Very Bright',
'GROUP' :'A1',
'RED'   :0,
'HOUR'  :0,
'GREEN' :0,
'BLUE'  :0,
'WARM'  :.99,
'COOL'  :.99,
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
'GROUP' : 'D1',
'HOUR'  :1,
'RED'   : 0.00,
'GREEN' : 0.00,
'BLUE'  :.0005,
'WARM'  : 0.00,
'COOL'  : .001,
'SCENIC':1,
}

E05 = {
'NAME'  :'03:00',
'GROUP' :'D1',
'HOUR'  :3,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :0.00,
'WARM'  :0.00,
'COOL'  :.001,
'SCENIC':1,
}

E06 = {
'NAME'  :'05:00',
'GROUP' :'C1',
'HOUR'  :5,
'RED'   :.000,
'GREEN' :0.00,
'BLUE'  :0.00,
'WARM'  :.000,
'COOL'  :0.00,
'SCENIC':1,
}

E07 = {
'NAME'  :'07:00',
'GROUP' :'B1',
'HOUR'  :7,
'RED'   :.004,
'GREEN' :.006,
'BLUE'  :0.00,
'WARM'  :.005,
'COOL'  :0.00,
'SCENIC':1,
}

E08 = {
'NAME'  :'09:00',
'GROUP' :'B1',
'HOUR'  :9,
'RED'   :0.02,
'GREEN' :0.02,
'BLUE'  :0.00,
'WARM'  :0.12,
'COOL'  :0.01,
'SCENIC':0,
}

E09 = {
'NAME'  :'11:00',
'GROUP' :'B1',
'HOUR'  :11,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :0.00,
'WARM'  :0.18,
'COOL'  :0.02,
'SCENIC':0,
}

E10 = {
'NAME'  :'13:00',
'GROUP' :'B1',
'HOUR'  :.0, 
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :0.00,
'WARM'  :0.18,
'COOL'  :0.03,
'SCENIC':0,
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
'NAME'  :'Midday',
'GROUP' :'B1',
'HOUR'  :0,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :0.00,
'WARM'  :0.18,
'COOL'  :0.02,
'SCENIC':0,
}

E16 = {
'NAME'  :'Overcast',
'GROUP' :'B1',
'HOUR'  :0,
'RED'   :0,
'GREEN' :0,
'BLUE'  :0,
'WARM'  :.004,
'COOL'  :.008,
'SCENIC':0,
}

E17 = {
'NAME'  :'Stormy',
'GROUP' :'E1',
'HOUR'  :0,
'RED'   :0,
'GREEN' :0,
'BLUE'  :.002,
'WARM'  :.000,
'COOL'  :.000,
'SCENIC':1,
}

E18 = {
'NAME'  :'Clearing',
'GROUP' : 'E1',
'HOUR'  :0,
'RED'   : 0.00,
'GREEN' : 0.00,
'BLUE'  :.0005,
'WARM'  : 0.00,
'COOL'  : .001,
'SCENIC':1,
}

################## AMBIENT SOUND GROUPS ######################

A1 = [ # silence
      'clip00'
      ]

B1 = [ # Daytime
      'clip01', # Seagulls
      'clip02', # Seagulls
      'clip03', # Seagulls
      'clip04', # Seagulls
      'clip05', # Seagulls
      'clip06', # Bells
      'clip07', # Bells
      'clip08', # Bells
      'clip09', # Whistle
      'clip11', # Brody 
      'clip12', # Train 
      'clip13', # Train 
      'clip14', # Train 
      'clip39', # Seagulls
      'clip16', # Horn
      'clip17', # Horn
      'clip35', # Horn
      'clip36', # Horn
      ]

C1 = [ # Twlight, same as day + crickets + morning + geese - gulls
      'clip06', # Bells
      'clip07', # Bells
      'clip08', # Bells
      'clip09', # Whistle
      'clip11', # Brody 
      'clip12', # Train 
      'clip13', # Train 
      'clip14', # Train 
      'clip39', # Seagulls
      'clip16', # Horn
      'clip17', # Horn
      'clip18', # Cricket
      'clip19', # Cricket
      'clip20', # Morning
      'clip21', # Morning
      'clip35', # Horn
      'clip36', # Horn
      'clip37', # Geese
      'clip38'  # Geese
      ]

D1 = [ # Night time, daytime - gulls + crickets + owles
      'clip06', # Bell
      'clip07', # Bell
      'clip08', # Bell
      'clip09', # Whistle
      'clip11', # Brody
      'clip12', # Train
      'clip13', # Train
      'clip14', # Train
      'clip16', # Horn
      'clip17', # Horn
      'clip18', # Cricket
      'clip19', # Cricket
      'clip19', # Cricket
      'clip22', # Night
      'clip23', # Owl
      'clip24', # Owl
      'clip36', # Horn
      ]

E2 = [ # Stormy
      'clip27', # Thunder
      'clip27', # Thunder
      'clip28', # Thunder
      'clip28', # Thunder
      'clip29', # Thunder
      'clip30', # Wind
      'clip31', # Wind
      'clip31', # Wind
      'clip32', # Bells 
      'clip33', # Bells 
      'clip12', # Train
      'clip13', # Train
      'clip14', # Train
      'clip11', # Brody
      'clip35', # Horn
      'clip36', # Horn
      ]

E1 = [ # Stormy test
      'clip27',
      'clip28',
      'clip29',
      ]

################## AMBIENT SOUND CLIPS ######################

AMBIENCE = { 
            'NAME': 'The library of sound effects',
              #  File      Name,    Duration, Description   VFX   Vol flag
                'clip00':('SILENCE0OGG', 10, 'Silence',     None),
                'clip01':('GULLS001OGG', 16, 'Seagulls 1',  None),
                'clip02':('GULLS002OGG',  9, 'Seagulls 2',  None),
                'clip03':('GULLS003OGG',  8, 'Seagulls 3',  None),
                'clip04':('GULLS004OGG', 13, 'Seagulls 4',  None),
                'clip05':('GULLS005OGG', 20, 'Seagulls 5',  None),
                'clip06':('BELL0001OGG',  6, 'Bells 1',     None, 1),
                'clip07':('BELL0002OGG',  5, 'Bells 2',     None, 1),
                'clip08':('BELL0003OGG',  3, 'Bells 3',     None, 1),
                'clip09':('WHISTLE1OGG',  3, 'Whistle 1',   None, 1),
                'clip10':('WELCOME1OGG',  6, 'Welcome',     None),
                'clip11':('BRODY001OGG',  2, 'Brody 1',     None, 1),
                'clip12':('TRAIN001OGG', 12, 'Train 1',     None),
                'clip13':('TRAIN002OGG', 12, 'Train 2',     None),
                'clip14':('TRAIN002OGG',  9, 'Train 3',     None),
                'clip15':('HORN0001OGG',  5, 'Horn 1',      None), # Not used
                'clip16':('HORN0002OGG',  5, 'Horn 2',      None),
                'clip17':('HORN0003OGG',  5, 'Horn 3',      None),
                'clip18':('CRICKET1OGG',  8, 'Cricket 1',   None),
                'clip19':('CRICKET2OGG',  7, 'Cricket 2',   None),
                'clip20':('MORNING1OGG', 12, 'Morning 1',   None),
                'clip21':('MORNING2OGG', 19, 'Morning 2',   None),
                'clip22':('NIGHT001OGG', 11, 'Night 1',     None),
                'clip23':('OWL00001OGG',  1, 'Owl 1',       None, 1),
                'clip24':('OWL00002OGG',  3, 'Owl 2',       None, 1),
                'clip25':('THUNDER0OGG',  9, 'Thunder 0',   None),
                'clip26':('THUNDER1OGG', 12, 'Thunder 1',   None),
                'clip27':('THUNDER2OGG', 18, 'Thunder 2', 'bolt'),
                'clip28':('THUNDER3OGG', 11, 'Thunder 3', 'bolt'),
                'clip29':('THUNDER4OGG', 19, 'Thunder 4', 'bolt'),
                'clip30':('WIND0001OGG', 19, 'Wind 1',      None),
                'clip31':('WIND0002OGG', 19, 'Wind 2',      None),
                'clip32':('BELLS004OGG',  7, 'Bells 4',     None, 1),
                'clip33':('BELLS005OGG',  7, 'Bells 5',     None, 1),
                'clip34':('BELLS006OGG',  6, 'Bells 6',     None, 1),
                'clip35':('HORN0004OGG',  5, 'Horn 4',      None, 1),
                'clip36':('HORN0005OGG',  5, 'Horn 5',      None, 1),
                'clip37':('GEESE001OGG',  7, 'Geese 1',     None),
                'clip38':('GEESE002OGG',  7, 'Geese 2',     None),
                'clip39':('GULLS006OGG',  8, 'Seagulls 6',  None), # Same as Seagulls 1
               } # The name is conformed to the soundboard specification

################## VISUAL EFFECTS ######################
'''Possibly confusing: LIGHTING and LIGHTNING look very similar.'''

LIGHTNING = [# pwm, MS
             (1400, 40),
             (1000, 40),
             (800, 40),
             (600, 40),
             (400, 40),
             (1400, 80),
             (1000, 80),
             (800, 80),
             (600, 80),
             (400, 80),
             (1000, 80),
             (600, 80),
             (200, 80),
             (0, 40),
             (0, 80),
             (0, 120),
             (0, 160),
             (0, 240),
             (0, 280)
             ]
