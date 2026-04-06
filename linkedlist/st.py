class node:
    def __init__(self,value):
        self.val=value
        self.next=None
"""head=node(1)
head.next=node(2)
head.next.next=node(3)

print(head.val)
print(head.next.next.val)"""
class linklist:
    def __init__(self):
        self.head=None
    def printLinkedlist (self):
        temp= self.head
        while temp!=None:
            print(temp.val,end="")
            temp=temp.next
    def list(self,value):
        if self.head==None:
            self.head=node(value)
            return
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        temp.next=node(value)
Link=linklist() 
Link.list(1)
Link.list(3)
Link.list(2)
Link.list(5)
Link.list(7)
Link.printLinkedlist()