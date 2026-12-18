# Hints

## Check for matches

An empty list counts as False in an `if`, so the code inside only runs when
the list has something in it:

    volunteers = []

    if volunteers:
        print("Printing name tags...")

Nothing prints, because volunteers is empty.

## Write each match to results.txt

Open the file for writing, then loop. Inside the loop, pass each item to the
function that formats it, save what it returns to a variable, and pass that
variable to file.write():

    def format_tag(volunteer):
        return f"HELLO, my name is {volunteer['name']}\n    Job: {volunteer['job']}"

    volunteers = [
        {"name": "Rosa", "job": "Greeter"},
        {"name": "Ben", "job": "Ticket table"},
    ]

    with open("name_tags.txt", "w") as file:
        for volunteer in volunteers:
            tag = format_tag(volunteer)
            file.write(tag)
            file.write("\n\n")

\n means new line. The second \n in "\n\n" works like a blank print(): it
puts an empty line between tags. name_tags.txt now holds:

    HELLO, my name is Rosa
        Job: Greeter

    HELLO, my name is Ben
        Job: Ticket table

## Print a confirmation message

After the loop, len() counts how many items were written:

    print(f"Wrote {len(volunteers)} name tag(s) to name_tags.txt")
    # Wrote 2 name tag(s) to name_tags.txt