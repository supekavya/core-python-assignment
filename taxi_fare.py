BASE_FARE = 50
FARE_PER_KM = 10

def calculate_fare(distance):
    return BASE_FARE + (distance * FARE_PER_KM)

def total_fares(trips):
    fares = [calculate_fare(d) for d in trips]
    total = sum(fares)
    return fares, total


if __name__ == "__main__":
    trips = [5, 10, 3]
    fares, total = total_fares(trips)
    for idx, fare in enumerate(fares, start=1):
        print(f"Trip {idx}: ${fare}")
    print("Total Fare:", f"${total}")
