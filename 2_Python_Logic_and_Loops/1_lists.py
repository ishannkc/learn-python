fruits = ["orange", "apple", "banana"]
ratings = [8, 9, 10]
prices = [3.99, 4.99, 5.99]
scores = [[2,3], [4,5,6], [77,88,99]]
mood = ["☀️", "❤️", "🌈"]

print(fruits)

# Challenge: Portfolio Data
# You need some data to populate your personal portfolio site.

# 1. Create a list called `skills` with 3 skills you have (or want to learn).
# 2. Create a list called `years` with how many years you've spent on each skill.
# 3. Create a list called `about_me` with at least 3 emojis that say something about your personality or hobbies. You can open the emoji picker to browse and insert emojis using these keyboard shortcuts:
#   Mac: Control+Command+Space
#   Windows: Windows+Period
# 4. Print all three lists.

skills = ['javascript', 'typescript', 'devops']
years = [1, 0.5 , 0.1]
about_me = ['😀', '🔨', '🤣']

print(skills)
print(years)
print(about_me)


playlist = ["Bohemian Rhapsody", "Hey Jude", "Dancing Queen"]

# print(playlist[0])
# print(playlist[1])
# print(playlist[2])

# print(playlist[-2])
# print(playlist[10])
# top_song = playlist[0]
# print(f"Now playing: {top_song}")

# Challenge: Build a Support Queue
# You're building a help desk feature that shows who's waiting
# in line for support.

# Use indexing to print a status display that looks like this:
#
#   Now helping: Ada
#   Next in line: Grace
#   Just added: Alan
#
# "Now helping" is the first person in line, "Next in line" is second, and "Just added" is the last person in the queue.

tickets = ["Ada", "Grace", "Linus", "Margaret", "Alan"]

print(f'Now Helping: {tickets[0]}')
print(f'Next in line: {tickets[1]}')
print(f'Just added: {tickets[4]}')