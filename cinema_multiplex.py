import numpy as np

class CinemaMultiplex:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.seats = np.zeros((rows, cols), dtype=int)
        self.row_prices = self._generate_prices()

    def _generate_prices(self):
        prices = np.full(self.rows, 150)
        prices[:2] = 300
        prices[-2:] = 100
        return prices

    def display_seating_chart(self):
        print("\n" + "="*30)
        print("         SCREEN THIS WAY")
        print("="*30)
        
        for r in range(self.rows):
            row_display = []
            for c in range(self.cols):
                if self.seats[r, c] == 0:
                    row_display.append("[O]")
                else:
                    row_display.append("[X]")
            print(f"Row {r+1:02d} (Rs.{self.row_prices[r]}): " + " ".join(row_display))
        print("="*30 + "\n")

    def book_ticket(self, row, col):
        r_idx = row - 1
        c_idx = col - 1
        
        if r_idx < 0 or r_idx >= self.rows or c_idx < 0 or c_idx >= self.cols:
            print("\nError: Invalid seat selection. Please try again.")
            return

        if self.seats[r_idx, c_idx] == 1:
            print("\nSorry, this seat is already booked.")
        else:
            self.seats[r_idx, c_idx] = 1
            price = self.row_prices[r_idx]
            print(f"\nSuccess! Seat booked. Total charge: Rs. {price}")

    def cancel_ticket(self, row, col):
        r_idx = row - 1
        c_idx = col - 1

        if r_idx < 0 or r_idx >= self.rows or c_idx < 0 or c_idx >= self.cols:
            print("\nError: Invalid seat selection.")
            return

        if self.seats[r_idx, c_idx] == 0:
            print("\nError: This seat is not currently booked.")
        else:
            self.seats[r_idx, c_idx] = 0
            print("\nSuccess: Booking cancelled. Refund initiated.")

    def display_analytics(self):
        total_seats = self.rows * self.cols
        booked_seats = np.sum(self.seats)
        available_seats = total_seats - booked_seats
        occupancy_rate = (booked_seats / total_seats) * 100
        
        revenue_matrix = self.seats * self.row_prices[:, np.newaxis]
        current_revenue = np.sum(revenue_matrix)

        print("\n--- Multiplex Analytics Dashboard ---")
        print(f"Total Capacity:    {total_seats}")
        print(f"Seats Booked:      {booked_seats}")
        print(f"Seats Available:   {available_seats}")
        print(f"Occupancy Rate:    {occupancy_rate:.2f}%")
        print(f"Current Revenue:   Rs. {current_revenue}")
        print("-------------------------------------\n")

def main():
    cinema = CinemaMultiplex(8, 10)
    
    while True:
        print("\nWelcome to the Smart Cinema Booking System")
        print("1. View Seating Chart")
        print("2. Book a Ticket")
        print("3. Cancel a Ticket")
        print("4. View Live Analytics")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            cinema.display_seating_chart()
            
        elif choice == '2':
            try:
                r = int(input("Enter Row Number: "))
                c = int(input("Enter Seat Number: "))
                cinema.book_ticket(r, c)
            except ValueError:
                print("\nError: Please enter valid numbers.")
                
        elif choice == '3':
            try:
                r = int(input("Enter Row Number to cancel: "))
                c = int(input("Enter Seat Number to cancel: "))
                cinema.cancel_ticket(r, c)
            except ValueError:
                print("\nError: Please enter valid numbers.")
                
        elif choice == '4':
            cinema.display_analytics()
            
        elif choice == '5':
            print("\nShutting down the system. Have a great day!")
            break
            
        else:
            print("\nInvalid choice. Please select an option from 1 to 5.")

if __name__ == "__main__":
    main()