class Stack:
    
    def __init__(self):
        self.items = []
        self.size = 0
        
    def push(self, item):
        self.items.append(item)
        self.size += 1
        
    def peek(self):
        if not self.size > 0: return
        return self.items[-1]
        
    def pop(self):
        if not self.size > 0: return
        item = self.items[-1]
        del self.items[-1]
        self.size -= 1
        return item
        
    def is_empty(self):
        if self.size == 0:
            return True
            
        return False