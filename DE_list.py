my_list = [1,2,3,4,5]

# print(my_list[:])

# print(my_list[:3])

# print(my_list[2:])

# print(my_list[-2:])

# print(my_list[:-3])

# print(my_list[::2])             #skip by one 

# my_list.append("yoyo")

# print(my_list)                # add yoyo at last 

# my_list.insert(2,"RAA")

# print(my_list)  

# my_list.pop(1)               # if no value given it will pop from last i.e "6" from list

# print(my_list)

my_list = [1,2,3,4,5,6]

new_list = [i*i for i in my_list if (i%2)==0 if(i!=6)]

print(new_list)