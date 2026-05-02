#bus------------------------
class Bus:
    def __init__(self, number, route, seats):
        self.number = number
        self.route = route
        self.total_seats = seats
        self.booked_seats = 0

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def book_seat(self):
        if self.booked_seats < self.total_seats:
            self.booked_seats += 1
            return True
        return False


# Passenger------------------------
class Passenger:
    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus


# auth-----------------------------
class Admin:
    def login(self, user, password):
        return user == "admin" and password == "1234"




#system-------------------------
class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []
        self.admin = Admin()
        self.logged_in = False



    def add_bus(self):
        number = input("Coach number: ")
        route = input("Route: ")
        seats = int(input("Total seats: "))
        self.buses.append(Bus(number, route, seats))
        print("Coach added successfully!")




    def show_buses(self):
        if not self.buses:
            print("\nNo coach available!")
            return
        print("\nCoach List:")
        print("\nCoach List:")
        for bus in self.buses:
            print(bus.number, bus.route, "available seat:", bus.available_seats())










    def book_ticket(self):
        num = input("Enter Coach number: ")
        for bus in self.buses:
            if bus.number == num:
                if bus.book_seat():
                    name = input("Name: ")
                    phone = input("Phone: ")
                    self.passengers.append(Passenger(name, phone, bus))
                    print("\nTicket booking success!")
                    print("Please pay BDT-500")
                else:
                    print("All seats are booked!")
                return
        print("Coach not found!")



    def admin_login(self):
        user = input("Username: ")
        passwrd = input("Password: ")
        if self.admin.login(user, passwrd):
            self.logged_in = True
            print("Logged in successfully!")
            self.admin_menu()
        else:
            print("Wrong credential!")




    def admin_menu(self):
        while self.logged_in:
            print("\n1.Add Bus")
            print("2.View Bus")
            print("3.Logout")
            print("\n")
            selection = input("Select: ")
            if selection == "1":
                self.add_bus()
            elif selection == "2":
                self.show_buses()
            elif selection == "3":
                self.logged_in = False
            else:
                print("Invalid selection!")



    def user_menu(self):
        while True:
            print("\n1.Admin Login")
            print("2.Book Ticket")
            print("3.View Bus")
            print("4.Exit")
            print("\n")
            selection = input("Select: ")

            if selection == "1":
                self.admin_login()
            elif selection == "2":
                self.book_ticket()
            elif selection == "3":
                self.show_buses()
            elif selection == "4":
                break
            else:
                print("Invalid selection!")


# Run
system = BusSystem()
system.user_menu()