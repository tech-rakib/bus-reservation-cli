from bus import Bus
from passenger import Passenger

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
        print("   *******************************")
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
            print(" *******************************")
