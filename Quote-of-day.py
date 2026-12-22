        ### Quote of the Day v3.0 ###
# {1} add a pop method that picks chosen quote and saves it in a "used.json" log
# {2} add date-time seed to the logged quotes
# {3} make it a fully functional CLI tool


# saving quotes
import argparse
import json
import os
import random
import shutil  # add this to your imports at the top
from datetime import date

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "quotes.json")
BACKUP = os.path.join(BASE_DIR, "quotes_backup.json")
CORRUPT = os.path.join(BASE_DIR, "quotes_corrupt.json")
# FILENAME = "quotes.json"
LOGNAME = "used.json"  # type: ignore

def load_quotes():
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []  # first run: starts empty
    except json.JSONDecodeError:
        print("quotes.json is damaged. Starting empty; old file kept as quotes_corrupt.json")
        shutil.copy(FILENAME, CORRUPT)
        return []
    
# save quotes
def save_quotes(quotes):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(quotes, f, ensure_ascii=False, indent=2)
 
######################################################### 
       
## json save for log    
logs = []
    
def load_logs():
    if os.path.exists(LOGNAME):
        with open(LOGNAME, "r") as f:
            logs = json.load(f)
    else:
        logs = []  # starts empty on the very first run

# save logs
def save_logs(logs):
    with open(LOGNAME, "w") as f:
        json.dump(logs, f)



# dic's words
def add_quote(quotes, quote=None):
    quote = input("Enter New Quote: ").strip()

    if quote:
        quotes.append({"quote": quote})
        save_quotes(quotes)
        print(f"Quote \"{quote}\" is Added")
    else:
        print("Quote cannot be Empty!")

# randomizer
def ran_quote(quotes, logs):
    if not quotes:
        print("QOTD is Empty!")
        return
    quote = random.choice(quotes)
    print(f"QOTD is: {quote['quote']}")
    # return quote
    quotes[quote - 1] = True
    used = quotes.pop(quote - 1)
    save_quotes(quotes)

    logs = load_logs()
    logs.append(used)
    print(f"\"{used['quote']}\" is in the logs!")

# view 
def view_quotes(quotes):
    if not quotes:
        print("QOTD is Empty!")
        return
    print("Your Quotes: ")
    for i, q in enumerate(quotes, start=1):
        print(f"{i}- {q['quote']}")

# removing
def remove_quotes(quotes):
    view_quotes(quotes)
    if not quotes:
        return
    try:
        num = int(input("Enter Quote Number to Remove: "))
        if 1 <= num <= len(quotes):
            confirm = input(f"Remove \"{quotes[num-1]['quote']}\"? (y/n): ").lower().strip()
            if confirm == 'y':
                removed = quotes.pop(num - 1)
                save_quotes(quotes)
                print(f"Removed: {removed['quote']}")
            else: print("Cancelled")
        else:
            print("Invalid Quote Number!")
    except ValueError:
        print("Please enter a valid Number!")

# remove all
def remove_all_quotes(quotes):
    if not quotes:
        print("QOTD is Empty!")
        return
    confirm = input(f"This will delete all {len(quotes)} quotes. Type 'y' to confirm: ").lower().strip()
    if confirm == 'y':
        if os.path.exists(FILENAME):
            shutil.copy(FILENAME, BACKUP)
        quotes.clear()
        save_quotes(quotes)
        print("All quotes deleted. A backup was saved to quotes_backup.json.")
    else:
        print("Cancelled.")

# edit
def edit_q(quotes):
    view_quotes(quotes)
    if not quotes:
        return
    try:
        num = int(input("Enter Quote Number to Edit: "))
        if 1 <= num <= len(quotes):
            edited = input("Edit Quote: ").strip()
            if edited:
                quotes[num - 1]["quote"] = edited
                save_quotes(quotes)
                print(f"Quote {num} updated to: {edited}")
            else:
                print("Quote can't be Empty!")
        else:
            print("Invalid Quote Number!")
    except ValueError:
        print("Please enter a valid Number!")


# >>>> NEW FEATURE:: SAVING USED QUOTES IN A SEPARATE LOG.
def view_log(logs):
    logs = load_logs()
    if not logs:
        print("Only Us Chickens Here!")
        return
    
    print("\n Used Quotes:-")
    for index, log in enumerate(logs, start=1):
        print(f"{index}- \"{log['log']}\"")



# main entrance
def enter(): # - Add, Choose, Kill or View? (a/c/k/v)
    print("""
    -------------------
    ---- QOTD v2.0 ----
    -------------------
""")

# main
def main():
    quotes = []
    while True:
        enter()
        choice = input("- Add, Pick, Edit, Remove, View or Quit? [a/p/e/rm/v/q] ").lower().strip()

        if choice == 'a':
            add_quote(quotes)
        elif choice == 'p':
            ran_quote(quotes)
        elif choice == 'v':
            view_quotes(quotes)
        elif choice == 'e':
            edit_q(quotes)
        elif choice == 'rm':
            remove_quotes(quotes)
        elif choice == 'x':
            remove_all_quotes(quotes)
        elif choice == 'k':
            print("GoodBye!!")
            break
        else: print("Invalid Option!")

if __name__ == "__main__":
    main()