'''
Model Railroad Lighting Interface (MRLI)

Lighting effect waypoints are grouped into effect definitions.
Ambient sound tracks are grouped into ambient sound groups.
'''

################## LIGHTING FADE DEFINITIONS ######################
# IE: lighting.fade_lights(fade='WELCOME1')

WELCOME_0 = {
    'DESC':'Fade Black to Day',
    'BEGIN':'W01', # Waypoint name
    'END':'W09', # Waypoint name
    'DUR':4500, # Milliseconds
    'BANKS':(1, 0, 1, 1, 1), # On or off
    'EASE':'OUT', # IN, OUT or None for linear
}

WELCOME_1 = {
    'DESC':'Fade Black to Day',
    'BEGIN':'W01', # Waypoint name
    'END':'W09', # Waypoint name
    'DUR':4500, # Milliseconds
    'BANKS':(1, 0, 1, 1, 1), # On or off
    'EASE':'IN', # IN, OUT or None for linear
}

WELCOME_2 = {
    'DESC':'Fade Black to Day',
    'BEGIN':'W01', # Waypoint name
    'END':'W09', # Waypoint name
    'DUR':4500, # Milliseconds
    'BANKS':(1, 0, 1, 1, 1), # On or off
    'EASE':None, # IN, OUT or None for linear
}

WELCOME_3 = {
    'DESC':'Fade Black to Twlight',
    'BEGIN':'W01',
    'END':'W13',
    'DUR':4000,
    'BANKS':(1, 0, 1, 0, 1),
    'EASE':'OUT',
}

################## LIGHTING EFFECT DEFINITIONS ######################

BLACK = {
'EFFECT_NAME': 'All Off', # A display item.
'USE_NAME':    True, # Use EFFECT_NAME (True) or NAMES[index] (False) in the effects menu.
'CLOCK_CYCLE': 250, # Duration of asyncio await in milliseconds. Can be different for each effect definition.
'CLOCK_OFFSET':1, # Adjusts for asyncio overhead. Smaller = faster.
'WAYPOINTS':   ['W01'],
'DURATION':    [0], # Real time minutes.
'RANDOM':      [0], # Decimal percent.
'NAMES':       ['Black'], # Display items.
'BANKS':       (0, 0, 0, 0, 0), # The 5 rgbwc led banks are on (1) or off (0).
}

MAINT = {
'EFFECT_NAME': 'Maintenance',
'USE_NAME':    True,
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['W02'],
'DURATION':    [0],
'RANDOM':      [0],
'GROUPS':      ['A1'],
'NAMES':       ['Maintenance'],
'BANKS':       (1, 1, 1, 0, 1),
}

DAY = {
'EFFECT_NAME': 'Daytime',
'USE_NAME':    True,
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['W09'],
'DURATION':    [0],
'RANDOM':      [0],
'GROUPS':      ['B1'],
'NAMES':       ['Daytime'],
'BANKS':       (1, 0, 1, 1, 1),
}

OVERCAST = {
'EFFECT_NAME': 'Overcast',
'USE_NAME':    True,
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['W15'],
'DURATION':    [0],
'RANDOM':      [0],
'GROUPS':      ['B1'],
'NAMES':       ['Overcast'],
'BANKS':       (1, 0, 1, 0, 1),
}

TWILIGHT = {
'EFFECT_NAME': 'Twlight',
'USE_NAME':    True,
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['W13'], #W13
'DURATION':    [0],
'RANDOM':      [0],
'GROUPS':      ['C1'],
'NAMES':       ['Twlight'],
'BANKS':       (1, 0, 1, 0, 1),
}

NIGHT = {
'EFFECT_NAME': 'Nighttime',
'USE_NAME':    True,
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':1,
'WAYPOINTS':   ['W03'],
'DURATION':    [0],
'RANDOM':      [0],
'GROUPS':      ['D1'],
'NAMES':       ['Nighttime'],
'BANKS':       (1, 0, 1, 0, 1),
}

