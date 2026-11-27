days=int(input("Enter amount of days:"))
highest=0
lowest=0
for i in range(1,days):
    temp=float(input("Enter temperature:"))
    if highest < temp:
        highest=temp
        print(f"highest temperauture {temp}")

    
