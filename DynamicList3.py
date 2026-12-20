def main():
    Data = []
   
    size = int(input("Enter Number of elements: "))

    print("Please Enter The elements: ")
    
    for i in range(size):
        No = int(input())
        Data.append(No)

    Sum =0
    for x in Data:
        Sum = Sum + x
    print("Summation of Numbers is: ",Sum)
    



if __name__ == "__main__":
    main()
