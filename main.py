def circumference_function(radius):
    return 2 * 3.14 * radius

def area_function(radius):
    return 3.14 * radius ** 2

print("Which one do you want to calculate?")
print("1. Circumference")
print("2. Area")

choice = int(input("Enter your choice (1 or 2): "))
num = int(input("Enter the radius of the circle: "))

if choice == 1:
    print("Circumference of the circle is: ", circumference_function(num))
elif choice == 2:
    print("Area of the circle is: ", area_function(num))
else:
    print("Invalid choice!")