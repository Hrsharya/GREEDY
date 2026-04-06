n=int(input())
mylist=[int(ele) for ele in input().split()]
for i in range(len(mylist)):
    isswap = False
    for j in range (n-i-1):
        if mylist[j]>=mylist[j+1]:
            isswap=True
            temp=mylist[j]
            mylist[j]=mylist[j+1]
            mylist[j+1]=temp
            print(mylist)
            print("_______")
    if isswap==False:
            break
print(mylist)