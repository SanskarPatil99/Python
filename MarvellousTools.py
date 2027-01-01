def filterX(Task, Elements):
    result = []

    for no in Elements:
        if Task(no):
            result.append(no)

    return result          # aligned with "for"


def MapX(Task, Elements):
    result = []

    for no in Elements:
        result.append(Task(no))

    return result


def ReduceX(Task, Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret, no)

    return Ret             # aligned with "for"