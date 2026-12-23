# Secret PIN Code

user_password = "1234"
counter = 1

while counter <= 3:

    user_input = input("Enter PIN Code (example: 1234): ")

    if counter == 3:
        print("Card Blocked")
        break
    if user_password == user_input:
        print("Access granted!") 
        break
    if counter < 3:
        tries = 3 - counter
        print(f"Incorrect PIN. Remaining attempts {tries}")
        counter += 1
        continue