# Sum of Even Numbers 

num = int(input("Enter a Positive Integer: "))

sum = 0

for i in range(num+1):
    if i % 2 == 0:
        sum += i

print(f"The sum of even numbers from 1 to {num} is: {sum}")