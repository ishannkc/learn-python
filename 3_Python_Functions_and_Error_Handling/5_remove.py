contacts = ["Freda", "Homer", "Chance"]

def remove_contacts(contacts, name):
  for contact in contacts:
    if contact == name:
      contacts.remove(contact)
      print(f"Removed {name}.")
      return
  print(f"{name} isn't in your contacts.")

remove_contacts(contacts, "Elisa")