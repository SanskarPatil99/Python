def Addition(No1,No2):
        Result = None
        Result = No1+No2
        return Result

def main():
        Ans = Addition(11,21)
        print("Addition is: ",Ans)

        Ans = Addition(10.2,11.5)
        print("Addition is : ",Ans)

        Ans = Addition("Jay","Ganesh")
        print(Ans)
        
if __name__ == "__main__":
        main()