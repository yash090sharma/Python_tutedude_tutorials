def check_age(age):
    if age<1 or age>120:
        raise ValueError("Age must be between 1 and 120")
    else:
        print(f"Entered Age:{age}")


try:
    age_input = int(input("Enter Age:"))
    check_age(age_input)

except ValueError as V:
    print(f"ValueError:{V}")