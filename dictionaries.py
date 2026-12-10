
# total_revenue=sum(transaction["amount"] for transaction in transactions if transaction.get("type")=="revenue" )
# total_expenses=sum(transaction["amount"] for transaction in transactions if transaction.get("type") =="expense")

# profit=total_revenue-total_expenses

# print(total_revenue, total_expenses)

# print(f"The profit is  {profit}")


from datetime import datetime
from pathlib import Path

import json

#locate the folder containing the python script, so the data folder isn't dependent on where you launch VS code
#__file__ path to the Python file currently running
#resolve creates an absolute path from a drive/root directory
#.parent gets the directory containing the file itself
#/"data"- adds a folder named data to that directory

DATA_DIR=Path(__file__).resolve().parent/"data"
#creates the folder (in that directory) if it doesn't exist
DATA_DIR.mkdir(exist_ok=True)

#Match company names and aliases to their JSON files
COMPANY_FILES={
    "company1":"company1.json",
    "company 1":"company1.json",
    "1":"company1.json",
    "company 2": "company2.json",
    "company2": "company2.json",
    "2": "company2.json",
    "company 3": "company3.json",
    "company3": "company3.json",
    "3": "company3.json",

}


def save_company_transactions(company_name):
    #path in which this function will save the files
    file_path=DATA_DIR/COMPANY_FILES[company_name]

    with open(file_path,"w",encoding="utf-8")as file:
        json.dump(companies[company_name],file,indent=4)




company1 = [
    {"date": "2026-02-27", "description": "Client A",
        "amount": 100000, "type": "revenue"},
    {"description": "Client A", "amount": 100000, "type": "expense"},
    {"date": "2026-01-13", "description": "Rent",
        "amount": 30000, "type": "expenseses"},
    {"date": "2026-05-21", "description": "Client B",
        "amount": 75000, "type": "revenue"},
    {"date": "2026-05-06", "description": " ",
        "amount": 12000, "type": "expense"},
    {"date": "19/4/2026", "description": "Parking fees",
        "amount": 4800, "type": "expense"},
    {"date": "2026-09-23",  "amount": 12000, "type": "expense"},
]

company2 = [
    {"date": "2026-04-25", "description": "Client X retainer",
        "amount": 125000, "type": "revenue"},
    {"date": "2026-03-13", "description": "Software subscriptions",
        "amount": 18500, "type": "expense"},
    {"date": "2026-02-22", "description": "Consulting fees",
        "amount": 90000, "type": "revenue"},
    {"date": "2026-02-14", "description": "Internet & utilities",
        "amount": "nine hundred", "type": "expense"},
    {"date": "2026-08-05", "description": "Office supplies",
        "amount": -6200, "type": "expense"},
    {"date": "17-01-2026", "description": "Project milestone payout",
        "amount": 60000, "type": "revenue"},
    {"date": 20260120, "description": "Electricity",
        "amount": 18000, "type": "expense"},
]

company3=[]

company4 = [
    {
        "date": "2026-12-01",
        "description": "Office rent",
        "amount": 25000.0,
        "type": "expense"
    },
    {
        "date": "2026-12-02",
        "description": "Client payment",
        "amount": 80000.0,
        "type": "revenue"
    }
]

with open ("test_transactions.json","w")as file:
    json.dump(company4,file,indent=4)

companies = {
    "company 1": company1,
    "company 2": company2,
    "company1": company1,
    "company2": company2,
    "company3": company3,
    "company 3": company3,
    "1": company1,
    "2": company2,
    "3":company3
}

def get_valid_date():
    #Keep asking until a valid date is entered
    while True:
        date_str=input("Input the date").strip()
        try:
            parsed=datetime.strptime(date_str, "%Y-%m-%d")
            if parsed.strftime("%Y-%m-%d")==date_str:
                return date_str
            else:
                print("Please use the correct format [YYYY-MM-DD]")
        except ValueError:
            print("Invalid date. Please use format YYYY-MM-DD")

def get_valid_description():
    while True:
        desc=input("Input the description: ").strip()
        if desc:
            return desc
        print("Description cant be empty.")
def get_valid_amount():
    while True:
        amount_str=input("Please input the amount: ").strip()
        try:
            #convert string to float
            amount=float(amount_str)
            if amount>0:
                return amount
            else:
                print("Amount must be greater than zero.")
        except ValueError:
            print("Amount must be a number")

def get_valid_type():
    while True:
        t=input("Input the type (revenue/expense):").strip().lower()
        if t in ("revenue","expense"):
            return t
        print("Type must be either 'revenue' or 'expense'")






def validate_transaction(transactions):
    transaction_keys = ["date", "description", "amount", "type"]
    errors=[]