ALL_DAY = {
'EFFECT_NAME': 'A Complete Day',
'USE_NAME':    False, # Use an entry from the NAMES row
'CLOCK_CYCLE': 250,
'CLOCK_OFFSET':.859,
'WAYPOINTS':   [  'W03',  'W05',  'W07',  'W09',  'W11',  'W13'],
'DURATION':    [    240,    240,    240,    240,    240,    240],
'RANDOM':      [     .0,     .0,     .0,     .0,     .0,     .0],
'GROUPS':      [   'D1',   'D1',   'B1',   'B1',   'B1',   'C1'],
'NAMES':       ['23:00','03:00','07:00','11:00','15:00','19:00'],
'BANKS':       (1, 0, 1, 1, 1),
}

CLOUDY = {
'EFFECT_NAME': 'A Cloudy Day',
'USE_NAME':    True,
'CLOCK_CYCLE': 15,
'CLOCK_OFFSET':1,
'WAYPOINTS':   [  'W09',     'W09',    'W15',      'W15'],
'DURATION':    [    1.0,       2.5,      1.0,        2.5],
'RANDOM':      [     .8,        .8,       .8,         .8],
'GROUPS':      [   'B1',      'B1',     'B1',       'B1'],
'NAMES':       ['Sunny', 'Roll In', 'Cloudy', 'Roll Out'],
'BANKS':       (1, 0, 1, 1, 1),
}

STORMY = {
'EFFECT_NAME': 'A Stormy Night',
'USE_NAME':    True,
'CLOCK_CYCLE': 4,
'CLOCK_OFFSET':1,
'WAYPOINTS':   [   'W05',      'W05',   'W03',     'W03'],
'DURATION':    [     1.0,        3.2,     1.0,       3.2],
'RANDOM':      [      .8,         .8,      .8,        .8],
'GROUPS':      [    'E1',       'E1',    'E1',      'E1'],
'NAMES':       ['Stormy', 'Roll Out', 'Clear', 'Roll In'],
'BANKS':       (0, 0, 0, 0, 1),
}

################## LIGHTING EFFECT WAYPOINTS ######################

W01 = {
'DESC'  :'Black', # Brief description, used in logging.
'HOUR'  :0, # Time of day if used
'RED'   :0, # Decinmal percent
'GREEN' :0,
'BLUE'  :0,
'WARM'  :0,
'COOL'  :0,
'SCENIC':0, # Toggle on or off
}

W02 = {
'DESC'  :'Very Bright',
'RED'   :0,
'HOUR'  :0,
'GREEN' :0,
'BLUE'  :0,
'WARM'  :.99,
'COOL'  :.99,
'SCENIC':1,
}

W03 = {
'DESC'  :'Moonlight',
'HOUR'  :23,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :.0038,
'WARM'  :0.00,
'COOL'  :.0009,
'SCENIC':1,
}

W05 = {
'DESC'  :'Moonless',
'HOUR'  :3,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :0.0038,
'WARM'  :0.00,
'COOL'  :.00,
'SCENIC':1,
}

W07 = {
'DESC'  :'Morning',
'HOUR'  :7,
'RED'   :.0019,
'GREEN' :.0077,
'BLUE'  :0.00,
'WARM'  :.005,
'COOL'  :0.00,
'SCENIC':1,
}

W09 = {
'DESC'  :'Noontime',
'HOUR'  :11,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :0.00,
'WARM'  :0.18,
'COOL'  :0.02,
'SCENIC':0,
}

W11 = {
'DESC'  :'Afternoon',
'HOUR'  :15,
'RED'   :0.00,
'GREEN' :0.00,
'BLUE'  :0.00,
'WARM'  :0.22,
'COOL'  :0.02,
'SCENIC':0,
}

W13 = {
'DESC'  :'Evening',
'HOUR'  :19,
'RED'   :.006,
'GREEN' :.004,
'BLUE'  :0.00,
'WARM'  :.005,
'COOL'  :0.00,
'SCENIC':1,
}

W15 = {
'DESC'  :'Overcast',
'HOUR'  :0,
'RED'   :0,
'GREEN' :0,
'BLUE'  :0,
'WARM'  :.03,
'COOL'  :.02,
'SCENIC':0,
}

################## AMBIENT SOUND GROUPS ######################

A1 = [ # silence
      'TRACK00'
      ]

