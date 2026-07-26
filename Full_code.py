class Bus:

    def __init__(self, number, route, total_seats):

        self.number = number
        self.route = route
        self.total_seats = total_seats

        self.booked_seats = 0
        self.seat_list = []

        for i in range(1, total_seats + 1):
            self.seat_list.append(i)

    def available_seats(self):
        return len(self.seat_list)

    def book_seat(self, seat_number):

        if seat_number in self.seat_list:

            self.seat_list.remove(seat_number)
            self.booked_seats += 1

            return seat_number

        else:
            return None


class Passenger:

    def __init__(self, name, phone, bus):

        self.name = name
        self.phone = phone
        self.bus = bus


class Admin:

    def __init__(self):

        self.username = "admin"
        self.password = "1234"

    def login(self, username, password):

        if username == self.username and password == self.password:
            return True

        else:
            return False


class BusSystem:

    def __init__(self):

        self.buses = []
        self.passengers = []

    def add_bus(self, number, route, seats):

        new_bus = Bus(number, route, seats)

        self.buses.append(new_bus)

        print(f"\n  Bus {number} ({route}) added successfully!")

    def book_ticket(self, bus_number, name, phone, seat_no):

        found_bus = None

        for bus in self.buses:

            if bus.number == bus_number:
                found_bus = bus
                break

        if found_bus is None:

            print("\n  Bus not found!")

            return

        if seat_no not in found_bus.seat_list:

            print(f"\n  Seat {seat_no} is not available or already booked!")

            return

        found_bus.seat_list.remove(seat_no)

        found_bus.booked_seats += 1

        new_passenger = Passenger(name, phone, found_bus)

        self.passengers.append(new_passenger)

        print("\n  *******************************")
        print("    Ticket Booked Successfully!")
        print("  *******************************")

        print(f"    Passenger : {name}")
        print(f"    Phone     : {phone}")
        print(f"    Bus No    : {found_bus.number}")
        print(f"    Route     : {found_bus.route}")
        print(f"    Seat No   : {seat_no}")
        print(f"    Fare      : 500 BDT")

        print("  *******************************")

    def show_buses(self):

        if len(self.buses) == 0:

            print("\n  No buses available in the system.")

            return

        print("\n  ------------ Available Buses ------------")

        for bus in self.buses:

            print(f"    Bus No          : {bus.number}")
            print(f"    Route           : {bus.route}")
            print(f"    Available Seats : {bus.available_seats()}/{bus.total_seats}")
            print(f"    Seat Numbers    : {bus.seat_list}")
            print(f"    Fare            : 500 BDT")

            print("  *******************************")


# ---------------- MAIN PROGRAM ----------------

system = BusSystem()

admin = Admin()

admin_logged_in = False


# ---------------- DEFAULT BUSES ----------------

system.add_bus("Bus-1", "Dhaka - Chittagong", 40)
system.add_bus("Bus-2", "Dhaka - Sylhet", 35)
system.add_bus("Bus-3", "Dhaka - Rajshahi", 30)
system.add_bus("Bus-4", "Natore - Rangpur", 30)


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

                admin_choice = input("\n  Enter your choice: ").strip()

                # ADD BUS

                if admin_choice == "1":

                    print("\n  --- Add New Bus ---")

                    bus_number = input("  Enter Bus Number : ").strip()

                    route = input("  Enter Route      : ").strip()

                    seats_input = input("  Enter Total Seats: ").strip()

                    if seats_input.isdigit():

                        seats = int(seats_input)

                        system.add_bus(bus_number, route, seats)

                    else:
                        print("\n  Invalid input! Seats must be a number.")

                # VIEW BUSES

                elif admin_choice == "2":

                    system.show_buses()

                # LOGOUT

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

            name = input("  Enter Your Name         : ").strip()

            phone = input("  Enter Your Phone        : ").strip()

            seat_input = input("  Enter Seat Number       : ").strip()

            if phone.isdigit() and len(phone) >= 10 and seat_input.isdigit():

                seat_no = int(seat_input)

                system.book_ticket(bus_number, name, phone, seat_no)

            else:
                print("\n  Invalid input! Check phone (10+ digits) and seat number.")

   

    elif choice == "3":

        system.show_buses()

    

    elif choice == "4":

        print("\n  Thank you for using Bangladesh Bus Ticket Booking System!")

        print("  Goodbye!\n")

        break

    else:

        print("\n  Invalid choice! Please enter 1, 2, 3, or 4.")