number =5
skip_number=5


for i in range(1, 11):
    if i == skip_number:  
       continue   
    print(number,"*", i, "== ",i*number)