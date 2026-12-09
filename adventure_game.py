
from secrets import choice
import time
import sys

class Character:
    def __init__(self, name, health, strength, speed, reach, status, selected, weapon):
        self.name = name
        self.health = health
        self.strength = strength
        self.speed = speed
        self.reach = reach
        self.status = status
        self.selected = selected
        self.weapon = weapon

    def restore(self):
        self.health += 10
        print(self.name, "restored health by drinking a health potion", self.health)

    def status_effect(self):
        print(self.name, self.status)

    def damage(self):
        self.health -= 20
        print(self.name, "lost health from an attack:", self.health)

    def print_status(self):
        print("You have selected ", self.name, "!")
        print("Your character's stats are:")
        print("Health:", self.health)
        print("Strength:", self.strength)
        print("Speed:", self.speed)
        print("Reach:", self.reach)
        print("Status:", self.status)
        

def loading_screen(): 
    for i in range(10):
        print("█" * i + "░" * (9 - i), end="\r")
        time.sleep(0.3)


class Monster():
    def __init__(self, name, health, strength, speed, reach, status, damage):
        self.name = name
        self.health = health
        self.strength = strength
        self.speed = speed
        self.reach = reach
        self.status = status
        self.damage = damage

    def damage(self):
        self.health -= 20
        print(self.name, "lost health from an attack:", self.health)

    def print_status(self):
        print("You have encountered a", self.name, "!")
        print("The monster's stats are:")
        print("Health:", self.health)
        print("Strength:", self.strength)
        print("Speed:", self.speed)
        print("Reach:", self.reach)
        print("Status:", self.status)

        

fighter = Character("Fighter", 100, 100, 90, 70, "energetic", False, "Sword Slash")
elf = Character("Elf", 70, 70, 110, 110, "agile", False, "Bow Shot")
giant = Character("Giant", 120, 120, 40, 80, "hungry", False, "Giant Smash")
goblin = Character("Goblin", 60, 100, 140, 40, "mischevious", False, "Dagger Stab")
mage = Character("Mage", 80, 120, 80, 80, "channeling", False, "Fireball")
assassin = Character("Assassin", 100, 100, 110, 50, "sneaky", False, "Shadow Strike")
vampire = Character("Vampire", 60, 120, 120, 60, "bloodthirsty", False, "Blood Drain")

Treants = Monster("Treants", 100, 100, 50, 80, "angry", 10) # in the deep forest and decoy as normal trees
Mimic = Monster("Mimic", 120, 120, 60, 70, "hungry", 20)  # in the crystal cave after defeating the Manticore
nightmare = Monster("Nightmare", 100, 100, 120, 90, "aggressive", 15) 
Manticore = Monster("Manticore", 110, 110, 80, 100, "fierce", 30) # in the crystal cave



def main_menu():
    print("""
    ╭──────────────────────────────────────────╮
    │       WELCOME TO adventure_game.py!      │
    ╰──────────────────────────────────────────╯

    ╔═══════════════════════╗
    ║  Select an option:    ║
    ╟───────────────────────╢
    ║  1. Start Game        ║
    ║  2. X Quit            ║
    ╚═══════════════════════╝
    """)
    choice = input(">")
    if choice == "1":
        print("Starting the game...")
        loading_screen()
        character = character_selection()
        return character
    elif choice == "2":
        print("Exiting the game. Goodbye!")
        exit()
    else:
        print("Invalid choice. Please select a valid option.")
        main_menu()

def character_selection():
    print("""
    ╭──────────────────────────────────────────╮
    │          Select Your Character           │
    ╰──────────────────────────────────────────╯

    ╔═══════════════════════╗
    ║ characterselect.exe   ║
    ╟───────────────────────╢
    ║  1. Fighter           ║
    ║  2. Elf               ║
    ║  3. Giant             ║
    ║  4. Goblin            ║
    ║  5. Mage              ║
    ║  6. Assassin          ║
    ║  7. Vampire           ║
    ║  8. X Quit            ║
    ╚═══════════════════════╝
    """)
    select = int(input(">"))
    while select < 1 or select > 8:
        print("Invalid choice. Please select a character from the list.")
        select=int(input(">")) 

    if select == 1:                                              
        fighter.print_status()
        fighter.selected = True
        return fighter
    
    elif select == 2:
        elf.print_status()
        elf.selected = True
        return elf
    elif select == 3:
        giant.print_status() 
        giant.selected = True
        return giant
    elif select == 4:
        goblin.print_status()
        goblin.selected = True
        return goblin
    elif select == 5:
        mage.print_status()
        mage.selected = True
        return mage
    elif select == 6:
        assassin.print_status()
        assassin.selected = True
        return assassin
    elif select == 7:
        vampire.print_status()
        vampire.selected = True
        return vampire
    elif select == 8:
        print("Exiting the game. Goodbye!")
        exit()


