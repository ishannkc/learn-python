# Hints

## Make the detail Boolean

`sys.argv` is a list, so `in` can check whether "detail" is one of the
words the user typed. `in` gives back True or False, so you can save the
result straight to a variable:

    toppings = ["cheese", "mushrooms", "olives"]
    has_olives = "olives" in toppings
    print(has_olives)  # True

## Add detail mode to show_results()

Inside the loop, use an if/else on `detail` to pick which version to print.
format_detail() returns the details as a string, so print what it returns.
Print a blank line before each park to space them out.

## Pass detail to show_results()

show_results() now takes two arguments. Update the call at the bottom of
search.py to pass `detail` too.