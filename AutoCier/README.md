##### **AutoCrier: A Warcry Random Warband Generator** 



AutoCrier is a Python program that generates valid randomized Warcry warbands using structured unit data and faction rules.  

Built as a personal project to explore algorithmic problem-solving, data management, modular design, and rule validation.





###### **Built With:**

Python v3.13.5

VSCode





###### **IMPORTANT!**

Please note that all data stored in units\_data.py was collected before the big update in 08/26/2024. Games Workshop updated a large amount of the units in the game and added quite a few more as well. I haven't had the time to update the data since I'm focusing on classes at the moment. Sorry for the inconvenience, but this is a fun personal project first and a usable product second, and my classes take priority over projects.





###### **How to Run:**

1\. Open warbandBuilder\_v3.py (the main file that powers AutoCrier)

2\. Run the program

3\. Answer the questions in the console. Spelling is important

4\. Enjoy your randomly generated warbands!

5\. Generated output is in the same format that Tabletop Simulator's Warcry table uses so you can put your warband directly onto the virtual table.

https://steamcommunity.com/sharedfiles/filedetails/?id=3328937378\&searchtext=warcry





###### **How It's Made:**

This is a fun project I started when relearning Python after 2 years of not touching it. It's made using dictionaries to store unit data which the main program can filter through to create a dictionary of all eligible units so it doesn't need to search the large dictionary more than once. It then adds 1-3 heros/allies to the warband and fills the rest with fighters. As it tries to add units, if it finds a unit that's too expensive or has been added to it's max value, then it removes said unit from the pool. This continues till the program creates a 1000pt warband or runs out of units to use.





###### **Challenges:**

I originally thought that adding bladeborn fighters would be my biggest challenge since almost all bladeborn fighters are unique names units, but that was relatively easy to implement, the real hidden challenge was bespoke warbands. Bespoke warbands are warbands designed by Games Workshop (creators of Warhammer) to be played in Warcry specifically. I knew that you got a 1000pt warband in a box, but I didn't know that you are given choices on what to build. For example you get 1 guy who can be given an axe or a sword. This can get more complicated with some warbands having mixed choices (Guy X can have A or B, Guy Y can have B or C, and Two Guy Zs can have A, C, or D) 

I addressed this by adding a unique 'model' key to the dictionaries of bespoke units. This key's value is filled with letters (similar to my example) to denote which unit model each unit could be built as. when the program tries to add a unit with the model key, it then searches for every other unit with the same values. Then is chooses from that list, checking a unit that has not reached it's maxed value and does not exceed the point limit.



I was also unaware of the Stormcast's Gladitorium Fighters, which is a warband that breaks one of the key rules of building warbands. If your warband ONLY contains Gladitorium Fighters then there is no limit to the number of heroes you can have (normal rules state max of 3 heroes/allies). I was doubly unaware of the Stormcast's Questors who are a warband with a similar rule except they can have up to 2 allies as well. I ended up having the program identify if the user wants these warbands and to run unique functions to create the warbands.





###### **Versions:**

***warbandBuilder\_v1.py:*** This was the test of the concept. I coded 2 dictionaries into the program: one with heroes from the Ironjawz faction, and one with fighters from the same faction. These dictionaries only had the key "name", and value "points". The goal here was to be able to randomly generate a warband with 1-3 heroes and as close to 1000 points as possible. I chose Ironjawz as my test faction for 2 reasons. One is that they are one of the smallest factions in the game so adding a dictionary and testing was easy, and two being that this was my first faction so I know them very well.



***warbandBuilder\_v2.py:*** This was the big first step into making a usable project. I created the external dictionary units\_data.py at this time. The program could now take any Age of Sigmar faction and create a warband using that faction/alliance's heroes, fighters, allies, monsters, and thralls. I got to learn about dictionaries of dictionaries and how to filter them.



***warbandBuilder\_v3.py:*** This is the completion of my main goal. To create a program that can randomly generate a legal warband of any faction and with all the current units of the game. This update added bespoke and bladeborn fighters into the mix.





###### **Future Goals:** 

&nbsp;- I always intended AutoCrier to eventually be a Discord bot so Warhammer servers can use it easily for quick and silly games.

&nbsp;- Update the units\_data.py dictionary with the new values for existing units and add the new units as well (thanks GW).

&nbsp;- A popular request is being able to upload your personal collection to generate a warband with models you own.





###### **What Each File Does:**

***warbandBuilder\_v3.py:*** This is the main file. It takes the data from units\_data.py and creates random warbands within the rules of Warcry. It can work with any:

&nbsp;- Age of Sigmar Faction

&nbsp;- Bespoke Warband (Warcry specific units)

&nbsp;- Bladeborn Fighters (Underworlds units)

&nbsp;- Heroes of Allied Factions

&nbsp;- Alliance Monsters

&nbsp;- Alliance Thralls

&nbsp;- Alliance specific Allies (i.e. Gobbapalooza and Grombrindal)



***units\_data.py:*** This is a dictionary of all 1240 units in Warcry (pre 08/26/2024 update). Information stored here is name, point cost, faction, alliance, source, type, if there's a max you can have, and if bespoke then what model choice it can be.



***factions\_data.py:*** This dictionary keeps the names of every faction and what grand alliance they are apart of.



***unitTranslator.py:*** This program is how I made the massive units\_data dictionary. It takes input specifically from the site Warcrier.com. All you do is make a warband in the site of every unit in a faction then paste it into the unit\_roster variable. Update the faction, alliance, and source variables. Then run it and units\_data.py will create new entries for new units or update existing units.





###### **Author:**

Greg Burns (Vic)

https://github.com/The-Guy-They-Hired-for-Art





###### **Known Issue:**

If the Cypher Lords faction is generated then there's a small chance that it will generate only 2 Mirror Blades and not 3. This happens due to how I have bespoke warbands set to generate when picking weapons. This is a problem that would require me to rewrite the whole program to solve and it only effects this one faction (and tbh, who even plays cypher lords? Pick a better faction). 









