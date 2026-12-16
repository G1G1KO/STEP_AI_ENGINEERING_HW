num = int(input("Enter a number: "))

is_positive = num > 0
is_negative = num < 0
is_zero = num == 0
is_even = (num % 2) == 0
is_odd = (num % 2) != 0

print("Positive:", is_positive)
print("Negative:", is_negative)
print("Zero:", is_zero)
print("Even:", is_even)
print("Odd:", is_odd)