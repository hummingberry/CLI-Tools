        ### This is an upgraded and modified version of the original password-generator project ###
        
import secrets
import json
import string 
import os
from pathlib import Path 

password_list = "passwords.json"
FILENAME = password_list

password = []

def character_generator(length): # a function that generates the strings implemented in said password
    characters = list(string.ascii_letters + string.digits + string.punctuation)
    password = ''.join(secrets.choice(characters) for _ in range (24))
    return password

def save_password(password_list): # it's supposed to save the passwords in a .json file for easy access
    with open(FILENAME, 'w', encoding='utf-8') as file:
        json.dump(password_list, file)
        
def read_passwords(): # obviously it reads the passwords in the json file
    if not Path(FILENAME):
        return []
    with open(FILENAME, 'r', encoding='utf-8') as file2:
        return json.load(file2)
    
def create_password_profile(): # takes input from user to save the passwords more cleanly and organized (e.i. berrxii@discord.gg)
    name = str(input("Enter username (e.i. berrxii): "))
    app = str(input("Enter app (e.i. discord.gg): "))
    pswd_profile = str(f"{name}@{app}")
    
    password = character_generator(24)
    
    diction = {"pswd_profile": pswd_profile, "password": password }
    
    print(f"saved {password} for {pswd_profile} successfully!") 