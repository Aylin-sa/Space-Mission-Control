def show_intro():
    print("==============================")
    print("     SPACE MISSION CONTROL")
    print("==============================")
    
    print("Hello Welcome to Space Mission Control")



def add_fuel(fuel):
    amount = int(input("Enter fuel amount: "))
    fuel += amount
    print("Fuel added successfully!")
    return fuel


def add_oxygen(oxygen):
    amount = int(input("Enter oxygen amount: "))
    oxygen += amount
    print("Oxygen added successfully!")
    return oxygen


def main():
    fuel = 50
    oxygen = 50

    show_intro()

    while True:
        print()
        print("1. Check spacecraft status")
        print("2. Add fuel")
        print("3. Add oxygen")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Fuel:", fuel)
            print("Oxygen:", oxygen)

        elif choice == "2":
            fuel = add_fuel(fuel)

        elif choice == "3":
            oxygen = add_oxygen(oxygen)
        if oxygen <= 20:
            print("you have only 20 oxygen left ")

        if oxygen <= 0:
            print("it good")

        if oxygen >= 0 : 
            print("not enoght")

        elif choice == "4":
            print("Mission ended!")
            break

        else:
            print("Invalid option!")


main()