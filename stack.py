class Stack:
    def __init__(self):
        self._stack = []

    def push(self,x):
        #要素xをスタックに積む
        self._stack.append(x)

    def pop(self):
        #スタックが空ならエラーがでしまうのでNoneを返す
        if self.is_empty():
            return None
        
        return self._stack.pop()
    
    def top(self):
        #スタックが空ならエラーが出てしまうのでNoneを返す
        if self.is_empty():
            return None
        
        return self._stack[-1]
    
    def is_empty(self):
        #[]のような空のスタックのときは要素数は０として数えられる
        return len(self._stack) == 0
        
    def size(self):
        return len(self._stack)
    
    def print_from_top(self):
        if not self.is_empty():
            for i in range(self.size()-1,-1,-1):
                print(self._stack[i])


