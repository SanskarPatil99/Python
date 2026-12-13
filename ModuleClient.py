import Arithmetic


def main():
    Value1 = int(input("Enter First Number: "))
    Value2 = int(input("Enter Second Number: "))
                   
    Result = Arithmetic.Addition(Value1,Value2)
    print("Addition is : ",Result)
    
    Result = Arithmetic.Substraction(Value1,Value2)
    print("Substraction is: ",Result)

if __name__ == "__main__":
    main()

