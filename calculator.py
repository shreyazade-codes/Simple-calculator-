print("Simple Calculator")
#python program tu calculate entered numbers 
num1= float(input("Enter first number: "))
num2= float(input("Enter second number: "))
#select the operation and entered the choice
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = input("Choose operation (1/2/3/4): ")

if choice == '1':
#calculate the sum and print result
    print("Result:", num1+ num2)

elif choice == '2':
#calculate the subtraction and print result
    print("Result:", num1 - num2)

elif choice == '3':
#calculate the multiplication and print result 
    print("Result:", num1 * num2)

elif choice == '4':
#calculate the division and print result 
    print("Result:", num1 / num2)

else:
    print("Invalid choice")