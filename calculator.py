print("-----------Calculator Application-----------")
def add(nums):
    print("The sum is:", sum(nums))

def subtract(nums):
    result = nums[0]
    for n in nums[1:]:
        result -= n
    print("The difference is:", result)

def multiply(nums):
    result = 1
    for n in nums:
        result *= n
    print("The product is:", result)

def divide(nums):
    result = nums[0]
    for n in nums[1:]:
        if n == 0:
            print("Error: Division by zero!")
            return
        result /= n
    print("The result of division is:", result)

while True:
    n = int(input("\nEnter number of inputs: "))
    if n <= 0:
        print("Number of inputs must be at least 1.")
        continue

    numbers = []
    for i in range(n):
        num = float(input(f"Enter number {i + 1}: "))
        numbers.append(num)

    print("\nSelect operation to perform:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    op = int(input("Enter your choice (1-5): "))

    if op == 1:
        add(numbers)
    elif op == 2:
        subtract(numbers)
    elif op == 3:
        multiply(numbers)
    elif op == 4:
        divide(numbers)
    elif op == 5:
        print("Exiting the calculator. Goodbye!")
        break
    else:
        print("Invalid operation. Please choose between 1 and 5.")
