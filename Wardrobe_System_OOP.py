import random

class Item:
    def __init__(self, name):
        self.name = name
        self.status = "Clean"

    def mark_dirty(self):
        self.status = "Laundry"

    def mark_clean(self):
        self.status = "Clean"

    def __str__(self):
        return f"{self.name} ({self.status})"


class Wardrobe:
    def __init__(self, gender):
        self.gender = gender

        if gender.lower() == "male":
            self.categories = {
                "Clothes": [Item("Suit"), Item("Jeans"), Item("T-Shirt")],
                "Shoes": [Item("Sneakers"), Item("Oxfords")],
                "Jewelry": [Item("Watch")],
                "Accessories": [Item("Tie"), Item("Belt")]
            }
        else:
            self.categories = {
                "Clothes": [Item("Dress"), Item("Jeans"), Item("Skirt")],
                "Shoes": [Item("Heels"), Item("Flats")],
                "Jewelry": [Item("Necklace"), Item("Bracelet")],
                "Accessories": [Item("Handbag"), Item("Scarf")]
            }

    def display(self):
        for category, items in self.categories.items():
            print(f"\n{category}:")
            for i, item in enumerate(items, 1):
                print(f"{i}. {item}")

    def add_item(self, category, name):
        if category in self.categories:
            self.categories[category].append(Item(name))
            print("Item added successfully!")

    def remove_item(self, category, index):
        if category in self.categories and 0 <= index < len(self.categories[category]):
            removed = self.categories[category].pop(index)
            print(f"{removed.name} removed successfully!")

    def pick_outfit(self):
        print("\nToday's Outfit:")
        for category, items in self.categories.items():
            clean = [i for i in items if i.status == "Clean"]
            if clean:
                print(f"{category}: {random.choice(clean).name}")
            else:
                print(f"{category}: None Available")

    def send_to_laundry(self, category, index):
        self.categories[category][index].mark_dirty()

    def wash_item(self, category, index):
        self.categories[category][index].mark_clean()


class WardrobeSystem:
    def __init__(self):
        gender = input("Enter Gender (Male/Female): ")
        self.wardrobe = Wardrobe(gender)

    def menu(self):
        while True:
            print("\n===== Wardrobe Menu =====")
            print("1. View Wardrobe")
            print("2. Add Item")
            print("3. Remove Item")
            print("4. Pick Random Outfit")
            print("5. Send Item to Laundry")
            print("6. Wash Item")
            print("7. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.wardrobe.display()

            elif choice == "2":
                category = input("Category: ")
                name = input("Item Name: ")
                self.wardrobe.add_item(category, name)

            elif choice == "3":
                category = input("Category: ")
                self.wardrobe.display()
                index = int(input("Item Number: ")) - 1
                self.wardrobe.remove_item(category, index)

            elif choice == "4":
                self.wardrobe.pick_outfit()

            elif choice == "5":
                category = input("Category: ")
                self.wardrobe.display()
                index = int(input("Item Number: ")) - 1
                self.wardrobe.send_to_laundry(category, index)

            elif choice == "6":
                category = input("Category: ")
                self.wardrobe.display()
                index = int(input("Item Number: ")) - 1
                self.wardrobe.wash_item(category, index)

            elif choice == "7":
                print("Thank you for using the Wardrobe System!")
                break

            else:
                print("Invalid choice.")


if __name__ == "__main__":
    system = WardrobeSystem()
    system.menu()
