#python Demo.py --h
#python Demo.py --u
import sys

def main():
        if(len(sys.argv)==1):
                print("Unable to Procced")
                print("Use --h for Getting Help")
                print("Use --u for getting Usage of Automation Script")
                return
        if(len(sys.argv)!=3):
                print("Inavlid no of Arguments")
                return
       
        No1=int(sys.argv[1])
        
        No2=int(sys.argv[2])

        Ans = No1/No2

        print("Division is: ",Ans)


if __name__ =="__main__":
         main()