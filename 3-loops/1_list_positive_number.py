number = [20,-7,6,-8,-1,30,-4,5,-9,40,-22]
positive_number_count=0
positive_number_list=[]

for num in number:
    if num>0:
        positive_number_count = positive_number_count+1
        positive_number_list.append(num)
        
print(positive_number_count)
print(positive_number_list)