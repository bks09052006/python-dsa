class Node:
  def __init__(self,data=None,next=None,prev=None):
    self.data=data
    self.next=next
    self.prev=prev

class Linkedlist:
  def __init__(self):
    self.head=None
    self.tail=None

  def print_forward(self):
    if self.head is None:
      print("the linked is empty")
      return

    itr=self.head
    lstr=''
    while itr:
      lstr+=str(itr.data) + ' <--> ' if itr.next else str(itr.data)
      itr=itr.next
    print(lstr)

  def print_backward(self):
    if self.tail is None:
      print("the linked is empty")
      return

    itr=self.tail
    lstr=''
    while itr:
      lstr+=str(itr.data) + ' <--> ' if itr.prev else str(itr.data)
      itr=itr.prev
    print(lstr)

  def insert_at_begining(self,data):
    if self.head is None:
      node=Node(data,None,None)
      self.head=None
      self.tail=None
      return

    node=Node(data,self.head,None)
    self.head=node
    self.head.prev=node

  def insert_at_end(self,data):
    if self.head is None:
      node = Node(data, None, None)
      self.head = node
      self.tail = node
      return
      
    last=self.tail
    node=Node(data,None,last)
    last.next=node
    self.tail=node
    
  def length(self):
    count=0
    itr=self.head
    while itr:
      count+=1
      itr=itr.next
    return count

  def insert_at(self,index,data):
    if index<0 or index>self.length():
      raise Exception("invalid index")
    if index==0:
      self.insert_at_begining(data)
      return
    count=0
    itr=self.head
    while itr:
      if count==index - 1:
        node=Node(data,itr.next)
        itr.next=node
        break
      itr=itr.next
      count+=1

  def insert_values(self,data_list):
    self.head=None
    self.tail=None
    for data in data_list:
      self.insert_at_end(data)

if __name__=='__main__':
   
