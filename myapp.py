# Voting eligibility checker

age = int(input("Enter your age: "))

if age < 1:
    print("Invalid age")
elif age < 18:
    print("Not eligible to vote")
else:
    print("Eligible to vote")