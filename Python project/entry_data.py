from datetime import datetime

DATE_FORMAT = "%d-%m-%Y"

def get_date(prompt, allow_default=False):
    while True:
        date_str = input(prompt)
        if allow_default and date_str == "":
            return datetime.today().strftime(DATE_FORMAT)

        try:
            valid_date = datetime.strptime(date_str, DATE_FORMAT)
            return valid_date.strftime(DATE_FORMAT)
        except ValueError:
            print("Invalid date format! Use dd-mm-yyyy")

def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                raise ValueError
            return amount
        except ValueError:
            print("Invalid amount!")

def get_category():
    while True:
        category = input("Enter category (Income/Expense): ").capitalize()
        if category in ["Income", "Expense"]:
            return category
        print("Invalid category!")

def get_description():
    return input("Enter description: ")