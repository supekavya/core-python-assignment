def available_seats(total_seats, booked_seats):
    return [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]

def book_seat(booked_seats, seat):
    if seat in booked_seats:
        return f"Seat {seat} is already booked."
    booked_seats.append(seat)
    return f"Seat {seat} booked successfully."

def cancel_seat(booked_seats, seat):
    if seat in booked_seats:
        booked_seats.remove(seat)
        return f"Seat {seat} canceled successfully."
    return f"Seat {seat} is not booked."


if __name__ == "__main__":
    total_seats = 10
    booked_seats = [2, 5, 7]
    print(book_seat(booked_seats, 3))
    print(cancel_seat(booked_seats, 5))
    print("Available seats:", available_seats(total_seats, booked_seats))
