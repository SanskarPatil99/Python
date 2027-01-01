import threading

def main():
        print("Inside Main: ",threading.get_ident())
        t1 = threading.Thread(target=Demo)
        t1.start()

def Demo():
        print("Inside Demo: ",threading.get_ident())   
    
if __name__ =="__main__":
        main()
        