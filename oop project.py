from abc import ABC, abstractmethod
import random


class ClothingItem:
    VALID_STATUSES = ["clean", "laundry"]

    def __init__(self, name, category):
        self.__name = name
        self.__category = category
        self.__status = "clean"

    @property
    def name(self):
        return self.__name

    @property
    def category(self):
        return self.__category

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, new_status):
        if new_status.lower() in self.VALID_STATUSES:
            self.__status = new_status.lower()
        else:
            raise ValueError(
                f"Invalid status. Must be one of: {self.VALID_STATUSES}"
            )

    def mark_as_laundry(self):
        self.status = "laundry"

    def mark_as_clean(self):
        self.status = "clean"

    def get_care_instructions(self):
        return "Standard machine wash."

    def __str__(self):
        return self.__name


class FormalItem(ClothingItem):

    def __init__(self, name, category):
        super().__init__(name, category)

    def mark_as_laundry(self):
        print(
            f"   ⚠️  Note: '{self.name}' is formal wear and requires Dry Cleaning!"
        )
        super().mark_as_laundry()

    def get_care_instructions(self):
        return "Dry clean only."


class ClothingCategory:

    def __init__(self, name):
        self.__name = name
        self.__items = []

    @property
    def name(self):
        return self.__name

    @property
    def items(self):
        return self.__items

    def add_item(self, item):
        if any(
            existing.name.lower() == item.name.lower()
            for existing in self.__items
        ):
            return False
        self.__items.append(item)
        return True

    def remove_item(self, index):
        if 0 <= index < len(self.__items):
            return self.__items.pop(index)
        return None

    def get_clean_items(self):
        return [i for i in self.__items if i.status == "clean"]

    def get_laundry_items(self):
        return [i for i in self.__items if i.status == "laundry"]


class Outfit:

    def __init__(self):
        self.__selections = {}

    def set_category_selection(self, category, item_display_name):
        self.__selections[category] = item_display_name

    def display(self):
        print("\n================ OUTFIT OF THE DAY ================")
        for cat, item_str in self.__selections.items():
            print(f"  {cat:12s}: {item_str}")
        print("=====================================================\n")


class Wardrobe(ABC):
    CATEGORIES = ["Clothes", "Shoes", "Jewelry", "Accessories"]

    def __init__(self, gender):
        self.__gender = gender
        self.__categories = {
            cat: ClothingCategory(cat) for cat in self.CATEGORIES
        }

    @property
    def gender(self):
        return self.__gender

    @property
    def categories(self):
        return self.__categories

    def get_category(self, cat_name):
        return self.__categories.get(cat_name)

    @abstractmethod
    def initialize_default_items(self):
        pass

    def add_item(self, category_name, item_name):
        cat = self.get_category(category_name)
        if not cat:
            return False

        if any(
            keyword in item_name.lower()
            for keyword in ["suit", "tuxedo", "dress", "formal"]
        ):
            item = FormalItem(item_name, category_name)
        else:
            item = ClothingItem(item_name, category_name)

        return cat.add_item(item)


class MaleWardrobe(Wardrobe):

    def __init__(self):
        super().__init__("Male")
        self.initialize_default_items()

    def initialize_default_items(self):
        defaults = {
            "Clothes": [
                "Suit",
                "Chinos",
                "T-Shirt",
                "Formal Shirt",
                "Jeans",
            ],
            "Shoes": ["Oxfords", "Sneakers", "Loafers"],
            "Jewelry": ["Watch", "Silver Ring"],
            "Accessories": ["Leather Belt", "Cufflinks", "Tie"],
        }
        for cat, names in defaults.items():
            for name in names:
                self.add_item(cat, name)


class FemaleWardrobe(Wardrobe):

    def __init__(self):
        super().__init__("Female")
        self.initialize_default_items()

    def initialize_default_items(self):
        defaults = {
            "Clothes": ["Dress", "Blouse", "Jeans", "Skirt", "Cardigan"],
            "Shoes": ["Heels", "Flats", "Sandals"],
            "Jewelry": ["Earrings", "Necklace", "Bracelet"],
            "Accessories": ["Handbag", "Scarf", "Sunglasses"],
        }
        for cat, names in defaults.items():
            for name in names:
                self.add_item(cat, name)


class Person:

    def __init__(self, gender):
        self.__gender = gender.capitalize()
        if self.__gender == "Male":
            self.__wardrobe = MaleWardrobe()
        else:
            self.__wardrobe = FemaleWardrobe()

    @property
    def gender(self):
        return self.__gender

    @property
    def wardrobe(self):
        return self.__wardrobe


