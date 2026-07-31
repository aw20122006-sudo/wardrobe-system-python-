
import random


def make_items(names):
    """Helper to convert a list of item names into item dictionaries,
    all starting out as 'clean'."""
    return [{"name": name, "status": "clean"} for name in names]


wardrobe = {
    "Male": {
        "Clothes": make_items(["Suit", "Chinos", "T-Shirt", "Formal Shirt", "Jeans"]),
        "Shoes": make_items(["Oxfords", "Sneakers", "Loafers"]),
        "Jewelry": make_items(["Watch", "Silver Ring"]),
        "Accessories": make_items(["Leather Belt", "Cufflinks", "Tie"]),
    },
    "Female": {
        "Clothes": make_items(["Dress", "Blouse", "Jeans", "Skirt", "Cardigan"]),
        "Shoes": make_items(["Heels", "Flats", "Sandals"]),
        "Jewelry": make_items(["Earrings", "Necklace", "Bracelet"]),
        "Accessories": make_items(["Handbag", "Scarf", "Sunglasses"]),
    },
}

# Fixed category order used throughout the program
CATEGORIES = ["Clothes", "Shoes", "Jewelry", "Accessories"]


def get_valid_choice(prompt, valid_options):
    """
    Repeatedly asks the user for input until it matches one of the
    valid_options (case-insensitive). Returns the matched option in
    its original casing from valid_options.
    """
    while True:
        user_input = input(prompt).strip()
        for option in valid_options:
            if user_input.lower() == option.lower():
                return option
        print(f"Invalid choice. Please enter one of: {', '.join(valid_options)}\n")


def get_valid_int(prompt, min_value, max_value):
    """
    Repeatedly asks the user for an integer within [min_value, max_value].
    Prevents the program from crashing on non-numeric input.
    """
    while True:
        raw = input(prompt).strip()
        if not raw.isdigit():
            print("Please enter a valid number.\n")
            continue
        value = int(raw)
        if min_value <= value <= max_value:
            return value
        print(f"Please enter a number between {min_value} and {max_value}.\n")

def select_gender():
    """Prompts the user to select Male or Female, validating input."""
    print("Welcome to your Personal Wardrobe System!")
    gender = get_valid_choice(
        "Please select your gender (Male/Female): ",
        ["Male", "Female"]
    )
    print(f"\nGreat! Loading your {gender} wardrobe...\n")
    return gender

def get_clean_items(gender, category):
    """Return only the items in a category that are currently clean."""
    return [item for item in wardrobe[gender][category] if item["status"] == "clean"]


def get_laundry_items(gender, category):
    """Return only the items in a category that are currently in laundry."""
    return [item for item in wardrobe[gender][category] if item["status"] == "laundry"]


def print_item_list(items):
    """Nicely prints a numbered list of item dictionaries."""
    if not items:
        print("   (none)")
        return
    for i, item in enumerate(items, start=1):
        print(f"   {i}. {item['name']}")

def pick_daily_outfit(gender):
    """
    Lets the user build an outfit either by:
      1) Manually choosing an item from each category, or
      2) Getting a random 'smart' pick from each category.
    Only 'clean' items are available for selection.
    """
    print("\n--- Pick Your Daily Outfit ---")
    mode = get_valid_choice(
        "Choose mode - (M)anual selection or (R)andom smart pick: ",
        ["M", "R"]
    )

    outfit = {}  # category -> chosen item name

    for category in CATEGORIES:
        available = get_clean_items(gender, category)

        if not available:
            outfit[category] = "None available (all in laundry or empty)"
            continue

        if mode == "R":
            # Smart random pick: just choose randomly from clean items
            chosen = random.choice(available)
            outfit[category] = chosen["name"]
        else:
            # Manual selection
            print(f"\nChoose a {category} item:")
            print_item_list(available)
            choice_num = get_valid_int(
                f"Enter item number (1-{len(available)}) or 0 to skip: ",
                0, len(available)
            )
            if choice_num == 0:
                outfit[category] = "Skipped"
            else:
                outfit[category] = available[choice_num - 1]["name"]

    # Display the final outfit
    print("\n================ OUTFIT OF THE DAY ================")
    for category in CATEGORIES:
        print(f"  {category:12s}: {outfit[category]}")
    print("=====================================================\n")


def add_new_item(gender):
    """Lets the user pick a category and add a brand-new item to it."""
    print("\n--- Add New Item ---")
    print("Select a category:")
    for i, category in enumerate(CATEGORIES, start=1):
        print(f"   {i}. {category}")

    cat_num = get_valid_int(f"Enter category number (1-{len(CATEGORIES)}): ", 1, len(CATEGORIES))
    category = CATEGORIES[cat_num - 1]

    new_name = input(f"Enter the name of the new {category} item: ").strip()

    if not new_name:
        print("Item name cannot be empty. Cancelled.\n")
        return

    # Prevent duplicate item names within the same category
    existing_names = [item["name"].lower() for item in wardrobe[gender][category]]
    if new_name.lower() in existing_names:
        print(f"'{new_name}' already exists in your {category}. Not added again.\n")
        return

    wardrobe[gender][category].append({"name": new_name, "status": "clean"})
    print(f"'{new_name}' has been added to your {category}!\n")


