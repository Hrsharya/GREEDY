def mysort(e):
    return e[1]
def sched(meeting):
    meeting.sort(key=mysort)
    count=0
    curr=-1
    arr=[]
    for i,j in meeting:
        print(i,j)
        if curr==-1:
            count+=1
            curr=j
            print (count)
            arr.append([i,j])
            continue
        if i>curr:
            print(count)
            count+=1
            curr=j
            print(count)
            arr.append([i,j])
            print(arr)
    return count
    
meeting=[[1,2],[2,3],[3,4]]
print(sched(meeting))