def user_input():
    return int(input(">"))

def introduction(character):
    if fighter.selected:
        print ("You wake up in a dark forest, disoriented and confused. You are a", character.name +", a fearless warrior, whose gone through many close battles. Alas you have slight memory loss, "
        "but you reach into your back pocket and find a crumpled message from the king. ")
    elif elf.selected:
        print("You wake up in a dark forest, disoriented and confused. You are an", character.name +", a nimble and agile elf, skilled in archery and stealth. Alas you have slight memory loss, "
        "but you reach into your back pocket and find a crumpled message from the king. ")
    elif giant.selected:
        print("You wake up in a dark forest, disoriented and confused. You are a", character.name +", a towering giant with immense strength and resilience. Alas you have slight memory loss, "
        "but you reach into your back pocket and find a crumpled message from the king. ")
    elif goblin.selected:
        print("You wake up in a dark forest, disoriented and confused. You are a", character.name +", a cunning and resourceful goblin, skilled in traps and deception. Alas you have slight memory loss, "
        "but you reach into your back pocket and find a crumpled message from the king. ")
    elif mage.selected:
        print("You wake up in a dark forest, disoriented and confused. You are a", character.name +", a powerful mage with mastery over arcane magic. Alas you have slight memory loss, "
        "but you reach into your back pocket and find a crumpled message from the king. ")
    elif assassin.selected:
        print("You wake up in a dark forest, disoriented and confused. You are an", character.name +", a stealthy assassin, skilled in infiltration and assassination. Alas you have slight memory loss, "
        "but you reach into your back pocket and find a crumpled message from the king. ")
    elif vampire.selected:
        print("You wake up in a dark forest, disoriented and confused. You are a", character.name +", a fearsome vampire with supernatural abilities. Alas you have slight memory loss, "
        "but you reach into your back pocket and find a crumpled message from the king. ")
    

def read_letter_from_king(): 

    choice2 = input("Do you want to read the message? (yes/no): ").lower()
    if choice2 == "yes":
        for i in range(10):
            print("█" * i + "░" * (9 - i), end="\r")
            time.sleep(0.3)
        
        print("""
            Dear adventuror, this is the King of Knotwood
            You have been hired to slay the elder dragon of greybound, a place so remote, no mapper has ever charted its lands. 
            With you, I have entrusted the latest map of these lands. You will need it to return to the castle. 
            Shall you slay the beast, you will be granted a most gracious reward. 
            Signed, the King of Knotwood

            **Be cautious, for the forest is filled with dangers and creatures that may hinder your journey. 
            **With determination in your heart, you set out to navigate the forest and fulfill your mission.  
            **Your adventure begins now. Good luck!
            """)
        
    elif choice2 == "no": 
    #using three quote makes makes a multi-line print statement
    # adding \n adds a new line 
        print("""
        You decide to ignore the message and continue your journey through the forest. \n """)
        time.sleep(0.3)
        print("""
        There was something eyeing you as their next meal, and you were attacked and died. Game Over.\n
        """)

def path_1():
    
    print("""
    ╭───────────────────────────────────────╮
    │          Select Your pathway          │
    ╰───────────────────────────────────────╯
    ╔═══════════════════════════════════════╗
    ║                Options                ║
    ╟───────────────────────────────────────╢
    ║  1.   Enter a forest                  ║
    ║  2.   Walk along the path             ║
    ║  3.   Search the nearby area          ║
    ╚═══════════════════════════════════════╝
    
    """)

    choice1 = user_input()
    if choice1 == 1:
        print("You chose to walk off the trail and into the expansive forest. Focused on making your way through the dense foliage, you fail to notice a hidden trap. Game Over."), sys.exit()
    elif choice1 == 2:
        print("You chose to walk along the path. You continue your journey.")
    elif choice1 == 3:
        print("You chose to search the nearby area. Something was eyeing you as their next meal and you were attacked and died. Game Over."), sys.exit()

