# Challenge: Browse by State

# Write the filter_by_state() function so it:
# - Returns a list of every park whose `states` list contains that state name
# - Lowercases both state names before comparing them
#
# It's common to lowercase both terms before comparing to make a
# search case-insensitive, so the user can type "utah", "Utah", and "UTAH" and still get results. 

# You can't lowercase a whole list at once, so lowercase each state name as you
# loop over it.

# Expected output:
# $ python browse.py utah
# 5 park(s) found:
# Arches - Utah ($30)
# Bryce Canyon - Utah ($35)
# Canyonlands - Utah ($30)
# Capitol Reef - Utah ($20)
# Zion - Utah ($35)

import sys
from parkfinder import load_parks, show_results

def filter_by_state(parks, state):
    # make a new list to hold matches
    # loop through each park
        # for each park, if the park's state matches the passed in state, append to new list
    # return the new list when finished looping
    matches = []
    for park in parks:
        for park_state in park['states']:
            if park_state.lower() == state.lower():
                matches.append(park)
    return matches

if len(sys.argv) < 2:
    print("Usage: python browse.py <state>")
    sys.exit()

state = sys.argv[1]

parks = load_parks()
matches = filter_by_state(parks, state)
show_results(matches, False)