def remove_item(gender):
    """Lets the user pick a category and permanently delete an item from it."""
    print("\n--- Remove an Old Item ---")
    print("Select a category:")
    for i, category in enumerate(CATEGORIES, start=1):
        print(f"   {i}. {category}")

    cat_num = get_valid_int(f"Enter category number (1-{len(CATEGORIES)}): ", 1, len(CATEGORIES))
    category = CATEGORIES[cat_num - 1]

    items = wardrobe[gender][category]
    if not items:
        print(f"Your {category} list is already empty.\n")
        return

    print(f"\nCurrent {category} items:")
    print_item_list(items)

    item_num = get_valid_int(f"Enter item number to remove (1-{len(items)}) or 0 to cancel: ", 0, len(items))
    if item_num == 0:
        print("Cancelled.\n")
        return

    removed = items.pop(item_num - 1)
    print(f"Removed '{removed['name']}' from your {category}.\n")

def laundry_menu(gender):
    """
    Sub-menu for laundry management:
      1) Mark a clean item as 'In Laundry'
      2) View items currently in laundry
      3) Mark a laundry item as 'Clean & Ready'
      4) Back to main menu
    """
    while True:
        print("\n--- Laundry Section ---")
        print("1. Mark an item as 'In Laundry'")
        print("2. View items currently in laundry")
        print("3. Mark a laundry item as 'Clean & Ready'")
        print("4. Back to Main Menu")

        choice = get_valid_int("Enter choice (1-4): ", 1, 4)

        if choice == 1:
            mark_item_dirty(gender)
        elif choice == 2:
            view_laundry_items(gender)
        elif choice == 3:
            mark_item_clean(gender)
        elif choice == 4:
            break


def mark_item_dirty(gender):
    """Move a clean item into laundry status."""
    print("\nSelect a category:")
    for i, category in enumerate(CATEGORIES, start=1):
        print(f"   {i}. {category}")

    cat_num = get_valid_int(f"Enter category number (1-{len(CATEGORIES)}): ", 1, len(CATEGORIES))
    category = CATEGORIES[cat_num - 1]

    clean_items = get_clean_items(gender, category)
    if not clean_items:
        print(f"No clean {category} items available to send to laundry.\n")
        return

    print(f"\nClean {category} items:")
    print_item_list(clean_items)

    item_num = get_valid_int(f"Enter item number to send to laundry (1-{len(clean_items)}) or 0 to cancel: ",
                              0, len(clean_items))
    if item_num == 0:
        print("Cancelled.\n")
        return

    chosen_item = clean_items[item_num - 1]
    chosen_item["status"] = "laundry"
    print(f"'{chosen_item['name']}' has been marked as 'In Laundry'.\n")


def view_laundry_items(gender):
    """Display all items across every category that are in laundry."""
    print("\n--- Items Currently in Laundry ---")
    any_found = False
    for category in CATEGORIES:
        dirty_items = get_laundry_items(gender, category)
        if dirty_items:
            any_found = True
            print(f"\n{category}:")
            print_item_list(dirty_items)
    if not any_found:
        print("   No items are currently in laundry. Everything is clean!")
    print()


def mark_item_clean(gender):
    """Move a laundry item back into clean/active status."""
    print("\nSelect a category:")
    for i, category in enumerate(CATEGORIES, start=1):
        print(f"   {i}. {category}")

    cat_num = get_valid_int(f"Enter category number (1-{len(CATEGORIES)}): ", 1, len(CATEGORIES))
    category = CATEGORIES[cat_num - 1]

    dirty_items = get_laundry_items(gender, category)
    if not dirty_items:
        print(f"No {category} items are currently in laundry.\n")
        return

    print(f"\nLaundry {category} items:")
    print_item_list(dirty_items)

    item_num = get_valid_int(f"Enter item number to mark as clean (1-{len(dirty_items)}) or 0 to cancel: ",
                              0, len(dirty_items))
    if item_num == 0:
        print("Cancelled.\n")
        return

    chosen_item = dirty_items[item_num - 1]
    chosen_item["status"] = "clean"
    print(f"'{chosen_item['name']}' is now 'Clean & Ready'!\n")

def view_full_wardrobe(gender):
    """Displays every category, split into Clean items vs In Laundry items."""
    print(f"\n================ {gender.upper()} WARDROBE OVERVIEW ================")
    for category in CATEGORIES:
        clean_items = get_clean_items(gender, category)
        dirty_items = get_laundry_items(gender, category)

        print(f"\n{category}:")
        print("  Clean & Ready:")
        print_item_list(clean_items)
        print("  In Laundry:")
        print_item_list(dirty_items)
    print("\n=====================================================\n")


def show_main_menu():
    print("\n========== MAIN MENU ==========")
    print("1. Pick Daily Outfit")
    print("2. Add New Items")
    print("3. Remove/Exclude Old Items")
    print("4. Laundry Section")
    print("5. View Full Wardrobe")
    print("6. Exit")


def main():
    gender = select_gender()

    while True:
        show_main_menu()
        choice = get_valid_int("Enter your choice (1-6): ", 1, 6)

        if choice == 1:
            pick_daily_outfit(gender)
        elif choice == 2:
            add_new_item(gender)
        elif choice == 3:
            remove_item(gender)
        elif choice == 4:
            laundry_menu(gender)
        elif choice == 5:
            view_full_wardrobe(gender)
        elif choice == 6:
            print("\nThanks for using the Wardrobe System. Goodbye! 👋")
            break


if __name__ == "__main__":
    main()