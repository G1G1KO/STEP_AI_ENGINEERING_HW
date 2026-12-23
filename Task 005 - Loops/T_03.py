# Text Filter — Skip Digits

var_str = input("Enter a String (Number & Chars): ")

for c in var_str:
    if not c.isdigit():
        print(c, end='')
        