def Area(Radius,Pi):
    Result = None
    Result = Pi*Radius*Radius
    return Result

def main():
    Ans= Area(10.5,3.14)
    print("Radius of Circle is: ",Ans)

    Ans= Area(Pi=3.14,Radius=10.5)
    print("Radius of Circle is: ",Ans)
    
if __name__ == "__main__":
    main()