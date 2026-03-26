#lOOPS
#Member ship opaerator -> in/not in -> o/p->Ture/False
'''
b = [2,3,4,6] #list
print(7 in b)
print(4 in b)
print(4 not in b)
print(7 not in b)
'''
#For Loop

"""
1.for - integer => inc/dec
2.for - string

Syntax of for loop ->integer method -> inc
        1     2                          4
for variable in range(start,stop[n-1],step[inc +]):
        3
    #looping statement
"""
#inc
'''
#1
for i in range(1,6,1):#12345
    print(i)
'''
"""
i=1
i=1+1=2
i=2+1=3
i=3+1=4
i=4+1=5
i=5+1=6->False
"""
#2
'''
for i in range(0,51,5):#0 to 50
    print(i)   

#3
for i in range(40,51):
    print(i) 

#4
for i in range(51):
    print(i) 
'''

'''
Syntax of for loop ->integer method -> dec
        1     2                          4
for variable in range(start,stop[n+1],step[dec -]):
        3
    #looping statement
'''
'''
#   1  2-F          4
for i in range(10,5,-2):#109876 #6-2=4
        #3
    print(i)

'''

'''
#Python demo Tasks
#1.factorial => 5 ,6
5*4*3*2*1 =>120
6*5*4*3*2*1 =>720
'''
'''
n = int(input("Enter Value :")) #5
fact=1
for i in range(1,n+1):#12345
    fact*=i

print("Factorial Value :",fact)
'''
"""
i =1
fact*=1 =1
i=2
fact*=2 =2
i=3
fact*=3 =6
i=4
fact*=4 =24
i=5
fact*=5 =120
"""


#sum of natural value upto 10
'''
n = int(input("Enter Value :")) #5
s=0
for i in range(1,n+1):#12345
    s+=i
print("Sum Value :",s)
'''




















