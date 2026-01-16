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
    transaction_dict = {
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
                if keys_list.index(field) == 4:
                    f.write("\n")
