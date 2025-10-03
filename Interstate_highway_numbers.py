#Interstate highway numbers

print("Enter a Highway Interstate Number: ")
highway_number = int(input())

auxillary = highway_number%100

if (auxillary == 0) or (auxillary == 00):
    print(f'{highway_number} is not a valid interstate highway number.')
elif (highway_number <= 99) and (highway_number%2 == 1):
    print(f'I-{highway_number} is primary, going east/west.')
elif (highway_number <= 99) and (highway_number%2 == 0):
    print(f'I-{highway_number} is primary, going south/north.')
elif (100 <= highway_number <= 999) and (highway_number%2 == 1): 
    print(f'I-{highway_number} is auxillary, serving I-{auxillary}, going east/west.')
elif (100 <= highway_number <= 999) and (highway_number%2 == 0): 
    print(f'I-{highway_number} is auxillary, serving I-{auxillary}, south/north.')
elif (auxillary == 0) or (auxillary == 00):
    print(f'{highway_number} is not a valid interstate highway number.')
    
    
''' 

-------------Sample Output 1-----------------

Enter a Highway Interstate Number: 
230
I-230 is auxillary, serving I-30, south/north.


-------------Sample Output 2:----------------

Enter a Highway Interstate Number: 
80
I-80 is primary, going south/north.


-------------Sample Output 3: ----------------

Enter a Highway Interstate Number: 
135
I-135 is auxillary, serving I-35, going east/west.


'''