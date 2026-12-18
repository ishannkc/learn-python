# Challenge: Display Park Search Results

# Write a show_results() function that: 
# - Takes the list of matches as an argument
# - Prints "No parks found." if the list of matches is empty
# - Loops over the matches and displays the name, state or states, and entrance fee of each matching park.

# Expected output, no matches:
# $ python search.py zzz
# No parks found.

# Expected output, 1 match: 
# $ python search.py yellow
# 1 park(s) found:
# Yellowstone - Wyoming, Montana, Idaho ($35)

# Expected output, multiple matches: 
# $ python search.py canyon
# 3 park(s) found:
# Bryce Canyon - Utah ($35)
# Canyonlands - Utah ($30)
# Grand Canyon - Arizona ($35)

# See hints.md if you get stuck!

import json
import sys



def load_parks():
  with open("parks.json", "r") as file:
    return json.load(file)

def find_matches(parks, search):
  matches = []
  for park in parks: 
    if search.lower() in park["name"].lower():
      matches.append(park)
  return matches

# write show_results(matches)

def show_results(matches):
  if not matches:
    print("No parks found.")
    return
  print(f"{len(matches)} park(s) found: ")
  for match in matches:
    states = ", ".join(match['states'])
    print(f"{match['name']} - {states} (${match['entrance_fee']})")

if len(sys.argv) < 2: 
  print("Usage: python search.py <search term>")
  sys.exit()

search = sys.argv[1]

parks = load_parks()

matches = find_matches(parks, search)
# replace this print statement with a call to show_results
show_results(matches)