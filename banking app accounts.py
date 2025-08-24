# banking_app/accounts.py


# Storage for balances {customer_id: balance}
balances = {}

def deposit(customer_id, amount):
    if customer_id not in balances:
        balances[customer_id] = 0
    balances[customer_id] += amount
    print(f"\nDeposited {amount}. New Balance: {balances[customer_id]}")
    return balances[customer_id]

def withdraw(customer_id, amount):
    if customer_id not in balances:
        balances[customer_id] = 0

    if amount > balances[customer_id]:
        print("\nInsufficient funds.")
        return balances[customer_id]
    else:
        balances[customer_id] -= amount
        print(f"\nWithdrew {amount}. Remaining Balance: {balances[customer_id]}")
        return balances[customer_id]

def check_balance(customer_id):
    return balances.get(customer_id, 0)

