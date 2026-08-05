num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
exponentiation = num1 ** num2

if num2 != 0:
    division = num1 / num2
    floor_division = num1 // num2
    modulus = num1 % num2
else:
    division = floor_division = modulus = None

print("\n----- Results -----")
print(f"{num1} + {num2} = {addition}")
print(f"{num1} - {num2} = {subtraction}")
print(f"{num1} * {num2} = {multiplication}")

if num2 != 0:
    print(f"{num1} / {num2} = {division}")
    print(f"{num1} // {num2} = {floor_division}")
    print(f"{num1} % {num2} = {modulus}")
else:
    print(f"{num1} / {num2} = Undefined (division by zero)")
    print(f"{num1} // {num2} = Undefined (division by zero)")
    print(f"{num1} % {num2} = Undefined (division by zero)")

print(f"{num1} ** {num2} = {exponentiation}")
