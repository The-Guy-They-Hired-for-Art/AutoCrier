import random
from units_data import units_list
from factions_data import factions_dict
#from test_units_data import test_units_list

units = units_list
factions = factions_dict

MAX_POINTS = 1000
points = 0
warband = []

#select the faction
#check if faction is valid and get the faction's allience
faction = 'Darkoath Savagers'
alliance = 'Destruction'

include_allied_allies = False
include_allied_heros = False
include_mobs = False
include_thralls = False
include_bladeborn = False

include_allies = False
heros_only = False
heros_and_allies = False

ally_pool = []


while True:
    faction = input("What faction would you like to build? ").strip().lower().title()
    if factions.get(faction):
        allience = factions.get(faction)
        break
    else:
        print(f"{faction} is not a valid faction.")

#ask if extra types should be considered
def include(type):
    while True:
        x = input(f"Would you like {type} in your warband? (Y/N) ").strip().capitalize()
        if x == 'Y': 
            return True
        elif x == 'N': 
            return False
        else:
            print("Please type Y for yes or N for no.")

include_allied_heros = include("allied faction's heros")
include_allies = include('ally specific units')
include_mobs = include('monsters')
include_thralls = include('thralls')


if faction == 'Stormcast Eternals Questor Soulsworn': heros_and_allies = True

if faction == 'Stormcast Eternals Thunderstrike Stormcasts' and not (include_thralls or include_allied_heros or include_allies or include_mobs):
    num = random.randint(0,4)
    if num == 2:
        heros_only = True
        hero_pool = [unit for unit in units if unit.get('source') == 'Gladitorium Fighters']

else:
    if include_mobs: mob_pool = [mob for mob in units if mob['type'] == 'Monster' and mob['alliance'] == alliance]
    if include_allied_heros: ally_pool += [ally for ally in units if ally['type'] == 'Hero' and ally['alliance'] == alliance and ally['faction'] != faction]
    if include_allied_allies: ally_pool += [ally for ally in units if ally['type'] == 'Ally' and ally['alliance'] == alliance and ally['faction'] != faction]
    if include_thralls: ally_pool += [thrall for thrall in units if thrall['type'] == 'Thrall'and thrall['alliance'] == alliance]
    if include_bladeborn:
        hero_pool = [hero for hero in units if hero['type'] == 'Hero' and hero['faction'] == faction ]
        fighter_pool = [fighter for fighter in units if fighter['faction'] == faction and fighter['type'] == 'Fighter']
    else: #not including bladeborn
        hero_pool = [hero for hero in units if hero['type'] == 'Hero' and hero['faction'] == faction and hero['source'] in ('AoS', 'Bespoke')]
        fighter_pool = [fighter for fighter in units if fighter['faction'] == faction and fighter['type'] == 'Fighter'and fighter['source'] in ('AoS', 'Bespoke')]

if len(ally_pool) > 0:
    include_allies = True


#take a given unit list and randomly select one
#if the warband can afford it then add it
#else remove the unit from it's list so we don't pick it agien

def exceeds_max(unit, unit_pool):
    #if the fighter has a max key, check if reached
    if unit.get('max', None) is not None:
        for fighter in unit_pool:
            if fighter['name'] == unit['name'] and unit['max'] <= 0:
                print(f"{unit['name']} has reached max")
                return True
    return False

letter = ''
#if unit has build choices, then lower the max value of the choices not chosen
def lower_max(unit_pool, unit):
    print(f"lowering max of units with letter {letter}")
    for pool_unit in unit_pool:
        # if bespoke, lower all letters
        print(f"{pool_unit['name']}: {pool_unit['faction'] == unit['faction']} and {pool_unit.get('model')}")
        if pool_unit['faction'] == unit['faction'] and pool_unit.get('model') is not None:
            print("is lettered unit")
            if pool_unit['model'].find(letter) >= 0:
                print(f"{letter} was found in {pool_unit['model']}")
                print(f"updating {pool_unit['name']} from max {pool_unit['max']}",end=' ')
                
                pool_unit['max'] -= 1

                print(f"to {pool_unit['max']}")
        #else only lower this unit
        elif pool_unit['name'] == unit['name']:
            print(f"Only lowering {pool_unit['name']}")
            print(f"updating {pool_unit['name']} from max {pool_unit['max']}",end=' ')
            pool_unit['max'] -= 1
            print(f"to {pool_unit['max']}")
            return


def lower_max_of(unit):
    if unit['type'] == 'Fighter': lower_max(fighter_pool, unit)
    elif unit['faction'] == faction: lower_max(hero_pool, unit)
    else: lower_max(ally_pool, unit)


