CheckEven = lambda No: (No % 2 == 0)
Increment = lambda No: No + 1
Addition = lambda a, b: a + b


def filterX(Task, Elements):
    result = []

    for no in Elements:
        if Task(no):
            result.append(no)

    return result          # outside the loop


def MapX(Task, Elements):
    result = []

    for no in Elements:
        result.append(Task(no))

    return result


def ReduceX(Task, Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret, no)

    return Ret             # outside the loop


def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8, 9]

    print("Input Data: ", Data)

    FData = filterX(CheckEven, Data)
    print("Data After Filter: ", FData)

    MData = MapX(Increment, FData)
    print("Data After Map: ", MData)

    RData = ReduceX(Addition, MData)   # no list(), this is a number
    print("Data After Reduce: ", RData)


if __name__ == "__main__":
    main()