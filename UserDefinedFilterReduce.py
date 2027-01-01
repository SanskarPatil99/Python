def CheckEven(No):
    return(No%2==0)

def Increment(No):
    return No+1
def Addition(a,b):
    return a+b


def filterX(Task,Elements):
    result = []

    for no in Elements:
        Ret = Task(no)

        if(Ret==True):
            result.append(no)
        
        return result

def MapX(Task,Elements):
    result = []

    for no in Elements:
        Ret = Task(no)

        result.append(Ret)

    return result
#3,5,7,9
def ReduceX(Task,Elements):
    Ret = 0
    for no in Elements:
        Ret = Task(Ret,no)
        return Ret


def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input Data: ",Data);

    FData = list(filterX(CheckEven,Data))
    print("Data After Filter: ",FData)

    MData = list(MapX(Increment,Data))
    print("Data After Map: ",MData)

    RData = list(ReduceX(Addition,Data))
    print("Data After Reduce: ",RData)

if __name__ == "__main__":
    main()