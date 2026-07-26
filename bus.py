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

