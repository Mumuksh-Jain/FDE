def calculate(userInput,Num1,Num2):
    match userInput:
        case "1":
            return add(Num1,Num2)
        case "2":
            return sub(Num1,Num2)
        case "3":
            return mul(Num1,Num2)
        case "4":
            return div(Num1,Num2)
        case "5":
            return mod(Num1,Num2)
        case _:
            raise ValueError("Invalid Choice")

def add(Num1,Num2):
    return Num1+Num2

def sub(Num1,Num2):
    return Num1-Num2

def mul(Num1,Num2):
    return Num1*Num2

def div(Num1,Num2):
    if Num2==0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return Num1/Num2

def mod(Num1,Num2):
    if Num2==0:
        raise ZeroDivisionError
    return Num1%Num2
def main():
    while True:
        print("=====CLI BASED CALCULATOR FOR COMPANY=====\n")
        print("Choose number for which operation you want to perform \n 1.Addition\n" 
        "2.Subtraction\n"
        "3.Multiplication\n"
        "4.Division\n"
        "5.Modulo\n" 
        "Enter exit to close the calculator")

        userInput=input("Enter your choice :").strip()
        if userInput.lower()=="exit":
            print("You have successfully closed the calculator")
            break
        try:
            print("Enter the numbers\n")
            Num1=float(input("Enter your number1:"))
            Num2=float(input("Enter your number2:"))
        
            result = calculate(userInput,Num1,Num2)    
            print(f"Result :{result} ")  
        except ValueError as e:
            print(f"Error:{e}")    
        except ZeroDivisionError as e:
            print(f"Calculation error: {e}")    
if __name__=="__main__":
    main()


