#cafe_order_simulation
menu={
    "pizza":150.00,
    "popcorn":120.00,
    "fish chips":450.00,
    "fries":100.00,
    "humburger":200.75,
    "chicken nuggests":350.00,
    "soda":55.00,
    "brewed coffee":99.00
}
cart=[]
total_price=0
print("-------MENU------")
for key,value in menu.items():
    print(f"{key}: ₹{value:.2f}")
print("------------------")

while True:
    food=input("Enter the food that you want to eat( press q to quit ): ").lower()
    if(food=='q'):
        break
    elif menu.get(food) is not None:
        cart.append(food)

print("Your order is : ")
for item in cart:
    print(item)

print()

for item in cart:
    total_price =total_price+menu.get(item)

print(f"Your total bill amount is : {total_price:.2f}")