from gym import Gym

def run():
    gym = Gym()

    while True:
        print("\n--- Smart Gym Membership System ---")
        print("1. Add Member")
        print("2. View Members")
        print("3. View Total Profit")
        print("4. Exit")
        choice = input("Choose: ")

        if choice == "1":
            member_type = input("Member Type (Normal/VIP): ")
            mid = input("Member ID: ")
            name = input("Name: ")
            gym.add_member(member_type, mid, name)
            print("Member added.")

        elif choice == "2":
            for m in gym.get_members():
                print(m)

        elif choice == "3":
            print("Total Profit:", gym.total_profit())

        elif choice == "4":
            print("Hope you achieved your fitness goals!")
            break

        else:
            print("Invalid choice")
