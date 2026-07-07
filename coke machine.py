#A machine sells bottles of Coke for 50 cents and only accepts coins in these denominations: 25 cents, 10 cents, and 5 cents

PRICE = 50

QUARTER = 25
DIME = 10
NICKEL = 5

def main():
    total = 0
    
    while total < PRICE:
        amount_due = PRICE - total
        coin = int(input(f"Amount due: {amount_due} cents\nInsert coin: "))
        
        if coin == QUARTER or coin == DIME or coin == NICKEL:
            total += coin
        else:
            print("That coin isn't accepted. Try again.")
            
    change = total - PRICE
    print(f"Change owed: {change} cents")

main()