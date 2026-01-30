# TODO : Fix the bug about the last transaction in period_choice=3 scope, implemente "delete transaction" feature and refactor the code
from datetime import date, datetime, timedelta
import calendar
import uuid

transactions_list = []
with open("Transactions.txt", "r") as f:
    transactions = f.read()
    transaction = {}
    splited_transactions = transactions.split('\n')
    transactions_without_whitespaces = [
        element for element in splited_transactions if element.strip()]
    for element in transactions_without_whitespaces:
        if transactions_without_whitespaces.index(element) != 0:
            element_splited = element.split(':', 1)
            key = element_splited[0].strip()
            value = element_splited[1].strip()
            transaction[key] = value
            if key == "DESCRIPTION":
                transactions_list.append(transaction)
                transaction = {}
    # print(transactions_list)
option = int(input("Choose a number according to what you want to do: \n"
                   "1- Add a transaction \n"
                   "2- Display all transactions \n"
                   "3- Display a financial sum up \n"
                   "4- Sort transactions \n"
                   "5- Delete a transaction \n"
                   "6- Exit \n"
                   ))
if option == 1:
    transaction_type = input("Income or Expense ? ").lower()
    while transaction_type not in ["income", "expense"]:
        print("You must choose either Income or Expense")
        transaction_type = input("Income or Expense ?")
    transaction_amount = input(
        "Enter the amount. It must be a numeric value: ")
    transaction_category = input("Enter a cartegory: ")
    transaction_date = input("Enter today's date: ")
    transaction_description = input("Enter a description (optional): ")
    unique_id = uuid.uuid4()
    unique_id_string = str(unique_id)
    print(unique_id_string)
    transaction_dict = {
        "ID": unique_id_string,
        "TYPE": transaction_type,
        "AMOUNT": transaction_amount,
        "CATEGORY": transaction_category,
        "DATE": transaction_date,
        "DESCRIPTION": transaction_description
    }
    transactions_list.append(transaction_dict)
    with open("Transactions.txt", "w") as f:
        f.write("TRANSACTIONS LIST : ")
        f.write("\n")
        f.write("\n")
        for trans in transactions_list:
            keys_list = list(trans)
            for field in trans:
                if field == "AMOUNT" and "FCFA" not in trans["AMOUNT"]:
                    f.write(field + " " + ":" + " " +
                            trans[field] + " " + "FCFA" + "\n")
                else:
                    f.write(field + " " + ":" + " " + trans[field] + "\n")
                if keys_list.index(field) == 5:
                    f.write("\n")
if option == 2:
    sorted_transactions = sorted(
        transactions_list, key=lambda trans: datetime.strptime(trans["DATE"], "%d/%m/%Y"), reverse=True)
    print("TRANSACTIONS LIST : ")
    print()
    for trans in sorted_transactions:
        for field in trans:
            print(f"{field} : {trans[field]}")
        print()
if option == 3:
    total_income = 0
    total_expense = 0
    categories_dict = {}
    for trans in transactions_list:
        for field in trans:
            if field == "TYPE" and trans[field] == "income":
                amount = trans["AMOUNT"]
                splited_amount = amount.split(" ", 1)
                amount_without_FCFA = splited_amount[0]
                total_income = total_income + int(amount_without_FCFA)
            elif field == "TYPE" and trans[field] == "expense":
                expense = trans["AMOUNT"]
                splited_expense = expense.split(" ", 1)
                expense_without_FCFA = splited_expense[0]
                total_expense = total_expense + int(expense_without_FCFA)
        if trans["TYPE"] == "expense":
            category = trans["CATEGORY"]
            amount = trans["AMOUNT"]
            splited_amount = amount.split(" ", 1)
            amount_without_FCFA = splited_amount[0]
            if category not in categories_dict:
                categories_dict[category] = 0
            categories_dict[category] = categories_dict[category] + \
                int(amount_without_FCFA)
            print(categories_dict)

    balance = total_income - total_expense
    print(f"TOTAL OF INCOME : {total_income} FCFA")
    print(f"TOTAL OF EXPENSE : {total_expense} FCFA")
    print(f"BALANCE : {balance} FCFA")
    print(f"CATEGORIES : {list(categories_dict.keys())}")
    for i, (category, expense) in enumerate(categories_dict.items(), 1):
        print(f"{i}- TOTAL OF {category.upper()} EXPENSE : {expense} FCFA")
