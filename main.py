from bus_system import BusSystem
from admin import Admin

system = BusSystem()
admin = Admin()

admin_logged_in = False

system.add_bus("Bus-1", "Dhaka - Chittagong", 40)
system.add_bus("Bus-2", "Dhaka - Sylhet",     35)
system.add_bus("Bus-3", "Dhaka - Rajshahi",   30)
system.add_bus("Bus-4", "Natore - Rangpur",   30)

print("\n")
print("    Bangladesh Bus Ticket Booking System")
print("\n")

while True:
    print("\n ----- Main Menu -----")
    print("    1. Admin Login")
    print("    2. Book Ticket")
    print("    3. View Buses")
    print("    4. Exit")
    print("  *******************************")

    choice = input("  Enter your choice: ").strip()

    if choice == "1":
        print("\n  --- Admin Login ---")
        username = input("  Username: ").strip()
        password = input("  Password: ").strip()

        if admin.login(username, password):
            admin_logged_in = True
            print("\n  Login Successful! Welcome, Admin!")

            while admin_logged_in:
                print("\n  ----- Admin Menu -----")
                print("    1. Add Bus")
                print("    2. View All Buses")
                print("    3. Logout")
                print("  ")

                admin_choice = input("  Enter your choice: ").strip()

                if admin_choice == "1":
                    print("\n  --- Add New Bus ---")
                    bus_number = input("  Enter Bus Number : ").strip()
                    route      = input("  Enter Route      : ").strip()
                    seats_input = input("  Enter Total Seats: ").strip()

                    if seats_input.isdigit():
                        seats = int(seats_input)
                        system.add_bus(bus_number, route, seats)
                    else:
                        print("\n  Invalid input!.Seats must be a number.")

                elif admin_choice == "2":
                    system.show_buses()

                elif admin_choice == "3":
                    admin_logged_in = False
                    print("\n  Logged out successfully!")

                else:
                    print("\n  Invalid choice! Please enter 1, 2, or 3.")
        else:
            print("\n  Wrong username or password!")

    elif choice == "2":
        system.show_buses()

        if len(system.buses) > 0:
            bus_number = input("\n  Enter Bus Number to book: ").strip()
            name       = input("  Enter Your Name         : ").strip()
            phone      = input("  Enter Your Phone        : ").strip()
            seat_input = input("  Enter Seat Number       : ").strip()

            if phone.isdigit() and len(phone) >= 10 and seat_input.isdigit():
                seat_no = int(seat_input)
                system.book_ticket(bus_number, name, phone, seat_no)
            else:
                print("\n  Invalid input.Check phone (10+ digits) and seat number.")
  
    elif choice == "3":
        system.show_buses()

    elif choice == "4":
        print("\n  Thank you for using Bangladesh Bus Ticket Booking System!")
        print("  Goodbye!\n")
        break

    else:
        print("\n  Invalid choice! Please enter 1, 2, 3, or 4.")
