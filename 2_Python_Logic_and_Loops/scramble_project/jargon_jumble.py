# Challenge: Scramble a Word
# 1. Create a game file named `jargon_jumble.py`
# 2. Create a list of at least 3 words and save to a variable called `words`
# 3. Use random.choice() to pick a word from the list
# 4. Use list(), random.shuffle(), and "".join() to scramble the word
# 5. Print the scrambled word

import random
words = ['hello', 'hi', 'bye']

random_word = random.choice(words)
listEl = list(random_word)
random.shuffle(listEl)
print(''.join(listEl))



