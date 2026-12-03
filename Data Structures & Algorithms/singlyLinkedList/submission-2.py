class ListNode:
    def __init__(self, val = None, nex = None) -> None:
        self.val = val 
        self.nex = nex

class LinkedList:
    
    def __init__(self):
        self.dummy = ListNode() # fake first node
        self.head = self.tail = self.dummy 

    def get(self, index: int) -> int:
        current = self.head.nex # 
        i = 0
        while current:
            if i == index:
                return current.val
            current = current.nex
            i += 1
        return -1


    def insertHead(self, val: int) -> None:
        new = ListNode(val, self.head.nex)
        self.head.nex = new
        if self.tail is self.head:  # list was empty
            self.tail = new

    def insertTail(self, val: int) -> None:
        self.tail.nex = ListNode(val)
        self.tail = self.tail.nex

    def remove(self, index: int) -> bool:
        current = self.head # dummy acts as index = -1
        i = 0
        # traverse the list till index is found, or till running out of valid nodes if index is bigger than the list
        while i < index and current.nex: # real head is head.nex. dummy helps handle edge cases.
            current = current.nex
            i += 1    
        if current and current.nex:
            if current.nex is self.tail: # remove last node
                self.tail = current
            current.nex = current.nex.nex # leap frog the pointer to the next node (above condition handles tail node)
            return True
        return False

    def getValues(self) -> List[int]:
        
        array = [] # empty array, don't need to know size, as we append.
        i = 0
        current = self.head.nex # head is always dummy. real head is head.nex
        while current:
            array.append(current.val)
            current = current.nex
            i += 1
        return array