def get_valid_choice(prompt, valid_options):
    while True:
        user_input = input(prompt).strip()
        for option in valid_options:
            if user_input.lower() == option.lower():
                return option
        print(
            f"Invalid choice. Please enter one of: {', '.join(valid_options)}\n"
        )


def get_valid_int(prompt, min_value, max_value):
    while True:
        raw = input(prompt).strip()
        if not raw.isdigit():
            print("Please enter a valid number.\n")
            continue
        value = int(raw)
        if min_value <= value <= max_value:
            return value
        print(f"Please enter a number between {min_value} and {max_value}.\n")


def print_item_objects(items):
    if not items:
        print("   (none)")
        return
    for i, item in enumerate(items, start=1):
        print(f"   {i}. {item.name}")


def select_gender():
    print("Welcome to your Personal Wardrobe System!")
    gender_str = get_valid_choice(
        "Please select your gender (Male/Female): ", ["Male", "Female"]
    )
    person = Person(gender_str)
    print(
        f"\nGreat! Loading your {person.gender} wardrobe with default items...\n"
    )
    return person


def pick_daily_outfit(person):
    print("\n--- Pick Your Daily Outfit ---")
    mode = get_valid_choice(
        "Choose mode - (M)anual selection or (R)andom smart pick: ", ["M", "R"]
    )

    outfit = Outfit()
    wardrobe = person.wardrobe

    for category_name in Wardrobe.CATEGORIES:
        cat_obj = wardrobe.get_category(category_name)
        clean_items = cat_obj.get_clean_items()

        if not clean_items:
            outfit.set_category_selection(
                category_name, "None available (all in laundry or empty)"
            )
            continue

        if mode == "R":
            chosen = random.choice(clean_items)
            outfit.set_category_selection(category_name, chosen.name)
        else:
            print(f"\nChoose a {category_name} item:")
            print_item_objects(clean_items)
            choice_num = get_valid_int(
                f"Enter item number (1-{len(clean_items)}) or 0 to skip: ",
                0,
                len(clean_items),
            )
            if choice_num == 0:
                outfit.set_category_selection(category_name, "Skipped")
            else:
                outfit.set_category_selection(
                    category_name, clean_items[choice_num - 1].name
                )

    outfit.display()


def add_new_item(person):
    print("\n--- Add New Item ---")
    print("Select a category:")
    for i, cat in enumerate(Wardrobe.CATEGORIES, start=1):
        print(f"   {i}. {cat}")

    cat_num = get_valid_int(
        f"Enter category number (1-{len(Wardrobe.CATEGORIES)}): ",
        1,
        len(Wardrobe.CATEGORIES),
    )
    category_name = Wardrobe.CATEGORIES[cat_num - 1]

    new_name = input(
        f"Enter the name of the new {category_name} item: "
    ).strip()
    if not new_name:
        print("Item name cannot be empty. Cancelled.\n")
        return

    success = person.wardrobe.add_item(category_name, new_name)
    if success:
        print(f"'{new_name}' has been added to your {category_name}!\n")
    else:
        print(
            f"'{new_name}' already exists in your {category_name}. Not added again.\n"
        )


def remove_item(person):
    print("\n--- Remove an Old Item ---")
    print("Select a category:")
    for i, cat in enumerate(Wardrobe.CATEGORIES, start=1):
        print(f"   {i}. {cat}")

    cat_num = get_valid_int(
        f"Enter category number (1-{len(Wardrobe.CATEGORIES)}): ",
        1,
        len(Wardrobe.CATEGORIES),
    )
    category_name = Wardrobe.CATEGORIES[cat_num - 1]
    cat_obj = person.wardrobe.get_category(category_name)

    items = cat_obj.items
    if not items:
        print(f"Your {category_name} list is already empty.\n")
        return

    print(f"\nCurrent {category_name} items:")
    print_item_objects(items)

    item_num = get_valid_int(
        f"Enter item number to remove (1-{len(items)}) or 0 to cancel: ",
        0,
        len(items),
    )
    if item_num == 0:
        print("Cancelled.\n")
        return

    removed_item = cat_obj.remove_item(item_num - 1)
    if removed_item:
        print(f"Removed '{removed_item.name}' from your {category_name}.\n")