B1 = [ # Daytime
      'TRACK01', # Seagulls
      'TRACK02', # Seagulls
      'TRACK03', # Seagulls
      'TRACK04', # Seagulls
      'TRACK05', # Seagulls
      'TRACK06', # Bells
      'TRACK07', # Bells
      'TRACK08', # Bells
      'TRACK09', # Whistle
      'TRACK11', # Brody 
      'TRACK12', # Train 
      'TRACK13', # Train 
      'TRACK14', # Train 
      'TRACK39', # Seagulls
      'TRACK16', # Horn
      'TRACK17', # Horn
      'TRACK35', # Horn
      'TRACK36', # Horn
      ]

C1 = [ # Twlight, same as day + crickets + morning + geese - gulls
      'TRACK06', # Bells
      'TRACK07', # Bells
      'TRACK08', # Bells
      'TRACK09', # Whistle
      'TRACK11', # Brody 
      'TRACK12', # Train 
      'TRACK13', # Train 
      'TRACK14', # Train 
      'TRACK39', # Seagulls
      'TRACK16', # Horn
      'TRACK17', # Horn
      'TRACK18', # Cricket
      'TRACK19', # Cricket
      'TRACK20', # Morning
      'TRACK21', # Morning
      'TRACK35', # Horn
      'TRACK36', # Horn
      'TRACK37', # Geese
      'TRACK38'  # Geese
      ]

D1 = [ # Night time, daytime - gulls + crickets + owles
      'TRACK06', # Bell
      'TRACK07', # Bell
      'TRACK08', # Bell
      'TRACK09', # Whistle
      'TRACK11', # Brody
      'TRACK12', # Train
      'TRACK13', # Train
      'TRACK14', # Train
      'TRACK16', # Horn
      'TRACK17', # Horn
      'TRACK18', # Cricket
      'TRACK19', # Cricket
      'TRACK19', # Cricket
      'TRACK22', # Night
      'TRACK23', # Owl
      'TRACK24', # Owl
      'TRACK36', # Horn
      ]

E2 = [ # Stormy
      'TRACK27', # Thunder
      'TRACK27', # Thunder
      'TRACK28', # Thunder
      'TRACK28', # Thunder
      'TRACK29', # Thunder
      'TRACK30', # Wind
      'TRACK31', # Wind
      'TRACK31', # Wind
      'TRACK32', # Bells 
      'TRACK33', # Bells 
      'TRACK12', # Train
      'TRACK13', # Train
      'TRACK14', # Train
      'TRACK11', # Brody
      'TRACK35', # Horn
      'TRACK36', # Horn
      ]

E1 = [ # Stormy test
      'TRACK27',
      'TRACK28',
      'TRACK29',
      ]

################## AMBIENT SOUND TRACKS ######################

TRACK00 = {'NAME':'Silence',
           'DURATION':10, # Seconds
           'ADAFRUIT':'SILENCE1OGG', # Adafruit format
           'VFX':None, # Associated VFX
           'VOLUME':1, # Future use
          }

TRACK01 = {'NAME':'Seagulls 1',
           'DURATION':16,
           'ADAFRUIT':'GULLS001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK02 = {'NAME':'Seagulls 2',
           'DURATION':9,
           'ADAFRUIT':'GULLS002OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK03 = {'NAME':'Seagulls 3',
           'DURATION':8,
           'ADAFRUIT':'GULLS003OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK04 = {'NAME':'Seagulls 4',
           'DURATION':13,
           'ADAFRUIT':'GULLS004OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK05 = {'NAME':'Seagulls 5',
           'DURATION':20,
           'ADAFRUIT':'GULLS005OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK06 = {'NAME':'Bells 1',
           'DURATION':6,
           'ADAFRUIT':'BELL0001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK07 = {'NAME':'Bells 2',
           'DURATION':5,
           'ADAFRUIT':'BELL0002OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK08 = {'NAME':'Bells 3',
           'DURATION':3,
           'ADAFRUIT':'BELL0003OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK09 = {'NAME':'Whistle 1',
           'DURATION':3,
           'ADAFRUIT':'WHISTLE1OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK10 = {'NAME':'Welcome',
           'DURATION':6,
           'ADAFRUIT':'WELCOME1OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK11 = {'NAME':'Brody',
           'DURATION':2,
           'ADAFRUIT':'BRODY001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK12 = {'NAME':'Train 1',
           'DURATION':12,
           'ADAFRUIT':'TRAIN001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK13 = {'NAME':'Train 2',
           'DURATION':12,
           'ADAFRUIT':'TRAIN002OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK14 = {'NAME':'Train 3',
           'DURATION':9,
           'ADAFRUIT':'TRAIN003OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK15 = {'NAME':'Horn 1',
           'DURATION':5,
           'ADAFRUIT':'HORN0001OGG',
           'VFX':None,
           'VOLUME':1,
          } # Not used

