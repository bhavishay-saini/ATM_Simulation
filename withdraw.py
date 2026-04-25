import utils

def withdraw():
    amt = int(input("Enter amount to withdraw: "))
    if amt <= utils.data["balance"]:
        utils.data["balance"] -= amt
        utils.data["transactions"].append(f"Withdrawn: {amt}")
        print("Withdrawal successful")
    else:
        print("Insufficient balance")