def remove_unit(unit):
    global fighter_pool, hero_pool, ally_pool, mob_pool

    if unit['type'] == 'Fighter':   # remove from fighter list if there
        fighter_pool.remove(unit)
        print(f"{unit['name']} removed from fighter_pool")

    elif unit['faction'] == faction:# or hero list 
        hero_pool.remove(unit)
        print(f"{unit['name']} removed from hero_pool")

    elif unit['type'] == 'Monster': # or mob list
        mob_pool.remove(unit)
        print(f"{unit['name']} removed from mob_pool")

    else:                           # or ally list
        ally_pool.remove(unit)
        print(f"{unit['name']} removed from ally_pool")
 

def add_unit(unit, unit_pool):
    cost = unit['points']

    global points, warband

    if cost + points <= MAX_POINTS and exceeds_max(unit, unit_pool) != True: # if unit is affordable and unique, add to warband     
        warband.append(unit)
        points += cost
        if unit.get('max', None) is not None:
            lower_max_of(unit)
            if exceeds_max(unit, unit_pool): remove_unit(unit)
        return True
    
    else:
        remove_unit(unit)
        return False
    

def choose_model(unit_pool):
    global letter
    choice_pool = []
    chosen_unit = random.choice(unit_pool)
    print(f"unit chosen: {chosen_unit['name']}")

    #if unit has a build choice:
    if chosen_unit.get('model'):
        #get the choices
        letters = chosen_unit['model'].split()
        print(f"unit has letters: {letters}")
        letter = random.choice(letters)
        for unit in unit_pool:
            #for every unit in the given pool: if it has a matching model letter:
            if unit.get('model', '').find(letter) >= 0:
                unique = True
                #and is not in choice_pool already
                for chosen in choice_pool:
                    if chosen['name'] == unit['name']: unique = False
                #add it to the choice_pool
                if unique: choice_pool.append(unit)

        print(f"These are the choices it can build with {letter}:")
        print_list(choice_pool)
        #then choose a unit based on choices
        chosen_unit = random.choice(choice_pool) 
    
    else: letter = 'None'

    #return the chosen unit to add_warband_unit()
    return chosen_unit



def add_warband_unit(unit_pool):
    global units

    print('------------------------')
    chosen_unit = choose_model(unit_pool)
    print(f'unit picked: {chosen_unit['name']}')
    success = add_unit(chosen_unit, unit_pool)
    print('unit was added' if success else 'unit could not be added')
    
    return success


def add_bladeborn_fighters():
    global fighter_pool
    for unit in warband:
        print(f"checking {unit['name']}... source: {unit['source']}")
        if unit.get('source') not in ('AoS', 'Bespoke', None):
            print(f"{unit['name']} is bladeborn")
            fighter_pool += [fighter for fighter in units if fighter['source'] == unit['source'] and fighter['type'] == 'Fighter']
    print_list(fighter_pool)


#for testing
def print_list(list):
    for i in list: print(i)
def print_names(list):
    for i in list: print(i['name'])
def print_max(list):
    print('-------------')
    for i in list: print(f"{i['name']} : {i.get('max')}")
    print('-------------')


#create lists for elegable heros, allies, and fighters
if heros_only:
    while points < MAX_POINTS and len(hero_pool) > 0:
        add_warband_unit(hero_pool)


else:
    #choose a leader
    add_warband_unit(hero_pool)

    if include_mobs == True: add_warband_unit(mob_pool)

    #add 0-2 heros/allies
    x = random.randint(0,2)
    while x > 0:
        ally_chance = random.randint(0,1)
        if len(ally_pool) == 0 and len(hero_pool) == 0:
            x = 0

        elif ally_chance == 0 and include_allies:
            if len(ally_pool) == 0: continue
            success = add_warband_unit(ally_pool)
            if success: x -= 1
        else:
            if len(hero_pool) == 0: continue
            success = add_warband_unit(hero_pool)
            if success: x -= 1

    if heros_and_allies:
        while points < MAX_POINTS and len(hero_pool) > 0:
            add_warband_unit(hero_pool)

    else: 
        #if a bladeborn hero was picked, add thier fighters
        add_bladeborn_fighters()

        #randomly add units to warband and remove expensive units from list
        while points < MAX_POINTS and len(fighter_pool) > 0:
            add_warband_unit(fighter_pool)

#export warband in a format tts reads

warband_roster = f"```\n----------\n{faction} Warband\n{points}pts | {len(warband)} fighters"
for unit in warband:
    if unit['type'] != 'Fighter':
        warband_roster += f"\n- {unit['name']} ({unit['points']}pts, {unit['type']})"
    else:
        warband_roster += f"\n- {unit['name']} ({unit['points']}pts)"
warband_roster += "\n----------\nRandomly Generated by AutoCrier\n```"

print(warband_roster)