def CheckEven(No):
    return(No%2==0)

def main():
    Data = [1,2,3,4,5,6]
    
<<<<<<< HEAD
    print("Input Data: ",Data)
    FData = list(filter(CheckEven,Data))
=======
    
    print("Input Data: ",Data)
    
    FData = list(filter(CheckEven,Data))
    
>>>>>>> ae13ac1 (Python Application)
    print("Data After Filter: ",FData)

if __name__ == "__main__":
    main()