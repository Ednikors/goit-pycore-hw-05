from decorators import input_error

@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error
def update_contact(args, contacts):
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return "Contact not found."

@input_error  
def get_all_contacts(contacts):
    if contacts:
        list = []
        for name, phone in contacts.items():
            list.append(f"{name}: {phone}")
        return "\n".join(list)
    else:
        return "No contacts found."
    
@input_error
def get_one_contact(args, contacts):
    if args[0] in contacts:
        return contacts.get(args[0])
    else:
        return "Contact not found."
    
@input_error
def delete_contact(args, contacts):
    name = args
    if name not in contacts:
        return "Contact not found."
    else:
        del contacts[name]
        return "Contact deleted."