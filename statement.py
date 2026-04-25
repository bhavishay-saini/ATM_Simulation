import utils

def show_statement():
    if len(utils.data["transactions"]) == 0:
        print("No transactions found")
    else:
        for t in utils.data["transactions"]:
            print(t)