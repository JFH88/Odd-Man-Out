cases = int(input())

for i in range(cases):
    numberOfGuest = int(input())

    guestNumbers = input().split()
    guestNumbers = [int(j) for j in guestNumbers]

    allNumbers = set(guestNumbers)

    for j in allNumbers:
        if guestNumbers.count(j) == 1:
            print(f"Case #{i+1}: {j}")
            break