def main():
        Ans=0
        try:
        
            No1=int(input("Enter First Number: "))
            
            No2=int(input("Enter Second Number: "))

            Ans = No1/No2
        
        except ZeroDivisionError:
            print("Unable to Divide by Zero")
        except ValueError:
              print("Unable to Divide by Non Integer Value")
        
        else:
            print("Division is: ",Ans)
        finally:
              print("Inside Finally Block")


if __name__ =="__main__":
         main()