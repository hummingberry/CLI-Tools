# saving quotes
import json
import os
import random

FILENAME = "quotes.json"

# Load koots at the start of the program
if os.path.exists(FILENAME):
    with open(FILENAME, "r") as f:
        koots = json.load(f)
else:
    koots = []  # starts empty on the very first run

# save quotes
def save_quotes(koots):
    with open(FILENAME, "w") as f:
        json.dump(koots, f)

# dic's words
def add_quote(koots):
    quote = input("Enter New Quote: ").strip()

    if quote:
        koots.append({"quote": quote})
        save_quotes(koots)
        print(f"Quote {quote} is Added")
    else:
        print("Quote cannot be Empty!")

# randomizer
def ran_quote(koots):
    if not koots:
        print("QOTD is Empty!")
        return
    quote = random.choice(koots)
    print(f"QOTD is: {quote['quote']}.")
    return quote

# view 
def view_quotes(koots):
    if not koots:
        print("QOTD is Empty!")
        return
    print("Your Quotes: ")
    for i, q in enumerate(koots, start=1):
     print(f"{i}- {q['quote']}")

# removing
def remove_quotes(koots):
    view_quotes(koots)
    if not koots:
        return
    try:
        num = int(input("Enter Quote Number to Remove: "))
        if 1 <= num <= len(koots):
            confirm = input(f"Remove \"{koots[num-1]['quote']}\"? (y/n): ").lower().strip()
            if confirm == 'y':
                removed = koots.pop(num - 1)
                save_quotes(koots)
                print(f"Removed: {removed['quote']}")
            else: print("Cancelled")
        else:
            print("Invalid Quote Number!")
    except ValueError:
        print("Please enter a valid Number!")

import shutil  # add this to your imports at the top

# remove all
def remove_all_quotes(koots):
    if not koots:
        print("QOTD is Empty!")
        return
    confirm = input(f"This will delete all {len(koots)} quotes. Type 'y' to confirm: ").lower().strip()
    if confirm == 'y':
        if os.path.exists(FILENAME):
            shutil.copy(FILENAME, "quotes_backup.json")
        koots.clear()
        save_quotes(koots)
        print("All quotes deleted. A backup was saved to quotes_backup.json.")
    else:
        print("Cancelled.")

# edit
def edit_q(koots):
    view_quotes(koots)
    if not koots:
        return
    try:
        num = int(input("Enter Quote Number to Remove: "))
        if 1 <= num <= len(koots):
            edited = input("Edit Quote: ").strip()
            if edited:
                koots[num - 1]["quote"] = edited
                save_quotes(koots)
                print(f"Quote {num} updeted to: {edited}")
            else:
                print("Quote can't be Empty!")
        else:
            print("Invalid Quote Number!")
    except ValueError:
        print("Please enter a valid Number!")


# main entrace
def enter(): # - Add, Choose, Kill or View? (a/c/k/v)
    print("""
    ------------------------------
    ---- Wlcm To QOTD program ----
    ------------------------------
""")

# main
def main():
    while True:
        enter()
        choice = input("- Add, Pick, Edit, Remove, View or Kill? [a/p/e/rm/v/k] ").lower().strip()

        if choice == 'a':
            add_quote(koots)
        elif choice == 'p':
            ran_quote(koots)
        elif choice == 'v':
            view_quotes(koots)
        elif choice == 'e':
            edit_q(koots)
        elif choice == 'rm':
            remove_quotes(koots)
        elif choice == 'x':
            remove_all_quotes(koots)
        elif choice == 'k':
            print("GoodBye!!")
            break
        else: print("Inavlid Option!")

if __name__ == "__main__":
    main()