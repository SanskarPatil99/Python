from Arithmetic import Addition,Substraction


def main():
    Value1 = int(input("Enter First Number: "))
    Value2 = int(input("Enter Second Number: "))
                   
    Result = Addition(Value1,Value2)
    print("Addition is : ",Result)
    
    Result = Substraction(Value1,Value2)
    print("Substraction is: ",Result)

if __name__ == "__main__":
    main()

