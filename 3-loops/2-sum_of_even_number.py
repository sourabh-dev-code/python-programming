number =10
sum_count=0
even_num=[]

for i in range(1, number+1):
    if i%2==0:
        sum_count =sum_count + 1
        even_num.append(i)
        
print(sum_count)
print(even_num)
