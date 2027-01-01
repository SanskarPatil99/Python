import time

def SumEven(No):
        Sum = 0
        for i in range(2,No,2):
                Sum = Sum + i
        print("Sum of Even Elements: ",Sum)
def SumOdd(No):
        Sum = 0
        for i in range(1,No,2):
                Sum = Sum + i
        print("Sum of odd Elements: ",Sum)

def main():
        start_time = time.perf_counter()
        SumEven(900000000)
        SumOdd(10000000)
        End_time = time.perf_counter()

        print(f"Time Required: {End_time-start_time:.4f}")
        
if __name__ =="__main__":
        main()
        