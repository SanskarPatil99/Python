Age = int(input("Enter Your Age: "))

if((Age>=0) and (Age<=10)):
    print("The Entry is Free")
elif((Age>10) and (Age<=40)):
    print("The Ticket Price is :1000 Rupees")
elif((Age>40) and (Age<=65)):
    print("The Ticket Price is :700 Rupees")
else:
    print("The Ticket Price is :500 Rupees")
