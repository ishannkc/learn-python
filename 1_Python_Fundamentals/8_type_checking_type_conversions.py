# cost = float("300")
# service_charge = "30"
# # print(cost + service_charge)

# print(type(cost))
# print(cost)

# budget = float(input("What is your budget for the project? "))
# print(budget)
# print(type(budget))

# print(budget + 100)

# Challenge: Build a simple paycheck calculator.
# 1. Instead of hard coded values, prompt the user for their hourly_rate and hours_worked. 
# 2. Convert hourly_rate to a float and hours_worked to an integer.
# 3. Type check both variables.
# 4. Multiply them together and print the total pay.

hourly_rate = float(input("What is your hourly rate? "))
hours_worked = int(input("How many hours did you work? "))

print(hourly_rate * hours_worked)
print(type(hourly_rate))
print(type(hours_worked))
