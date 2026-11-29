
# Challenge: Update the Excuse Generator to accept user input.

# Right now all the variables are hardcoded. Let's fix that.
# 1. Replace each variable's value with an input() prompt.
# 2. Print and test — make sure your output still looks like this:
#    "Sorry [Ted], I can't go to [the movies] — I have [345] [bees] to [crochet]
#     and honestly it's taking longer than expected."

name = input('What is your Name? ')
event = input('What is the event name? ')
number = input('Provide a number for the event: ')
noun = input('A noun: ')
verb = input('A verb: ')

excuse = f"Sorry {name}, I can't go to {event} — I have {number} {noun} to {verb} and honestly it's taking longer than expected."

print(excuse)