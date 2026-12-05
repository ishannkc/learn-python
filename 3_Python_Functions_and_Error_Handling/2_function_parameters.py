# shop_name = "The Coffee Shop"

# def show_welcome(): 
#   print(f"Welcome to {shop_name}")

# show_welcome()

# def greet(name, unread_messages):
#   print(f"Welcome, {name}! You have {unread_messages} new messages.")

# greet("Jenny", 15)


# Challenge: Write two functions with parameters
# Write each function underneath its instructions, then call it with the values given.

# 1. Write a function called add_numbers that prints the sum of the two numbers you pass in.
#    Call it a couple of times with different numbers.
#    Example output:
#    add_numbers(2, 3) prints 5
#    add_numbers(10, 45) prints 55


# 2. You've scrambled a word before: turn it into a list of letters, shuffle them, and
#    join them back together. Let's make that reusable. Write scramble(word) so it takes
#    any word and prints a scrambled version of it.
#    Example output:
#    scramble("python") might print nohtyp
import random

def add_numbers(a,b):
  print(f'Sum: {a+b}')

add_numbers(6,5)
add_numbers(6,10)

def scramble(word):
  splited_word = list(word)
  random.shuffle(splited_word)
  print(''.join(splited_word))

scramble('python')