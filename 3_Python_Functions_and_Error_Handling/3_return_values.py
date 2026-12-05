# import math

# def slices_needed(guests):
#   return guests * 2

# def pizzas_needed(slices):
#   return math.ceil(slices / 8)

# slices = slices_needed(10)
# pizzas = pizzas_needed(slices)

# print(pizzas)




# Challenge: Returning functions 
# For each function, save the result to a variable, then use the result to print an f string.

# 1. Write room_area(length, width) that returns the area of a room. Get the area of a
#    12 by 10 room.
#    Example output:
#    The room is 120 square feet.

# 2. Write add_tax(price) that returns a price with 8% tax added (multiply by 1.08). Get
#    the total for a $50 item.
#    Example output:
#    With tax, that comes to $54.0.

# 3. Write full_name(first, last) that returns a first and last name joined with a space.
#    Use it to build a name, then print a greeting with it.
#    Example output:
#    Welcome, Mike Reed!

def room_area(length, width):
  area = length * width
  return area

def add_tax(price):
  tax = 1.08
  return tax * price

def full_name(first, last):
  return ' '.join([first,last])


area = room_area(12,10)
print(f'The room is {area} square feet')

total = add_tax(50)
print(f'With tax, that comes to ${total}')

full_name = full_name('Mike' ,'Reed')
print(f'Welcome, {full_name}')