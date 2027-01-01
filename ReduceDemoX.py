from functools import reduce
CheckEven=lambda No:(No%2==0)
Map = lambda No:No+1
<<<<<<< HEAD
    return No+1
def Addition(A,B):
    return (A+B)
=======
Addition =lambda A,B:(A+B)
>>>>>>> ae13ac1 (Python Application)



def main():
    Data = [1,2,3,4,5,6]
    
    print("Input Data: ",Data)
    
    FData = list(filter(CheckEven,Data))
    
    print("Data After Filter: ",FData)

    MData = list(map(Increment,FData))

    print("Data After Map: ",MData)

    RData = list(reduce(Addition,MData))

    print("Data After Reduce: ",RData)

    

if __name__ == "__main__":
    main()