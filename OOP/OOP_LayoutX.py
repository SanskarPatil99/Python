class Arithematic():
    def Addition(self,No1,No2):
        return No1+No2
    def Substraction(self,No1,No2):
        return No1-No2
    

def main():
    obj = Arithematic()
    print(obj.Addition(11,10)) #issue resolved
    print(obj.Substraction(11,10))

if __name__ == "__main__":
    main()
