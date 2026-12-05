class Node:
  def __init__(self,data=None,next=None):
    self.data=data
    self.next=next

class Linkedlist:
  def __init__(self):
    self.head=None

  def print(self):
    if self.head is None:
      print("the linked is empty")
      return

    itr=self.head
    lstr=''
    while itr:
      lstr+=str(itr.data) + ' --> ' if itr.next else str(itr.data)
      itr=itr.next
    print(lstr)

  def insert_at_begining(self,data):
    node=Node(data,self.head)
    self.head=node

  def insert_at_end(self,data):
    if self.head is None:
      self.head = Node(data,None)
      return
    itr=self.head
    while itr.next:
      itr=itr.next
    itr.next=Node(data,None)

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

  def remove_at(self,index,):
    if index<0 or index>=self.length():
      raise Exception("invalid index")
    if index==0:
      self.head=self.head.next
      return
    count=0
    itr=self.head
    while itr:
      if count==index - 1:
        itr.next=itr.next.next
        return
      itr=itr.next
      count+=1

  def insert_values(self,data_list):
    self.head=None
    for data in data_list:
      self.insert_at_end(data)

  def insert_after_value(self, data_after, data_to_insert):
    if self.head is None:
      return
    itr=self.head
    while itr:
      if itr.data==data_after:
        node=Node(data_to_insert,itr.next)
        itr.next=node
        return
      itr=itr.next

  def remove_by_value(self, data):
    if self.head is None:
      return
    if self.head.data==data:
      self.head=self.head.next
      return
    prev=None
    itr=self.head
    while itr:
      if itr.data==data:
         prev.next=itr.next
         return
      prev=itr
      itr=itr.next
 

if __name__=='__main__':
