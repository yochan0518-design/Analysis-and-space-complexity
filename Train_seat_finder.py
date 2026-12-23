def Find_seats(seats, target_seat):
    """Binary search for target_seat in a sorted list of seats.

    Returns (found_index, checks) where found_index is the index in seats
    (or -1 if not found) and checks is how many loop comparisons were made.
    """
    low = 0
    high = len(seats) - 1
    checks = 0

    while low <= high:
        checks = checks + 1
        mid = (low + high) // 2
        mid_seat = seats[mid]

        if mid_seat == target_seat:
            return mid, checks
        elif mid_seat < target_seat:
            low = mid + 1
        else:
            high = mid - 1

    return -1, checks


# Example sorted list of available train seat numbers
available_seats = [1, 2, 5, 8, 12, 14, 19, 23, 28, 34, 40, 45, 52, 60, 75]

print("Sorted available train seats:", available_seats)
print()

for sample_seat in [1, 23, 75, 17]:
    index, checks = Find_seats(available_seats, sample_seat)
    if index != -1:
        print(f"Seat {sample_seat}: found at position {index} in {checks} check(s)")
    else:
        print(f"Seat {sample_seat}: not available after {checks} check(s)")

print()
try:
    raw = input("Enter a seat number to search for (or press Enter to finish): ").strip()
except EOFError:
    raw = ""

if raw:
    try:
        wanted = int(raw)
        index, checks = Find_seats(available_seats, wanted)
        if index != -1:
            print(f"Seat {wanted} is available at index {index} (found in {checks} check(s)).")
        else:
            print(f"Seat {wanted} is not in the available list (checked {checks} time(s)).")
    except ValueError:
        print("Please enter a whole number for the seat.")
