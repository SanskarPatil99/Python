import multiprocessing
import os

def SumEven():
       
        print("Sum Even Process Started with PID: ",os.getppid())
        print("PID of parent of Sum of Even is: ",os.getppid())
        
def SumOdd():
       
        print("Sum Odd Process Started with PID: ",os.getppid())
        print("PID of parent of Sum of Odd is: ",os.getppid())

def main():
        print("Main Process Started with PID: ",os.getpid())
        print("PID Parent Process of main Process is: ",os.getppid())
       
        t1 = multiprocessing.Process(target=SumEven)
        t2 = multiprocessing.Process(target=SumOdd)

        t1.start()
        t2.start()

        t1.join()
        t2.join()

       
        

        print("Main Process Terminated")
        
if __name__ =="__main__":
        main()
        