def path_2():
    print("""
        ╭────────────────────────────────────────────╮
        │       Select Your Next Destination         │
        ╰────────────────────────────────────────────╯
        ╔════════════════════════════════════════════╗
        ║                  Options                   ║
        ╟────────────────────────────────────────────╢
        ║  1.   Walk into the scary looking cave     ║
        ║  2.   Walk towards the mansion             ║
        ║  3.   Search the nearby area               ║
        ╚════════════════════════════════════════════╝
        
        """)
    choice2 = user_input()
    if choice2 == 1:
        print("You chose to walk into the scary looking cave. What will you do next?")
    elif choice2 == 2:
        print("You chose to walk along the path that lead to a towering mansion. What will you do next?")
    elif choice2 == 3:
        print("You chose to climb the tree, as you make your way up the thin branches, you hear a crack. Next thing you know, you are falling down and hit te ground. Game Over."), sys.exit()


def path_3a(character):
    print("""
        ╭────────────────────────────────────────────╮
        │       Select Your Next Destination         │
        ╰────────────────────────────────────────────╯
        ╔════════════════════════════════════════════╗
        ║                  Options                   ║
        ╟────────────────────────────────────────────╢
        ║  1.   Explore deeper into the mine         ║
        ║  2.   Search for hidden treasures          ║
        ║  3.   Attempt to find an exit              ║
        ╚════════════════════════════════════════════╝
        
        """)
    choice3 = user_input()
    if choice3 == 1:
        print("You chose to explore deeper into the mine and encountered a Manticore. What will you do next?")
        print("Do you want to fight the Manticore or try to run away? ('a' for attack, 'b' for run) ")
        input_choice = input(">")
        if input_choice == "a":
            print("You chose to fight the Manticore. 's' for search your inventory, 'f' for use your weapon.")
            if input_choice == "s":
                print("You chose to search your inventory. You found a health potion and restored your health.")
                Character.restore()
            elif input_choice == "f":
                print("You chose to use your weapon. You attacked the Manticore with your weapon and dealt damage.")
                Monster.damage()
                if Manticore.health <= 0:
                    print("You have defeated the Manticore! You can now continue your journey.")
                elif Manticore.health > 0:
                    print("The Manticore is still alive and attacks you back. You lost health.")
                    Character.damage()
                    print("Do you want to charge your ultimate attack or continue the normal attack?" )
                    print("Type 'c' for charge ultimate attack or 'n' for normal attack.")
                    if input_choice == "c":
                        print("You chose to charge your ultimate attack.")
                        print("Manticore attacked you while you charging your ultimate.")
                        Character.damage()
                    elif input_choice == "n":
                        print("You chose to continue the normal attack.")
                        print("You attacked the Manticore with your weapon and dealt damage.")
                        Monster.damage()

                        
        elif input_choice == "b":
            print("You chose to run away from the Manticore. ")
    elif choice3 == 2:
        print("You chose to search for hidden treasures, but it turned out to be a mimic. ")
        print("Do you want to attack the Mimic or try to run away? (a for attack, b for run) ")
        input_choice = input(">")
        if input_choice == "a":
            print("You chose to fight the Mimic. ")
        elif input_choice == "b":
            print("You chose to run away from the Mimic. ")
    elif choice3 == 3:
        print("You chose to attempt to find an exit and successfully escaped the cave safely.")

def path_3b():
    print("""
        ╭────────────────────────────────────────────╮
        │       Select Your Next Destination         │
        ╰────────────────────────────────────────────╯
        ╔════════════════════════════════════════════╗
        ║                  Options                   ║
        ╟────────────────────────────────────────────╢
        ║  1.   Enter the mansion                    ║
        ║  2.   Investigate the surrounding area     ║
        ║  3.   Continue walking along the path      ║
        ╚════════════════════════════════════════════╝
        
        """)
    choice3b = user_input()
    if choice3b == 1:
        print("You chose to enter the mansion. ")
    elif choice3b == 2:
        print("You chose to investigate the surrounding area. ")
    elif choice3b == 3:
        print("You chose to continue walking along the path. ")

        
