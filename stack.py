class Stack:
    def __init__(self, *values, max_limit: int = 0):
        self.stack = list(values)
        if len(self.stack) == 0:
            self.stack: list = []
        self.max_limit = max_limit
        if self.max_limit < 0:
            raise Exception("Invalid Max Limit Must BE positive number.")
    
    def __repr__(self):
        return f"||{self.stack}||"
    
    def __len__(self):
        return len(self.stack)
    
    def push(self, object):
        if self.overflow():
            raise Exception("STACK OVERFLOW")
        else:
            self.stack.append(object)
    
    def underflow(self) -> bool:
        if len(self.stack) == 0:
            return True
        else:
            return False
    
    def overflow(self):
        if self.max_limit == 0:
            return False
        elif self.max_limit > len(self.stack):
            return False
        else:
            return True
    
    def popp(self):
        if self.underflow():
            raise Exception("Stack is empty, can't pop.")
        else:
            return self.stack.pop()
    
    def __iter__(self):
        return iter(self.stack)
    
    def peek(self, indx: int):
        try:
            return self.stack[indx]
        except IndexError:
            raise IndexError
    
    def GiveIndex(self, value):
        if value in self.stack:
            return self.stack.index(value)
        else:
            raise ValueError
    
    def __add__(self, other):
        if isinstance(other, Stack):
            a = self.stack + other.stack
            n = Stack()
            for i in a:
                n.push(i)
            return n
        else:
            return NotImplemented
    
    def __gt__(self, other): return self.stack > other.stack
    def __lt__(self, other): return self.stack < other.stack
    def __eq__(self, other): return self.stack == other.stack
    def __le__(self, other): return self.stack <= other.stack
    def __ge__(self, other): return self.stack >= other.stack

    def __bool__(self):
        return len(self.stack) > 0

