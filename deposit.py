import utils

def deposit():
    amt = int(input("Enter amount to deposit: "))
    utils.data["balance"] += amt
    utils.data["transactions"].append(f"Deposited: {amt}")
    print(f"Amount added. New balance: {utils.data['balance']}")