#enumerate is used to count items
    for i, t in enumerate (transactions,start=1):
        desc=t.get("description",f"Transaction #{i} (No description)")
        #missing keys resets to false to allow for check of the next transaction
        has_missing_keys=False

        #Check for missing keys
        for key in transaction_keys:
            if key not in t:
                errors.append(f"-Missing '{key}' in: {desc}")
                has_missing_keys=True

        #Skips further checks on this transaction if KEY is missing
        if has_missing_keys:
            continue

        if not isinstance(t["description"],str)or not t["description"].strip():
            errors.append(
                f"-Invalid or empty description in transaction #{i}."
            )

        if "date" in t:
            if type(t["date"])!=str:
                errors.append(
                    f"-Invalid date '{t['date']}' in '{desc}'.Date must be text in 'YYYY-MM-DD' format."
                )
            else:
                try:
                    
                    parsed_date=datetime.strptime(t["date"], "%Y-%m-%d")
                    #Checking that the date format is strict with zero padding
                    if parsed_date.strftime("%Y-%m-%d")!=t['date']:
                        errors.append(
                            f"Invalid date '{t['date']}' in '{desc}'."
                            "Expected format 'YYYY-MM-DD'."
                        )
                except ValueError:
                    errors.append(f"-Invalid date '{t['date']}' in '{desc}'. Expected format 'YYYY-MM-DD'.")

        if "type" in t:
            if t["type"] not in ("expense","revenue"):
                errors.append(
                    f"-Invalid type '{t['type']}' in '{desc}'. Expected either 'expense' or 'revenue' ."
                )
        if "amount" in t:
            if type(t["amount"]) not in (int,float):
                errors.append(
                    f"-Invalid amount '{t['amount']}' in '{desc}'. Amount must be numeric."
                )
            elif t["amount"]<=0:
                errors.append(
                    f"-Invalid amount '{t['amount']}' in '{desc}'. Amount must be greater than zero."
                )
    if len(errors)>0:
        print("\nValidation failed - Please fix the following issues:")
        for err in errors:
            print(err)
        return False
    return True


    #     for key in transaction_keys:
    #         if key not in t:
    #             print(
    #                 f"The following required item '{key}' in is not among the transaction attributes!")
    #             return False


    #     # Checking to ensure the strict YYYY-MM-DD format is followed
    #     is_strict_format = False
    #     parsed_date = None

    #     # if not is_strict_format:
    #     #     print(f"Error: Invalid date format '{t['date']}' in '{t['description']}'. Expected format 'YYYY-MM-DD'")
    #     #     return False

    #     # if not isinstance(t["date"],str):
    #     #     print("Error: Transaction date must be a string.")
    #     #     return False

    #     # parsed_date=None
    #     try:
    #         parsed_date = datetime.strptime(t["date"], "%Y-%m-%d")
    #         is_strict_format = True
    #     except ValueError:
    #         for fmt in alt_formats:
    #             try:
    #                 parsed_date = datetime.strptime(t["date"], fmt)
    #                 break
    #             except ValueError:
    #                 continue

    #     if parsed_date is None:
    #         print(f"Error: Unrecognized date format in '{t['description']}")
    #         return False

    #     transaction_period = parsed_date.strftime("%Y-%m")

    #     # Reject the non-standard format
    #     ##############

    #     if t['type'] not in ('expense', 'revenue'):
    #         print(
    #             f"Error: Invalid type '{t['type']}' in transaction '{t['description']}'")
    #         return False
    #     # How it works- isinstance(object, type)
    #     if not isinstance(t['amount'], (int, float)) or (isinstance(t['amount'], bool)):
    #         print(
    #             f"The transaction value '{t['amount']}'. Amount must be numeric.")
    #         return False
    #     if t['amount'] < 0:
    #         print(f"The amount '{t['amount']}' must be positive")
    #         return False

    # return True


def transactions_by_month(company, month):
    results = []
    for transaction in company:
        # if "date" not in transaction:
        #     print(f"Error:Transaction '{transaction.get('description','Unknown')}' is missing the date field")
        #     return False

        if transaction['date'][:7] == month:
            results.append(transaction)

        # for fmt in alt_formats:
        #     try:
        #         parsed=datetime.strptime(transaction["date"],fmt)
        #         if parsed.strftime("%Y-%m")==month:
        #             results.append(transaction)
        #         break
        #     except ValueError:
        #         continue

        # if transaction ["date"][:7]==month  :
        #     # print(f"Date: {transaction['date']} Description: {transaction['description']} Amount: {transaction['amount']} Type: {transaction['type']}")
        #     results.append(transaction)
        #     # If standard prefix didn't match, check alternative date formats
        # for fmt in all_formats:
        #     try:
        #         parsed=datetime.strptime(transaction["date"],fmt)
        #         if parsed.strftime("%Y-%m")==month:
        #             results.append(transaction)
        #             break
        #     except ValueError:
        #         continue
    return results