def mark_item_dirty(person):
    print("\nSelect a category:")
    for i, cat in enumerate(Wardrobe.CATEGORIES, start=1):
        print(f"   {i}. {cat}")

    cat_num = get_valid_int(
        f"Enter category number (1-{len(Wardrobe.CATEGORIES)}): ",
        1,
        len(Wardrobe.CATEGORIES),
    )
    category_name = Wardrobe.CATEGORIES[cat_num - 1]
    cat_obj = person.wardrobe.get_category(category_name)
    clean_items = cat_obj.get_clean_items()

    if not clean_items:
        print(
            f"No clean {category_name} items available to send to laundry.\n"
        )
        return

    print(f"\nClean {category_name} items:")
    print_item_objects(clean_items)

    item_num = get_valid_int(
        f"Enter item number to send to laundry (1-{len(clean_items)}) or 0 to cancel: ",
        0,
        len(clean_items),
    )
    if item_num == 0:
        print("Cancelled.\n")
        return

    chosen_item = clean_items[item_num - 1]
    chosen_item.mark_as_laundry()
    print(f"'{chosen_item.name}' has been marked as 'In Laundry'.\n")


def view_laundry_items(person):
    print("\n--- Items Currently in Laundry ---")
    any_found = False
    for cat_name in Wardrobe.CATEGORIES:
        cat_obj = person.wardrobe.get_category(cat_name)
        dirty_items = cat_obj.get_laundry_items()
        if dirty_items:
            any_found = True
            print(f"\n{cat_name}:")
            print_item_objects(dirty_items)
    if not any_found:
        print("   No items are currently in laundry. Everything is clean!")
    print()


def mark_item_clean(person):
    print("\nSelect a category:")
    for i, cat in enumerate(Wardrobe.CATEGORIES, start=1):
        print(f"   {i}. {cat}")

    cat_num = get_valid_int(
        f"Enter category number (1-{len(Wardrobe.CATEGORIES)}): ",
        1,
        len(Wardrobe.CATEGORIES),
    )
    category_name = Wardrobe.CATEGORIES[cat_num - 1]
    cat_obj = person.wardrobe.get_category(category_name)
    dirty_items = cat_obj.get_laundry_items()

    if not dirty_items:
        print(f"No {category_name} items are currently in laundry.\n")
        return

    print(f"\nLaundry {category_name} items:")
    print_item_objects(dirty_items)

    item_num = get_valid_int(
        f"Enter item number to mark as clean (1-{len(dirty_items)}) or 0 to cancel: ",
        0,
        len(dirty_items),
    )
    if item_num == 0:
        print("Cancelled.\n")
        return

    chosen_item = dirty_items[item_num - 1]
    chosen_item.mark_as_clean()
    print(f"'{chosen_item.name}' is now 'Clean & Ready'!\n")


def laundry_menu(person):
    while True:
        print("\n--- Laundry Section ---")
        print("1. Mark an item as 'In Laundry'")
        print("2. View items currently in laundry")
        print("3. Mark a laundry item as 'Clean & Ready'")
        print("4. Back to Main Menu")

        choice = get_valid_int("Enter choice (1-4): ", 1, 4)

        if choice == 1:
            mark_item_dirty(person)
        elif choice == 2:
            view_laundry_items(person)
        elif choice == 3:
            mark_item_clean(person)
        elif choice == 4:
            break


def view_full_wardrobe(person):
    print(
        f"\n================ {person.gender.upper()} WARDROBE OVERVIEW ================"
    )
    for cat_name in Wardrobe.CATEGORIES:
        cat_obj = person.wardrobe.get_category(cat_name)
        clean_items = cat_obj.get_clean_items()
        dirty_items = cat_obj.get_laundry_items()

        print(f"\n{cat_name}:")
        print("  Clean & Ready:")
        print_item_objects(clean_items)
        print("  In Laundry:")
        print_item_objects(dirty_items)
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
    person = select_gender()

    while True:
        show_main_menu()
        choice = get_valid_int("Enter your choice (1-6): ", 1, 6)

        if choice == 1:
            pick_daily_outfit(person)
        elif choice == 2:
            add_new_item(person)
        elif choice == 3:
            remove_item(person)
        elif choice == 4:
            laundry_menu(person)
        elif choice == 5:
            view_full_wardrobe(person)
        elif choice == 6:
            print("\nThanks for using the Wardrobe System. Goodbye! 👋")
            break


if __name__ == "__main__":
    main()