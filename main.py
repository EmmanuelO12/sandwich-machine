import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker = SandwichMaker(resources)
cashier = Cashier()


def main():
    is_on = True
    
    while is_on:
        choice = input("What would you like? (small/ medium/ large/ off/ report): ").lower()
        
        if choice == "off":
            is_on = False
            print("Machine is turning off. Goodbye!")
        
        elif choice == "report":
            print(f"bread: {resources['bread']} slice(s)")
            print(f"ham: {resources['ham']} slice(s)")
            print(f"cheese: {resources['cheese']} ounce(s)")
        
        elif choice in recipes:
            sandwich = recipes[choice]
            ingredients = sandwich["ingredients"]
            cost = sandwich["cost"]
            
            # Check if enough resources
            if sandwich_maker.check_resources(ingredients):
                # Process payment
                print(f"{choice.capitalize()} sandwich costs ${cost}")
                payment = cashier.process_coins()
                
                # Check if payment is sufficient
                if cashier.transaction_result(payment, cost):
                    # Make the sandwich
                    sandwich_maker.make_sandwich(choice.capitalize(), ingredients)
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
