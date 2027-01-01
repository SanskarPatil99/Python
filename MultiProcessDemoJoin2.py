import time
import multiprocessing

def SumEven(No):
        Sum = 0
        print("Sum Even Thread Started")
        for i in range(2,No,2):
                Sum = Sum + i
        print("Sum of Even Elements: ",Sum)
def SumOdd(No):
        Sum = 0
        print("Sum odd Thread Started")
        for i in range(1,No,2):
                Sum = Sum + i
        print("Sum of odd Elements: ",Sum)

def main():
        print("Main Thread Started")
        start_time = time.perf_counter()

        t1 = multiprocessing.Process(target=SumEven, args=(90000000,))
        t2 = multiprocessing.Process(target=SumOdd,args=(900000000,))

        t1.start()
        t2.start()

        t1.join()
        t2.join()

        End_time = time.perf_counter()

        print(f"Time Required: {End_time-start_time:.4f}")

        print("Main Thread Terminated")
        
if __name__ =="__main__":
        main()
        