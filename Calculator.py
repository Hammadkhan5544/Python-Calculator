num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
calculator = int(input("Enter the number, 1st: +, 2nd: -, 3rd: *, 4th: / "))

match calculator:
    case 1:
        result = print(num1 + num2);
    case 2:
        result = print(num1 - num2);
    case 3: 
        result = print(num1 * num2);
    case 4:
        result = print(num1/num2);