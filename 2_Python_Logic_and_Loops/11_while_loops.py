# count = 1

# while count <= 5: 
#   if count == 3: 
#     break
#   print(count)
#   count += 1

# TOTAL_LAPS = 10
# lap = 1

# while lap <= TOTAL_LAPS: 
#   print(f"Lap: {lap}")
#   lap += 1

# Challenge: Boarding Passes
# You're building an airport app that prints a boarding pass for each
# passenger on a group booking.
# Write a while loop that prints one line per passenger, like this:
# "Printing boarding pass 1 of 5..."
# "Printing boarding pass 2 of 5..."
# ...and so on until the last passenger.

PASSENGERS = 5
passenger_num = 1

while passenger_num <= 5:
    if passenger_num == 6:
        break
    print(f'Printing boarding pass {passenger_num} of {PASSENGERS}...')
    passenger_num += 1


# BINGO!
bingo_numbers = ["B-7", "I-22", "N-33", "G-51", "O-68", "B-3", "I-19", "O-72"]
already_called = ["B-7", "I-22", "G-51"]

# print("B-7" in already_called)
# print("O-68" in already_called)

# import random

# pick = random.choice(bingo_numbers)

# while pick in already_called:
#   pick = random.choice(bingo_numbers)

# print(f"Next call: {pick}")
# already_called.append(pick)
# print(already_called)

# Challenge: Raffle Drawing
# Build a feature that manages a charity raffle. The program picks a random winner but
# makes sure nobody wins twice. If the random winner has already won a prize, keep 
# drawing a random winner until you land on someone new.
# 1. Draw a random name from entrants.
# 2. If that name is already in winners, keep drawing until you get one
#    that isn't.
# 3. Add the new winner to winners and print: "Winner: <name>"

entrants = ["Amara", "Diego", "Priya", "Leo", "Sofia", "Kwame"]
winners = ["Diego", "Sofia"]

import random

pick = random.choice(entrants)

while pick in winners: # in keyword checks if an item already exists, if in pick an item is chosen and it already exists in the winners list, it executes the condition
    pick = random.choice(entrants)

print(f"Winner: {pick}")

winners.append(pick)
print(winners)