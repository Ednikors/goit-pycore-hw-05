from contact import add_contact, update_contact, get_all_contacts, get_one_contact, delete_contact
from decorators import input_error

@input_error
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(update_contact(args, contacts))
        elif command == "all": 
            print(get_all_contacts(contacts))
        elif command == "phone":
            print(get_one_contact(args, contacts))
        elif command == "delete":
            print(delete_contact(args[0], contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()