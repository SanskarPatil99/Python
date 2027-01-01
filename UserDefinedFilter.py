def CheckEven(No):
    return(No%2==0)

def filterX(Task,Elements):
    result = []

    for no in Elements:
        Ret = Task(no)

        if(Ret==True):
            result.append(no)
        
        return result

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data: ",Data)

    FData = list(filterX(CheckEven,Data))

    print("Data After Filter: ",FData)

if __name__ == "__main__":
    main()