

print("Welcome to our restaurant, Here's is the menu :-")

menus = {
    "coffee": "$1",
    "salad": "$2",
    "pasta": "$3",
    "pizza": "$4",
    "burger": "$5",
    "chowmin": "$5"
}

print( "coffee: $1 \nsalad: $2 \npasta: $3 \npizza: $4 \nburger: $5 \nchowmin: $5")

bill = 0

orders = input("Enter your first item you want to order: ")

def billing(or_name):
    global bill

    if orders == "coffee":
        bill = 1 + bill

    elif orders == "salad":
        bill = 2 + bill

    elif orders == "pasta":
        bill = 3 + bill

    elif orders == "pizza":
        bill = 4 + bill
    elif orders == "burger":
        bill = 5 + bill

    elif orders == "chowmin":
        bill = 5 + bill

    else: "Sorry, I don't know what you're doing"
billing(orders)
one_more = True

while one_more:
    cc = input("Do you want to order anything else sir ?(yes/no) - ")
    if cc == "yes":
        orders = input("Enter your item name you want to order: ")
        billing(orders)

    else:
        one_more = False

print("your order has been placed successfully")
print(f"The total price to pay ${bill}")


