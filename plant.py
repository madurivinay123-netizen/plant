class Plant:
    def __init__(self,name,price,plant_type,rating):
        self.name = name
        self.price = price        
        self.plant_type = plant_type
        self.rating = rating
storage = []

def add_plant():
    name = input("Enter a plant name: ")
    price = float(input("Enter price of the plant: "))
    plant_type = input("Enter type of plant: ")
    rating = int(input("Enter rating 1 to 10: "))
    storage.append(Plant(name,price,plant_type,rating))
    print("Added successfully !")

def filter_plants(name):     # helper function
    for i in storage:
        if i.name == name:
            return i
    return None

def update_plant():
    name = input("Enter plant name: ")
    p = filter_plants(name)
    if p:
        new_name = input("Enter new name of the plant: ")
        new_price = float(input("Enter new price of the plant: "))
        new_type = input("Enter new type of the plant: ")
        new_rating = int(input("Enter new rating: "))
        p.name = new_name
        p.price = new_price
        p.plant_type = new_type
        p.rating = new_rating
        print("Your plant wwas updated successfully !")
    else: print(name,"was not found")

def view_all_plants_list():
    for i in storage:
        print(f"{i.name}-{i.price}-{i.plant_type}-{i.rating}")

# ----------------------
def filter():
    print("1. Filter by name\n2. Filter by price\n3. Filter by plant type\n4. Filter by rating")
    choice = input("Choose filter option: ")
    if choice == "1":
        name = input("Enter plant name: ")
        for i in storage:
            if name.lower() in i.name.lower():
                print(i.name, i.price, i.plant_type, i.rating)

    elif choice == "2":
        min_price = float(input("Enter minimum price: "))
        max_price = float(input("Enter maximum price: "))
        for i in storage:
            if min_price <= i.price <= max_price:
                print(i.name, i.price, i.plant_type, i.rating)

    elif choice == "3":
        p_type = input("Enter plant type: ")
        for i in storage:
            if p_type.lower() in i.plant_type.lower():
            # if i.plant_type.lower() == p_type.lower():
                print(i.name, i.price, i.plant_type, i.rating)

    elif choice == "4":
        min_rating = int(input("Enter minimum rating: "))
        for i in storage:
            if i.rating >= min_rating:
                print(i.name, i.price, i.plant_type, i.rating)

    else:
        print("Invalid option")


def delete_plant():
    name = input("Enter plant name to delete plantfrom the list: ")
    p = filter_plants(name)
    if p:
        storage.remove(p)
        print(f"{name} was removed successfully !")
    else:
        print(name,"was not found")

while True:
    print("1. Add plant\n2. Update plant details\n3. View all plant details\n4. filter plants\n5.Delete plant\n6. Exit")
    choose = input("Choose option: ")
    if choose == "1":
        add_plant()
    elif choose == "2":
        update_plant()
    elif choose == "3":
        view_all_plants_list()
    elif choose == "4":
        filter()    
    elif choose == "5":
        delete_plant()
    elif choose == "6":
        break
    else:
        print("Invalid option")


