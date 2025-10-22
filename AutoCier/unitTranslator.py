from units_data import units_list

unit_roster = """
```
----------
Warband Roster
720pts | 5 fighters

- Kavalos Centari (235pts, Hero)
- Mortek Cykloptian with Dread Glaive (145pts)
- Mortek Cykloptian with Nadirite Bident (145pts)
- Aviarch Harpy (115pts)
- Teratic Prowler (80pts)
----------
Generated on Warcrier.net
```
"""

faction = 'Teratic Cohort'
alliance = 'Death'
source = 'Bespoke'

roster = unit_roster

# Note: there is at least 1 AoS group that has unique units

def translate_warcrier(roster):
    roster = roster.splitlines()
    unit_list = []
    for line in roster:         #for each line of text
        if not line.find('- '): #find the fighter info

            #search paisted roster for unit info
            line_split = line.partition('(')                #first split the line [name, (, pts)]
            name = line_split[0].removeprefix('- ').strip() #get the name from the split
            info = line_split[2].partition('pts')           #split the info
            value = int(info[0])                            #get the point value from the split

            #find and assign the unit type
            if line.find('Hero') > 0: unit_type = 'Hero' 
            elif line.find('Monster') > 0: unit_type = 'Monster'
            elif line.find('Ally') > 0: unit_type = 'Ally'
            elif line.find('Thrall') > 0: unit_type = 'Thrall'
            else: unit_type = 'Fighter'

            #create unit dictionary to add to list
            if source == 'AoS':
                unit = {'name':name, 'points':value, 'type':unit_type, 'alliance':alliance, 'faction':faction, 'source':source}
            else:
                unit = {'name':name, 'points':value, 'type':unit_type, 'max':1, 'alliance':alliance, 'faction':faction, 'source':source}
            unit_list.append(unit)

    return (unit_list)

def update_unit_data(roster):
    for new_unit in roster:
        match = next((unit for unit in units_list if unit['name'] == new_unit['name']), None)
        if match:
            match.update(new_unit)
        else:
            units_list.append(new_unit)

update_unit_data(translate_warcrier(roster))

file_path = "C:/Users/Unifo/Desktop/Programming/Python/Projects/Warcry Warband Randomizer/units_data.py"

with open(file_path, 'w') as file:
    file.write('units_list = [\n')
    for unit in units_list:
        file.write(f"   {unit},\n")
    file.write(']')


