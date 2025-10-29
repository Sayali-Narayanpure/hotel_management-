class Booking:
    """Represents a single hotel booking."""

    def __init__(self, booking_id, guest_name, room_no, days, amount):
        self.booking_id = booking_id
        self.guest_name = guest_name
        self.room_no = room_no
        self.days = days
        self.amount = amount

    def __str__(self):
        return f"{self.booking_id} | {self.guest_name} | {self.room_no} | {self.days} | ₹{self.amount}"


class HotelManagementSystem:
    """Main system class for managing hotel bookings."""

    def __init__(self):
        self.bookings = []
        self.next_id = 1

    def add_booking(self):
        print("\n--- Add New Booking ---")
        try:
            name = input("Enter Guest Name: ")
            room = int(input("Enter Room Number: "))
            days = int(input("Enter Number of Days: "))
            amount = float(input("Enter Total Amount: "))
        except ValueError:
            print(" Invalid input for Room Number, Days, or Amount. Please enter valid numbers.\n")
            return

        for b in self.bookings:
            if b.room_no == room:
                print(" Room already booked! Please choose another room.\n")
                return

        booking = Booking(self.next_id, name, room, days, amount)
        self.bookings.append(booking)
        self.next_id += 1
        print("Booking added successfully!\n")

    def view_bookings(self):
        print("\n--- All Bookings ---")
        if not self.bookings:
            print("No bookings found.\n")
            return

        print("ID | Guest Name | Room No | Days | Amount")
        print("-------------------------------------------")
        for booking in self.bookings:
            print(booking)
        print()

    def update_booking(self):
        print("\n--- Update Booking ---")
        try:
            bid = int(input("Enter Booking ID to Update: "))
        except ValueError:
            print(" Invalid input for Booking ID.\n")
            return

        for booking in self.bookings:
            if booking.booking_id == bid:
                print(f"Existing → {booking}")
                try:
                    booking.guest_name = input("Enter New Guest Name: ")
                    booking.room_no = int(input("Enter New Room Number: "))
                    booking.days = int(input("Enter New Number of Days: "))
                    booking.amount = float(input("Enter New Amount: "))
                    print(" Booking updated successfully!\n")
                    return
                except ValueError:
                    print("Update failed: Invalid input for Room Number, Days, or Amount. Original data preserved.\n")
                    return

        print(" Booking ID not found!\n")

    def delete_booking(self):
        print("\n--- Delete Booking ---")
        try:
            bid = int(input("Enter Booking ID to Delete: "))
        except ValueError:
            print(" Invalid input for Booking ID.\n")
            return

        for i, booking in enumerate(self.bookings):
            if booking.booking_id == bid:
                del self.bookings[i]
                print(" Booking deleted successfully!\n")
                return

        print(" Booking ID not found!\n")

    def menu(self):
        while True:
            print("===== HOTEL MANAGEMENT SYSTEM =====")
            print("1. Add Booking")
            print("2. View All Bookings")
            print("3. Update Booking")
            print("4. Delete Booking")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.add_booking()
            elif choice == '2':
                self.view_bookings()
            elif choice == '3':
                self.update_booking()
            elif choice == '4':
                self.delete_booking()
            elif choice == '5':
                print("Thank you! Exiting system...")
                break
            else:
                print("⚠ Invalid choice! Try again.\n")


if __name__ == "__main__":
    hotel = HotelManagementSystem()
    hotel.menu()

