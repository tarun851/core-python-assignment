def ticket(total_seats, booked_seats):
    available_seats = [x for x in range(1, total_seats + 1) if x not in booked_seats]

    while True:
        print("\nSelect Option:\n1. Book Seat\n2. Cancel Seat\n3. Show Seats\n4. Exit")
        choice = int(input("Enter your choice: "))
        match choice:
            case 1:
                book_seat = int(input("Enter seat number to book: "))
                if book_seat in booked_seats:
                    print("Seat already booked.")
                elif book_seat > total_seats or book_seat < 1:
                    print("Invalid seat number.")
                else:
                    booked_seats.append(book_seat)
                    available_seats.remove(book_seat)
                    print(f"Seat {book_seat} booked successfully.")

            case 2:
                cancel_seat = int(input("Enter seat number to cancel: "))
                if cancel_seat in booked_seats:
                    booked_seats.remove(cancel_seat)
                    available_seats.append(cancel_seat)
                    available_seats.sort()
                    print(f"Seat {cancel_seat} cancelled successfully.")
                else:
                    print("Seat not booked yet.")

            case 3:
                print(f"\nBooked Seats: {sorted(booked_seats)}")
                print(f"Available Seats: {sorted(available_seats)}")

            case 4:
                print("Exiting booking system...")
                break

            case _:
                print("Invalid option. Try again.")

    return available_seats
a=int(input("total seats="))
b=input("enter , seperated booked seats")
c=[int(x) for x in b.split(",")]
ticket(a,c)