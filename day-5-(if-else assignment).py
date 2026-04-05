# -------------------------------
# 1) Check number is Zero or Non-Zero
# -------------------------------
num = int(input("Enter a number: "))

if num == 0:
    print("Zero")
else:
    print("Non-Zero")


# -------------------------------
# 2) Check number is Positive or Negative
# -------------------------------
num = int(input("\nEnter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# -------------------------------
# 3) Check number is Even or Odd
# -------------------------------
num = int(input("\nEnter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# -------------------------------
# 4) Check Voting Eligibility
# -------------------------------
age = int(input("\nEnter your age: "))

if age >= 18:
    print("Eligible for voting")
else:
    print("Not eligible for voting")


# -------------------------------
# 5) Check Divisible by 3 or Not
# -------------------------------
num = int(input("\nEnter a number: "))

if num % 3 == 0:
    print("Divisible by 3")
else:
    print("Not divisible by 3")


# -------------------------------
# 6) Check Divisible by both 3 and 5
# -------------------------------
num = int(input("\nEnter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")


# -------------------------------
# 7) Find Bigger Number Among Two Numbers
# -------------------------------
a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("First number is greater")
elif b > a:
    print("Second number is greater")
else:
    print("Both numbers are equal")
