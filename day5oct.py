# error handling  +  OOP + Projects 
# error handling (try - except - else - finally)
# goal : handle runtime error smoothly 

def divide_numbers(a ,b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("error: division by zero is not allowed.")
    except TypeError:
        print("error: invalid input type. please enters number only.")
    else:
        print("result:", result)
    finally:
        print("division operation completed")
divide_numbers(10 , 3)
divide_numbers(34,6)
divide_numbers(36 ,0)
divide_numbers(20 , "hi")

# division by zero 
try:
    num1 = int(input("enter your number: "))
    num2 = int(input("enter your number: "))
    print(num1 / num2)
except ZeroDivisionError:
    print(f"error cannot divide by zero")

# invalid input (string insted of int) 
try:
    number = int(input("enter your number: "))
    print("square:", number ** 2)
except ValueError:
    print("please enter digits only")


# file not found 
try:
    with open("data.txt", "r") as f:
        print(f.read)
except FileNotFoundError:
    print("file not found")



2 #OOP Basics
class dog:
    def __init__(self , name , street , voice ):
        self.name = name
        self.street = street
        self.voice = voice
    def display(self):
        print(f"dog name is {self.name} , dog street is {self.street} , dog voice is {self.voice}")
    
dog1 = dog("tommy" , "side vali" , "bark")
dog1.display()


# exercise 
class contact:
    def __init__(self ,name , phone_number , email):
        self.name = name
        self.phone = phone_number
        self.email = email
    def __str__(self):
        return f"name: {self.name}, phone_number: {self.phone}, email: {self.email}"
class contactBook:
    def __init__(self):
        self.contacts = {}
    def add_contact(self ,name , phone_number ,email):
        new_contact = contact(name , phone_number , email)
        self.contacts[name] = new_contact
        print(f"contact '{name}' added succesfully.")
    def  update_contact(self , name , new_name=None ,new_phone_number=None , new_email=None):
        if name in self.contacts:
            if new_name:
                self.contacts[name].name = new_name
            if new_phone_number:
                self.contacts[name].phone = new_phone_number
            if new_email:
                self.contacts[name].email = new_email
            print(f"contact '{name}' updated successfully.")
        else:
            print(f"contact '{name}' not found.")
    def delete_contact(self , name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"contact '{name}' deleted succesfully.")
        else:
            print(f"contact '{name}' not found.")

    def display_contacts(self):
        if not self.contacts:
            print("contact list is empty.")
        else: 
            for contact in self.contacts.values():
                print(contact)

contact_Book = contactBook()
# add contacts 
contact_Book.add_contact("gunjan" , "76765666667" ,"gun7766@gmail.com")
contact_Book.add_contact("rahaul" , "8764554487567" , "rahul87@gmail.com")
# display contact 
print("\n all contacts:" )
contact_Book.display_contacts()

# update contact details
contact_Book.update_contact("gunjan" , new_phone_number="74874787478")

# display updated contacts 
print("\n updated contacts:")
contact_Book.display_contacts()

# delete contact 
contact_Book.delete_contact("rahaul")

# display contact after delete 
print("\n contacts after deletion:")
contact_Book.display_contacts()


# mini project - personal contact manager 

import json
import os
class contact:
    def __init__(self , name , phone_number , email):
        self.name = name
        self.phone_number = phone_number
        self.email = email
    def to_dict(self):
        return {
            "name" : self.name,
            "phone_number" : self.phone_number,
            "email" : self.email
        }
    @classmethod
    def from_dict(cls , contact_dict):
        return cls(
            contact_dict["name"],
            contact_dict["phone_number"],
            contact_dict["email"]
        )
    def __str__(self):
        return f"name: {self.name}, phone number: {self.phone_number}, email: {self.email}"
class contactManager:
    def __init__(self , file_name):
        self.file_name = file_name
        self.contacts = self.load_contacts()

    def load_contacts(self):
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r") as file:
                    contacts_dicts = json.load(file)
                    return [contact.from_dict(contact_dict) for contact_dict in contacts_dicts]
            except json.JSONDecodeError:
                print("error loading contacts. file may be corrupted.")
                return []
        else:
            return []
    def save_contacts(self):
        contacts__dicts = [contact.to_dict() for contact in self.contacts]
        with open(self.file_name , "w") as file:
            json.dump(contacts__dicts , file , indent=4)

    def  add_contact(self , name , phone_number , email):
        try:
            new_contact = contact(name , phone_number , email)
            self.contacts.append(new_contact)
            self.save_contacts()
            print(f"contact '{name}' added successfully.")
        except Exception as e:
            print(f"error adding contact: {str(e)}")
    def update_contact(self , name ,  new_name=None, new_phone_number=None , new_email=None):
        for contact in self.contacts:
            if contact.name == name:
                if new_name:
                    contact.name = new_name
                if new_phone_number:
                    contact.phone_number = new_phone_number
                if new_email:
                    contact.email = new_email
                self.save_contacts()
                print(f"contact '{name}' updated successfully.")
                return
        print(f"contact '{name}' not found.")
    def delete_contact(self , name):
        for contact in self.contacts:
            if contact.name == name:
                self.contacts.remove(contact)
                self.save_contacts()
                print(f"contact '{name}' deleted succesfully.")
                return
        print(f"contact '{name}' not found.")
    def display_contacts(self):
        if not self.contacts:
            print("contact list is empty.")
        else:
            for contact in self.contacts:
                print(contact)
def main():
    file_name = "contacts.json"
    contact_manager = contactManager(file_name)

    while True:
        print("\n--- persobnal contact manager ---")
        print("1. add contact")
        print("2. update contact")
        print("3. delete contact")
        print("4. display contacts")
        print("5. exit")

        choice = input("enter your choice (1 -5):")
        if choice == "1":
            name = input("enter name: ")
            phone_number = input("enter phone number: ")
            email = input("enter email: ")
            contact_manager.add_contact(name , phone_number ,email)

        elif choice == "2":
            name = input("enter the name of update contact: ")
            new_name = input("enter new name (leave blank to keep unchanged):  ")
            new_phone_number = input("enter new phone number (press enter to skip):  ")
            new_email = input("enter new email (press enter to skip):  ")
            contact_manager.update_contact(name , new_name or None , new_phone_number or None , new_email or None)
        elif choice == "3":
            name = input("enter the name of delete contact:  ")
            contact_manager.delete_contact(name)
        elif choice == "4":
            print("\n all contacts:  ")
            contact_manager.display_contacts()
        elif choice == "5":
            print("exiting contact manager. goodbye!")
            break
        else:
            print("invalid choice. please try again.")
        
if __name__ == "__main__":
    main()



    