if option == 4:
    sort_value = int(input("Choose a number according to what you want to do: \n"
                           "1- Sort by transaction type \n"
                           "2- Sort by transaction category \n"
                           "3- Sort by transaction period \n"
                           "4- Exit \n"
                           ))
    if sort_value == 1:
        type_choice = input(
            "Type 'income' to sort by income transactions or 'expense' to sort by expense transactions: ").lower()
        if type_choice == "income":
            sorted_transactions = sorted(
                transactions_list, key=lambda trans: datetime.strptime(trans["DATE"], "%d/%m/%Y"), reverse=True)
            print("INCOME TRANSACTIONS LIST : ")
            print()
            for trans in sorted_transactions:
                if trans["TYPE"] == "income":
                    for field in trans:
                        print(f"{field} : {trans[field]}")
                    print()
        elif type_choice == "expense":
            sorted_transactions = sorted(
                transactions_list, key=lambda trans: datetime.strptime(trans["DATE"], "%d/%m/%Y"), reverse=True)
            print("EXPENSE TRANSACTIONS LIST : ")
            print()
            for trans in sorted_transactions:
                if trans["TYPE"] == "expense":
                    for field in trans:
                        print(f"{field} : {trans[field]}")
                    print()
    if sort_value == 2:
        category_choice = input("Enter the category you want to sort by : ")
        sorted_transactions = sorted(transactions_list, key=lambda trans: datetime.strptime(
            trans["DATE"], "%d/%m/%Y"), reverse=True)
        print(f"{category_choice.upper()} TRANSACTIONS LIST :")
        print()
        for trans in sorted_transactions:
            if trans["CATEGORY"].lower() == category_choice.lower():
                for field in trans:
                    print(f"{field} : {trans[field]}")
                print()
    if sort_value == 3:
        period_choice = int(input("Choose a number according to the period you want to sort by: \n"
                                  "1- Today \n"
                                  "2- This week \n"
                                  "3- This month \n"
                                  "4- Exit \n"
                                  ))
        if period_choice == 1:
            sorted_transactions = sorted(transactions_list, key=lambda trans: datetime.strptime(
                trans["DATE"], "%d/%m/%Y"), reverse=True)
            print(f"TODAY'S TRANSACTIONS : ")
            print()
            today_transactions = []
            for trans in sorted_transactions:
                if date.strptime(trans["DATE"], "%d/%m/%Y") == date.today():
                    for field in trans:
                        today_transactions.append(trans)
                        print(f"{field} : {trans[field]}")
                    print()
            if len(today_transactions) == 0:
                print("No transactions found for today")
                print()
        if period_choice == 2:
            today = date.today()
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            sorted_transactions = sorted(transactions_list, key=lambda trans: datetime.strptime(
                trans["DATE"], "%d/%m/%Y"), reverse=True)
            print(f"THIS WEEK TRANSACTIONS : ")
            print()
            week_transactions = []
            for trans in sorted_transactions:
                if start <= date.strptime(trans["DATE"], "%d/%m/%Y") <= end:
                    for field in trans:
                        week_transactions.append(trans)
                        print(f"{field} : {trans[field]}")
                    print()
            if len(week_transactions) == 0:
                print("No transactions found for this week")
                print()
        if period_choice == 3:
            today = date.today()
            start_month = today.replace(day=1)
            last_day = calendar.monthrange(today.year, today.month)[1]
            end_month = today.replace(day=last_day)
            sorted_transactions = sorted(transactions_list, key=lambda trans: datetime.strptime(
                trans["DATE"], "%d/%m/%Y"), reverse=True)
            print(f"THIS MONTH TRANSACTIONS : ")
            print()
            month_transactions = []
            for trans in sorted_transactions:
                if start_month <= date.strptime(trans["DATE"], "%d/%m/%Y") <= end_month:
                    for field in trans:
                        month_transactions.append(trans)
                        print(f"{field} : {trans[field]}")
                    print()
            if len(month_transactions) == 0:
                print("No transactions found for this month")
                print()
if option == 5:
    delete_transaction_type = input(
        "Enter the type of the transaction you want tou delete")
    delete_transaction_category = input(
        "Enter the category of the transaction you want tou delete")
    sorted_transactions = sorted(transactions_list, key=lambda trans: datetime.strptime(
        trans["DATE"], "%d/%m/%Y"), reverse=True)
    print(f"POTENTIAL TRANSACTIONS TO DELETE : ")
    print()
    potential_delete_transactions = []
    for trans in sorted_transactions:
        if trans["TYPE"] == delete_transaction_type and trans["CATEGORY"] == delete_transaction_category:
            for field in trans:
                potential_delete_transactions.append(trans)
                print(f"{field} : {trans[field]}")
            print()
    if len(potential_delete_transactions) == 0:
        print("No matching transaction found")
        print()
    else:
        print("Among these transactions which one do you want to delete ? ")
        delete_transaction_id = input("Enter his ID : ")
        for delete_trans in sorted_transactions:
            if delete_trans["ID"] == delete_transaction_id:
                for field in delete_trans:
                    print(f"{field} : {delete_trans[field]}")
                user_confirmation = input(
                    "Are you sure that you want to delete it ? Yes / No ").lower()
                if user_confirmation == "yes":
                    rest_transactions = [
                        trans for trans in sorted_transactions if trans["ID"] != delete_transaction_id]
                    with open("Transactions.txt", "w") as f:
                        f.write("TRANSACTIONS LIST : ")
                        f.write("\n")
                        f.write("\n")
                        for trans in rest_transactions:
                            keys_list = list(trans)
                            for field in trans:
                                if field == "AMOUNT" and "FCFA" not in trans["AMOUNT"]:
                                    f.write(field + " " + ":" + " " +
                                            trans[field] + " " + "FCFA" + "\n")
                                else:
                                    f.write(field + " " + ":" +
                                            " " + trans[field] + "\n")
                                if keys_list.index(field) == 5:
                                    f.write("\n")
                    print("Successfuly deleted")
