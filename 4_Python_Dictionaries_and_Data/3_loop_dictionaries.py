# Challenge: Go for Run
# A dictionary stores how many miles you ran each day:

run_log = {
    "monday": 2,
    "tuesday": 4,
    "wednesday": 5,
    "thursday": 4,
    "friday": 0,
}

# 1. Loop over the dictionary and print a log:

for key,value in run_log.items():
  print(f"On {key.title()} I ran {value} miles")


# Expected output:
# On Monday I ran 2 miles.
# On Tuesday I ran 4 miles.
# On Wednesday I ran 5 miles.
# On Thursday I ran 4 miles.
# On Friday I ran 0 miles.
print()
print()
print()
# 2. Loop over the dictionary again and print the total miles for the week.

running_total = 0

for key,value in run_log.items():
  running_total += value

print(f"Total miles this week: {running_total}")

#    Hint 1: Initialize a variable to hold a running total. As you loop over the dictionary, add each value to the running total.

# Expected output:
# Total miles this week: 15

