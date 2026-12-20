def Summation(Values):
    print("Values From Summation Function: ",Values)
    print(len(Values))
    


def main():
    Data = []
   
    size = int(input("Enter Number of elements: "))

    print("Please Enter The elements: ")
    
    for i in range(size):
        No = int(input())
        Data.append(No)

    Summation(Data)



if __name__ == "__main__":
    main()
