# def my_fun(x):
    
#     if (x>10):
#         print("yoyo greater")
#     else :
#         print("yoyo lesser")    

#     return x    

# return_val = my_fun(11)
# print(return_val)

# ------------------------------------------------------------

# def my_fun(x1,x2):             #two parameters
#     return x1,x2

# return_val = my_fun(11,12)
# print(return_val)

# ------------------------------------------------------------



# def my_fun(x1,x2=14):   #2nd parameter is define by default , id there is no second parameter passed
#     return x1,x2

# return_val = my_fun(1,5)        #fun( ,13) is not possibel , pehele value empty nh reh sakhte
# print(return_val)

# ------------------------------------------------------------



# def my_fun(*x):                 # *x can store n values
#     print(x)                    #converts it into tuple 

# my_fun(1,2,3,4,5,6,7,8)

#--------------------------------------------------------


# def my_fun(**x):                 # **x can store n values and key , Now it is a Dicinoary
#     print(x)  
#     print(x.keys())                  

# my_fun(a=1,b=2,c=3)


#--------------------------------------------------------


addition = lambda x,y : x+y

var = addition(10,20)
print(var)