def path_4():
    print("The sun is setting soon. What do you do next?")
    time.sleep(0.2)
    print("""
        ╭────────────────────────────────────────────╮
        │               Choose wisely.               │
        ╰────────────────────────────────────────────╯
        ╔════════════════════════════════════════════╗
        ║                  Options                   ║
        ╟────────────────────────────────────────────╢
        ║  1.   Gather food.                         ║
        ║  2.   Find shelfter back in the cave.      ║
        ╚════════════════════════════════════════════╝
        
        """)
    choice4 = user_input()
    if choice4 == 1:
        print("You walk towards ######## and start eating. You were so focused on the food, you hadn't noticed ")
    elif choice4 == 2:
        print("You decided to head back to the cave.")
        time.sleep(0.2)
        print("As you turn around, you see a massive piece of steak standing up, walking towards you.")
    #Choice 1: Gather food.
    #Choice 2: Find shelter back in the cave. -Game Over. Something was following you and you went towards it.


def path_5():
    pass # placeholder, delete this when you have code here
"""
A magical being is flying down towards you. They have a message:
You found yourself struggling to survive. The conditions made it impossible. I'll take you. 

LAST CHOICE 1: GO WITH THE MAGICAL BEING. - The fairy takes you up and you see the king's castle! She's taking you there! But then you fly past.. (END)
LAST CHOICE 2: STAY ON YOUR OWN. - You exhaust yourself, never making it back to the king. Your new home is now in the forest. (END)
LAST CHOICE 3: ??? #FIGHT THE MAGICAL BEING. - 
"""

# EXAMPLE OF USING CHARACTER IN A FUNCTION:
def choose_path(character): # pass the character in as a parameter so that the function can use it
    
    # here is how call an attribute (variable)
    # attributes to choose from: name, health, strength, speed, reach, status, selected, weapon
    print("where should "+character.name+" go next?") 
    
    # here is how you call a method 
    # methods to choose from: restore, damage, print_status
    character.damage() 


"""
path 1 
"you wake up in the forest, but you lost your map, so now you must find your way back to report back to the king" 

Choice 1: walk through the forest - you got attacked and died bc you just woke up (or try to fight and you win/ proceeds to next path2/walk along the path)
Choice 2: walk along the path - next choice
Choice 3: search the area - something was eyeing you as their next meal and you died

# I'm think maybe we can have some reactions with the monsters, like the attacks. Sure sounds good

path 2 
the story continues with the adventurer walking along to the path when they discover a fork in the road. They must decide whether to 
head toward the scary looking crystal cave, continue along the path, or climb the tree.

Choice 1: Adventurer entered the scary looking cave
Choice 2: Adventurer continued along the path and it lead to a mansion. 
Choice 3: Adventurer climbed the tree but got scared of the height and fell. Game Over.

path 3a
The adventurer entered the caves, discovering an abandoned crystal mine. They must decide whether to explore deeper into the mine, 
search for hidden treasures, or attempt to find an exit.

Choice 1: Adventurer explored deeper into the mine and encountered a Manticore. fight?
Choice 2: Adventurer found a hidden chest, it turned out to be a mimic. Game Over or fight?
Choice 3: Adventurer found an exit and escaped the cave safely.

path 3b 
The adventurer continued along the path and discovered a mansion. 
They must decide whether to enter the mansion, investigate the surrounding area, or continue walking along the path.

path 4
The sun is setting soon. What do you do next?

Choice 1: Gather food.
Choice 2: Find shelter back in the cave. -Game Over. Something was following you and you went towards it.

path 5
A magical being is flying down towards you. They have a message:
You found yourself struggling to survive. The conditions made it impossible. I'll take you. 

LAST CHOICE 1: GO WITH THE MAGICAL BEING. - The fairy takes you up and you see the king's castle! She's taking you there! But then you fly past.. (END)
LAST CHOICE 2: STAY ON YOUR OWN. - You exhaust yourself, never making it back to the king. Your new home is now in the forest. (END)
LAST CHOICE 3: ??? #FIGHT THE MAGICAL BEING. - 
THE END
"""

character = main_menu() 
print("you chose: "+character.name)
print("you attacked with: "+character.weapon)
introduction(character)
read_letter_from_king()
path_1()
path_2()
path_3a(character)
path_3b()
path_4()
path_5()