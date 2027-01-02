class Arithematic():
    def __init__(self,A,B):
        self.No1 = A
        self.No2 = B
    
    def Addition(self):
        return self.No1 +  self.No2
    def Substraction(self):
        return self.No1-self.No2
    

def main():
    obj1 = Arithematic(11,10)
    print(obj1.Addition()) 
    print(obj1.Substraction())

    obj2 = Arithematic(31,20)
    print(obj2.Addition())
    print(obj2.Substraction())

if __name__ == "__main__":
    main()
