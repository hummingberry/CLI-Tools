#!/usr/bin/env python3
# NEW: the line above lets Linux run this file directly as a command.
#
# Quote of the Day (QOTD)
# Markers:  # NEW = added   # CHANGED = modified from your version

import argparse                      # NEW: reads command-line arguments
import json
import os
import random
import shutil                        # CHANGED: moved to the top with the other imports
from datetime import date            # NEW: used for the quote of the day

# NEW: paths are built from the script's real location, not the current folder.
# realpath (not abspath) also follows symlinks, so it still works when you
# run the script through a command like `qotd`.
BASE_DIR = os.path.dirname(os.path.realpath(__file__))
FILENAME = os.path.join(BASE_DIR, "quotes.json")            # CHANGED
BACKUP = os.path.join(BASE_DIR, "quotes_backup.json")       # NEW
CORRUPT = os.path.join(BASE_DIR, "quotes_corrupt.json")     # NEW


# CHANGED: loading is now a function, with protection against a bad file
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
    with open(FILENAME, "w", encoding="utf-8") as f:       # CHANGED: utf-8 + readable file
        json.dump(quotes, f, ensure_ascii=False, indent=2)


# add
# CHANGED: quote can now be passed in (for the CLI); if not, it asks you like before
def add_quote(quotes, quote=None):
    if quote is None:
        quote = input("Enter New Quote: ")
    quote = quote.strip()

    if quote:
        quotes.append({"quote": quote})
        save_quotes(quotes)
        print(f"Quote \"{quote}\" is Added")
    else:
        print("Quote cannot be Empty!")


# randomizer
def ran_quote(quotes):
    if not quotes:
        print("QOTD is Empty!")
        return
    quote = random.choice(quotes)
    print(f"Random quote: {quote['quote']}")                # CHANGED: no extra period
    return quote


# NEW: same quote all day, a different one tomorrow
def daily_quote(quotes):
    if not quotes:
        print("QOTD is Empty!")
        return
    rng = random.Random(date.today().isoformat())  # own generator, seeded with e.g. "2026-11-30"
    quote = rng.choice(quotes)
    print(f"Quote of the day: {quote['quote']}")
    return quote


# view
def view_quotes(quotes):
    if not quotes:
        print("QOTD is Empty!")
        return
    print("Your Quotes: ")
    for i, q in enumerate(quotes, start=1):
        print(f"{i}- {q['quote']}")                          # CHANGED: indentation fixed


# removing
# CHANGED: num and yes can be passed in (for the CLI)
def remove_quotes(quotes, num=None, yes=False):
    if not quotes:
        print("QOTD is Empty!")
        return
    if num is None:                      # interactive mode: show list and ask
        view_quotes(quotes)
        try:
            num = int(input("Enter Quote Number to Remove: "))
        except ValueError:
            print("Please enter a valid Number!")
            return
    if 1 <= num <= len(quotes):
        if yes:
            confirm = 'y'
        else:
            confirm = input(f"Remove \"{quotes[num-1]['quote']}\"? (y/n): ").lower().strip()
        if confirm == 'y':
            removed = quotes.pop(num - 1)
            save_quotes(quotes)
            print(f"Removed: {removed['quote']}")
        else:
            print("Cancelled")
    else:
        print("Invalid Quote Number!")


# remove all
# CHANGED: yes=True skips the question (for the CLI --yes flag)
def remove_all_quotes(quotes, yes=False):
    if not quotes:
        print("QOTD is Empty!")
        return
    if yes:
        confirm = 'y'
    else:
        confirm = input(f"This will delete all {len(quotes)} quotes. Type 'y' to confirm: ").lower().strip()
    if confirm == 'y':
        if os.path.exists(FILENAME):
            shutil.copy(FILENAME, BACKUP)                    # CHANGED: uses BACKUP path
        quotes.clear()
        save_quotes(quotes)
        print("All quotes deleted. A backup was saved to quotes_backup.json.")
    else:
        print("Cancelled.")


# edit
# CHANGED: num and new_text can be passed in (for the CLI)
def edit_q(quotes, num=None, new_text=None):
    if not quotes:
        print("QOTD is Empty!")
        return
    if num is None:
        view_quotes(quotes)
        try:
            num = int(input("Enter Quote Number to Edit: "))    # CHANGED: said "Remove" before
        except ValueError:
            print("Please enter a valid Number!")
            return
    if 1 <= num <= len(quotes):
        if new_text is None:
            new_text = input("Edit Quote: ")
        new_text = new_text.strip()
        if new_text:
            quotes[num - 1]["quote"] = new_text
            save_quotes(quotes)
            print(f"Quote {num} updated to: {new_text}")     # CHANGED: typo fixed
        else:
            print("Quote can't be Empty!")
    else:
        print("Invalid Quote Number!")


# main entrance
def enter():
    print("""
    ------------------------------
    --- Welcome To QOTD program ---
    ------------------------------
""")


# CHANGED: your old main() loop, now named menu() and receiving the quotes list
def menu(quotes):
    while True:
        enter()
        choice = input(
            "- Add, Pick, Today, Edit, Remove, View, Wipe or Quit? [a/p/t/e/rm/v/x/q] "
        ).lower().strip()

        if choice == 'a':
            add_quote(quotes)
        elif choice == 'p':
            ran_quote(quotes)
        elif choice == 't':                                  # NEW
            daily_quote(quotes)
        elif choice == 'v':
            view_quotes(quotes)
        elif choice == 'e':
            edit_q(quotes)
        elif choice == 'rm':
            remove_quotes(quotes)
        elif choice == 'x':
            remove_all_quotes(quotes)
        elif choice == 'q':                                  # CHANGED: was 'k' (Kill)
            print("GoodBye!!")
            break
        else:
            print("Invalid Option!")


# NEW: describes the commands the tool understands
def build_parser():
    parser = argparse.ArgumentParser(
        prog="qotd",
        description="Quote of the Day. Run with no command for the menu.",
    )
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("add", help="add a quote")
    p.add_argument("text", nargs="+", help="the quote text")

    sub.add_parser("today", help="show today's quote")
    sub.add_parser("pick", help="show a random quote")
    sub.add_parser("list", help="list all quotes")

    p = sub.add_parser("edit", help="edit a quote by number")
    p.add_argument("number", type=int)
    p.add_argument("text", nargs="+", help="the new quote text")

    p = sub.add_parser("remove", help="remove a quote by number")
    p.add_argument("number", type=int)
    p.add_argument("--yes", action="store_true", help="skip the confirmation")

    p = sub.add_parser("wipe", help="delete ALL quotes (backup is kept)")
    p.add_argument("--yes", action="store_true", help="skip the confirmation")

    return parser


# CHANGED: main now decides between menu mode and command mode
def main():
    args = build_parser().parse_args()
    quotes = load_quotes()          # CHANGED: no more global list; it lives here

    if args.command is None:
        menu(quotes)                # no command given -> your original menu
    elif args.command == "add":
        add_quote(quotes, " ".join(args.text))
    elif args.command == "today":
        daily_quote(quotes)
    elif args.command == "pick":
        ran_quote(quotes)
    elif args.command == "list":
        view_quotes(quotes)
    elif args.command == "edit":
        edit_q(quotes, args.number, " ".join(args.text))
    elif args.command == "remove":
        remove_quotes(quotes, args.number, args.yes)
    elif args.command == "wipe":
        remove_all_quotes(quotes, args.yes)


if __name__ == "__main__":
    main()