TRACK16 = {'NAME':'Horn 2',
           'DURATION':5,
           'ADAFRUIT':'HORN0002OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK17 = {'NAME':'Horn 3',
           'DURATION':5,
           'ADAFRUIT':'HORN0003OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK18 = {'NAME':'Cricket 1',
           'DURATION':8,
           'ADAFRUIT':'CRICKET1OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK19 = {'NAME':'Cricket 2',
           'DURATION':7,
           'ADAFRUIT':'CRICKET2OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK20 = {'NAME':'Morning 1',
           'DURATION':12,
           'ADAFRUIT':'MORNING1OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK21 = {'NAME':'Morning 2',
           'DURATION':10,
           'ADAFRUIT':'MORNING2OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK22 = {'NAME':'Night 1',
           'DURATION':11,
           'ADAFRUIT':'NIGHT001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK23 = {'NAME':'Owl 1',
           'DURATION':1,
           'ADAFRUIT':'OWL00001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK24 = {'NAME':'Owl 2',
           'DURATION':3,
           'ADAFRUIT':'OWL00002OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK25 = {'NAME':'Thunder 0',
           'DURATION':9,
           'ADAFRUIT':'THUNDER0OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK26 = {'NAME':'Thunder 1',
           'DURATION':12,
           'ADAFRUIT':'THUNDER1OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK27 = {'NAME':'Thunder 2',
           'DURATION':18,
           'ADAFRUIT':'THUNDER2OGG',
           'VFX':'bolt',
           'VOLUME':1,
          }

TRACK28 = {'NAME':'Thunder 3',
           'DURATION':11,
           'ADAFRUIT':'THUNDER3OGG',
           'VFX':'bolt',
           'VOLUME':1,
          }

TRACK29 = {'NAME':'Thunder 4',
           'DURATION':19,
           'ADAFRUIT':'THUNDER4OGG',
           'VFX':'bolt',
           'VOLUME':1,
          }

TRACK30 = {'NAME':'Wind 1',
           'DURATION':19,
           'ADAFRUIT':'WIND0001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK31 = {'NAME':'Wind 2',
           'DURATION':19,
           'ADAFRUIT':'WIND0002OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK32 = {'NAME':'Bells 4',
           'DURATION':7,
           'ADAFRUIT':'BELLS004OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK33 = {'NAME':'Bells 5',
           'DURATION':7,
           'ADAFRUIT':'BELLS005OGG',
           'VFX':None,
           'VOLUME':1,
          }
TRACK34 = {'NAME':'Bells 6',
           'DURATION':6,
           'ADAFRUIT':'BELLS006OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK35 = {'NAME':'Horn 4',
           'DURATION':5,
           'ADAFRUIT':'HORN0004OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK36 = {'NAME':'Horn 5',
           'DURATION':5,
           'ADAFRUIT':'HORN0005OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK37 = {'NAME':'Geese 1',
           'DURATION':7,
           'ADAFRUIT':'GEESE001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK38 = {'NAME':'Geese 2',
           'DURATION':7,
           'ADAFRUIT':'GEESE002OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK39 = {'NAME':'Seagulls 6',
           'DURATION':16,
           'ADAFRUIT':'GULLS006OGG',
           'VFX':None,
           'VOLUME':1,
          } # Same as Seagulls 1

TRACK40 = {'NAME':'Goodbye',
           'DURATION':2,
           'ADAFRUIT':'GOODBYE1OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK41 = {'NAME':'See You Soon',
           'DURATION':2,
           'ADAFRUIT':'SEEYA001OGG',
           'VFX':None,
           'VOLUME':1,
          }

TRACK42 = {'NAME':'Welcome back',
           'DURATION':2,
           'ADAFRUIT':'WELCOME2OGG',
           'VFX':None,
           'VOLUME':1,
          }

################## VISUAL EFFECTS ######################
'''Possible confusion: LIGHTING and LIGHTNING look very similar.'''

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
