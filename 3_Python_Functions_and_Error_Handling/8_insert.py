tasks = ["do laundry", "call mom"]

tasks.insert(0, "pay rent")

todo = tasks.pop(2)
tasks.insert(0, todo)
print(tasks)