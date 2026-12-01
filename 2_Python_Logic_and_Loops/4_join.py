result = "".join(["c", "a", "t"])
# print(result)

# Challenge: Four Joiners

# 1. Join ["mysite.com", "products", "sale"] with "/" to build a URL path
# 2. Join ["2026", "05", "29"] with "-" to format a date
# 3. Join ["hip", "hip", "hooray"] with " " for the crowd
# 4. Join `letters` into a single word with no separator.

letters = ["p", "y", "t", "h", "o", "n"]

print('/'.join(["mysite.com", "products", "sale"]))
print('-'.join(["2026", "05", "29"]))
print(' '.join(["hip", "hip", "hooray"]))

print(''.join(letters))