<<<<<<< HEAD
from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()
menu = Menu()
is_on = True
coffee_maker.report()
money_machine.report()
while is_on:
    options = menu.get_items()
    choice = input(f"What would you like? ({options}) ")
    if choice == "off":
        is_on = False
    elif choice == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
           coffee_maker.make_coffee(drink)
=======


MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}
profit = 0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,

}
def make_coffee(drink_name, order_ingredients):
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]
        print(f"Here is your {drink_name} ☕ enjoy")
        break
is_on = True
def is_resource_sufficient(order_ingredients):
   for item in order_ingredients:
       if order_ingredients[item] >= resources[item]:
           print(f"sorry their is not enough {item} ")
           return False
       return True

def process_coins():
    print("please insert coins")
    total = int(input("how many queaters"))* 0.25
    total += int(input("how many dimes"))* 0.1
    total += int(input("how many nickless"))* 0.05
    total += int(input("how many pennies"))* 0.01
    return total

def is_transction_successful(money_received,drink_cost):
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        print(f"Here is ${change}  in change")
        global profit
        profit += drink_cost

        return True
    else:

        print("sorry thats not enough money refuned .")
        return False






while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino):")
    if choice == "off":
        is_on = False
    elif choice == "report":
        print(f"Water: {resources['water']} ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money:${profit} ")
    else:
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if is_transction_successful(payment, drink["cost"]):
                make_coffee(choice, drink["ingredients"])




>>>>>>> 03f3a67905d9deeebf93a18496bc95aa985939d1
