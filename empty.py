# Program to count total digits in a number using while loop

# Get number from user
num = int(input("Enter a number: "))

count = 0
n = abs(num)  # Handle negative numbers

# If number is 0, it has 1 digit
if n == 0:
    count = 1
else:
    while n > 0:
        n //= 10  # Remove the last digit
        count += 1

print("Total digits:", count)
