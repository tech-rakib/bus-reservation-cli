# 🚌 Bangladesh Bus Ticket Booking System

A lightweight, Terminal-based (CLI) Bus Ticket Booking System written in Python. This system allows administrators to manage buses and passengers to view schedules and book tickets across various routes in Bangladesh.

---

## ✨ Features

### 👤 Passenger Panel
* **View Buses:** Check real-time seat availability, route details, and fares.
* **Book Tickets:** Reserve specific seats using a phone number and seat number.

### 🔐 Admin Panel
* **Secure Login:** Access protected management features using admin credentials.
* **Add Buses:** Easily register new buses with custom routes and seat capacities.
* **Monitor Inventory:** Track remaining seats and look at dynamic booking data.

---

## 🏗️ Project Structure

```text
├── bus_booking.py       # Main Python source code file
└── README.md            # Project documentation
```

* **`Bus` Class:** Manages individual bus data, available seats, and booking logic.
* **`Passenger` Class:** Holds customer details like name, phone, and assigned bus.
* **`Admin` Class:** Authenticates system managers using a default username/password.
* **`BusSystem` Class:** Handles core operations like booking tickets and showing logs.

---

## 🚀 How to Run

### Prerequisites
Make sure you have Python installed on your system (Python 3.x is recommended).

### Steps
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   ```
2. **Navigate to the project directory:**
   ```bash
   cd YOUR_REPOSITORY_NAME
   ```
3. **Run the program:**
   ```bash
   python bus_booking.py
   ```

---

## 🔑 Default Admin Credentials

* **Username:** `admin`
* **Password:** `1234`

---

## 📝 License
This project is open-source and available under the [MIT License](LICENSE).
