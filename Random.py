import random,math


choices=[]
choice= input("write a choice or type q to quit")
while choice != 'q':
    choices.append(choice)
    choice = input("write a choice or type q to quit")
    if len(choice)>0:
        num=random.randint(0,len(choices)-1)
        print(choices[num])
luckynumber= random.randint(0,10)
sqr=math.sqrt(luckynumber)
print(luckynumber)
print(sqr)
print(math.exp(sqr))

