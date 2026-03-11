class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    if(head == None):
        head = newNode
    else:
        newNode.next = head
        head = newNode
        
def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end=" -> ")
        current = current.next
        
def insertNodeAtTheEnd(data):
    newNode = Node(data)
    global head
    
    if(head == None):
        head = newNode
    else:
        current = head 
        while(current.next  != None):
            current = current.next
        current.next = newNode
        
def insertNodeAfterGivenNode(data, node):
    newNode = Node(data)
    global head
    
    if(head == None):
        head = newNode
    else:
        current = head.next
        prev = head
        
        while(prev.data != node):
            prev = current 
            current = current.next
            
            if(current == None):
                print("The node does not exist")
                return
            
    newNode.next = current 
    prev.next = newNode

node1 = Node('Buksan mo by Willie Revillame')
head = node1

insertNodeAtTheBeginning('Ale by The Bloomfields')

insertNodeAtTheEnd('About You by 1975')

insertNodeAfterGivenNode('Blue by Yung Kai', 'Buksan mo by Willie Revillame')
traverseLinkedList()