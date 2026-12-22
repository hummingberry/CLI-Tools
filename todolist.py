        ### ToDo List v2.0 ###
    ## blueprint/psuedocode
# [1] json write and read
# [2] add task 
# [3] view tasks
# [4] edit/delete tasks
# [5] mark tasks as done
# [6] completion log
# [end] main thingy

# [1] json write and read
import json
import os   
FILENAME = "tasks.json"

if os.path.exists(FILENAME):
    with open(FILENAME, "r") as f:
        koots = json.load(f)
else:
    koots = []  # starts empty on the very first run

def json_read()