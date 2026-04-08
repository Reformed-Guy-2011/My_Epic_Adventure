#1. Program Structure

#Your project must contain multiple Python files.

#Minimum required files:
#main.py
#guild.py
#adventurer.py
#quest.py
#storage.py

#You may add additional files if needed.

#Each file should have a clear responsibility.

#Example:
#one file for adventurer logic
#one file for quest logic
#one file that runs the program

#2. adventurer System
#Create a class that represents a adventurer.

#Each adventurer must have:
#name
#adventurer class (example: Warrior, Mage, Archer)
#level (starts at 1)
#experience points
#inventory
#active quests

#Your adventurer must support behaviors such as:

#gaining experience points
#leveling up when enough experience is earned
#adding items to inventory
#removing items from inventory
#accepting quests
#completing quests

#3. Quest System

#Create a class that represents a quest.

#Each quest must include:

#title
#difficulty level
#experience reward
#required item(s)
#completion status

#Rules:

#a quest cannot be completed unless the adventurer has the required item(s)
#completing a quest gives experience points
#completed quests should be tracked

#4. Guild Manager

#Create a class responsible for managing all adventurers.

#This part of the program should:
#create new adventurers
#store multiple adventurers
#allow selection of a adventurer
#assign quests to adventurers
#track the guild roster

#Use appropriate data structures to store information.

#Examples include:
#lists
#dictionaries

#5. Console Interaction
#You have two options on how you want to handle the user interaction with the console.
#A. provide menus with options the user can take
       #Example:
       #1. adventurer management
       #2. supply management
       #3. exit
#B. provide commands the user can put into the console that then get results back based on the command
       #Example commands:
       #create_adventurer
       #list_adventurers
       #select_adventurer
       #show_inventory
       #add_item
       #create_quest
       #assign_quest
       #complete_quest
       #save - challenge mode specific see end of doc for details
       #load - challenge mode specific see end of doc for details
       #quit

       #Example interaction:

       #Enter command:
       #> create_adventurer

       #Enter name:
       # Arin

       #Enter class:
       # Mage

#You may design the command flow in any reasonable way.