def analyze_transactions(transactions):
    total_revenue = 0
    total_expenses = 0

    for transaction in transactions:

        if transaction['type'] == "revenue":
            total_revenue = total_revenue + transaction["amount"]

        elif transaction['type'] == "expense":
            total_expenses = total_expenses+transaction["amount"]
        else:
            print(f"Transaction type '{transaction['type']}' is invalid!")
            # exit()
            return False

    profit = total_revenue-total_expenses

    if total_revenue != 0:
        profit_margin = (profit/total_revenue)*100
    else:
        profit_margin = "Undefined"

    # print(f"Revenue: {total_revenue} \nExpenses: {total_expenses} \nProfit: {profit} \n Profit margin: {profit_margin}")
    return {"revenue": total_revenue,
            "expenses": total_expenses,
            "profit": profit,
            "profit margin": profit_margin,
            }


print("Enter new transactions (leave company name empty to stop): \n")

#Input functionality
while True:
    company=input("Input company name: ").strip().lower()
    if not company:
        break

    if company not in companies:
        print("Company doesn't exist! Try again. \n")
        continue

    date=get_valid_date()
    description=get_valid_description()
    amount=get_valid_amount()
    trans_type=get_valid_type()

    # #Convert amount to number if possible
    # try:
    #     amount=float(amount)
    # except ValueError:
    #     pass #Leave as string so the validator can catch it later


    details={
        "date":date,
        "description":description,
        "amount":amount,
        #using "trans_type" rather than "type"
        "type":trans_type
    }


    #append to the correct list (i.e based on company name)


    if validate_transaction([details]):
        companies[company].append(details)
        #Using JSON to save the company details to the "data" folder
        save_company_transactions(company)
        print("Transaction added successfully!! \n")
    else:
        print("Transaction not added. Please correct the errors.\n")

    # if validate_transaction([details]):
    #     companies[company].append(details)
    #     print("Transaction added successfully \n")
    # else:
    #     print("Transaction not added. Please correct the errors. \n")






user_choice = input("Please input the company name:").strip().lower()
period = input("Input the period (YYYY-MM):").strip().lower()

comp = companies.get(user_choice)


if comp is not None:
    # Validate dataset FIRST i.e perform validation before looping through dates
    if validate_transaction(comp):
        # Only filter after validation proves all keys exist
        filtered_transactions = transactions_by_month(comp, period)
        # checks whether the 'filtered_transactions' list is empty.(works the same as if 'len(filtered_transactios)==0:'. An empty list evaluates to false)
        if not filtered_transactions:
            print(f"No transactions to be shown within period {period}")
        else:
            for individual_transaction in filtered_transactions:
                print(
                    f"{individual_transaction['date']} | {individual_transaction['description']} | {individual_transaction['amount']:,.2f} | {individual_transaction['type']}")
            analysis = analyze_transactions(filtered_transactions)
            if analysis is not False:
                if analysis['profit margin'] == "Undefined":
                    margin_text = "Undefined"
                else:
                    margin_text = f"{analysis['profit margin']:.2f}%"
                print(
                    f"Financial Report\n {user_choice} - {period} \n Revenue \t {analysis['revenue']:,.2f}\n Expenses\t {analysis['expenses']:,.2f} \n Net Profit \t {analysis['profit']:,.2f}\n Profit Margin\t {margin_text}")
            else:
                print("Aborting transaction...")

else:
    print("Company selected doesn't exist!")













# if user_choice=="1" or user_choice=="company1":
#     comp=company1
# elif user_choice=="2" or user_choice=="company2":
#     comp=company2
# else:
#     comp=None
#     print("Company selected doesn't exist!")

    # for item in filtered_transactions:
    # if item['type']!='revenue' and item['type'] !='expense':
    #     print(f"Error: Transaction '{item['description']}' has an invalid type: '{item['type']}'")
    #     break
    # else:

    # print(filtered_transactions)


# for company in companies:
#     analysis=analyze_transactions(company)

    # print(f"Company analysis: {analysis1}")
    # print(f"Company analysis: \nDate: {analysis['date']} \nRevenue: {analysis['revenue']} \nExpense: {analysis['expense']} \nProfit: {analysis['profit']} \nProfit Margin: {analysis['profit margin']:.2f} % ")
    # print(company)
    # for transaction in company:
    #     #  print(transaction['date'])
    #      mmyy_str=transaction['date']
    #      mmyy=mmyy_str[5:7]
    #      print(mmyy)
