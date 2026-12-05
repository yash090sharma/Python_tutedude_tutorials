try:
    numerator = int(input("Numerator:"))
    denominator = int(input("Denominator:"))
    output = numerator/denominator

except ValueError as ex:
    print(ex)

except ZeroDivisionError as ex:
    print(ex)

else:
    print(output)

finally :
    print("Operation Complete")