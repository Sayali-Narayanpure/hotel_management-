def welcome():
    print("Welcome to Green Leaf Veg Hotel! 🌿")
    print("Order from any category below and add multiple dishes.\n")

# Menu functions
def breakfast_menu():
    return {
        "Poha": 30, "Upma": 40, "Idli": 35, "Dosa": 50, "Paratha": 45, "Vada": 25
    }

def lunch_menu():
    return {
        "Veg Thali": 120, "Paneer Curry": 150, "Veg Biryani": 130, 
        "Dal Fry with Rice": 110, "Mix Veg Curry": 125, "Roti": 15, "Paneer Butter Masala": 160
    }

def dinner_menu():
    return {
        "Paneer Butter Masala with Naan": 160, "Veg Pulao": 140,
        "Chole Bhature": 130, "Aloo Gobi with Chapati": 120,
        "Dal Tadka with Jeera Rice": 135, "Roti": 15
    }

def snacks_menu():
    return {
        "Samosa": 20, "Veg Sandwich": 50, "Paneer Pakoda": 60,
        "Spring Roll": 70, "Pav Bhaji": 80, "Cheese Balls": 65
    }

# Display dishes and return list of dish names
def show_dishes(category_name, dishes):
    print(f"\n--- {category_name} Menu ---")
    for i, (dish, price) in enumerate(dishes.items(), start=1):
        print(f"{i}. {dish} - ₹{price}")
    return list(dishes.keys())

# Calculate bill
def calculate_bill(cart):
    subtotal = sum(price * qty for dish, price, qty in cart)
    tax = subtotal * 0.05
    return subtotal, tax, subtotal + tax

# Print bill
def print_bill(cart):
    print("\n========= BILL =========")
    subtotal, tax, total = calculate_bill(cart)
    for dish, price, qty in cart:
        print(f"{dish} (x{qty}) - ₹{price*qty}")
    print(f"\nSubtotal: ₹{subtotal}")
    print(f"GST (5%): ₹{tax:.2f}")
    print(f"Total: ₹{total:.2f}")
    print("========================")
    print("🙏 Thank you for visiting Green Leaf Veg Hotel!")

# Main system
def main():
    welcome()
    cart = []
    menus = {"1": ("Breakfast", breakfast_menu),
             "2": ("Lunch", lunch_menu),
             "3": ("Dinner", dinner_menu),
             "4": ("Snacks", snacks_menu)}

    while True:
        print("\nMenu Categories:\n1. Breakfast\n2. Lunch\n3. Dinner\n4. Snacks\n5. Checkout\n6. Exit")
        choice = input("Enter choice: ")

        if choice == "6":
            print("\nExited without ordering. Goodbye!"); break
        if choice == "5":
            if cart:
                print_bill(cart)
            else:
                print("🛒 Cart is empty!")
            break
        if choice in menus:
            category_name, menu_func = menus[choice]
            items = menu_func()
            names = show_dishes(category_name, items)
            dish_no = input("Dish number to add (or 'back'): ")
            if dish_no.lower() == "back": continue
            if dish_no.isdigit() and 1 <= int(dish_no) <= len(names):
                qty = int(input("Quantity: "))
                dish_name = names[int(dish_no)-1]
                cart.append((dish_name, items[dish_name], qty))
                print(f"{qty} x {dish_name} added to cart.")
            else:
                print("Invalid selection!")
        else:
            print("Invalid choice!")

main()