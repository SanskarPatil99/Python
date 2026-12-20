import MarvellousList
def main():
    Data = []
   
    size = int(input("Enter Number of elements: "))

    print("Please Enter The elements: ")
    
    for i in range(size):
        No = int(input())
        Data.append(No)

    Answer = MarvellousList.Summation(Data)
    print("Summation of Numbers is: ",Answer)


    
if __name__ == "__main__":
    main()
