from MarvellousTools import *

def CheckEven(No):
    return(No%2==0)

def Increment(No):
    return No+1
def Addition(a,b):
    return a+b




def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input Data: ",Data)

    FData = filterX(CheckEven,Data)
    print("Data After Filter: ",FData)

    MData = MapX(Increment,FData)
    print("Data After Map: ",MData)

    RData = ReduceX(Addition,MData)
    print("Data After Reduce: ",RData)

if __name__ == "__main__":
    main()