filename = input("Enter filename:")
try:
    with open(filename,'r') as f:
        content = f.readlines()
        for i in range(3):
            print(content[i])

except FileNotFoundError:
    print("Entered File is not present")
except PermissionError:
    print("No permission to read the given file")

finally:
    print("File Operation Attempted")