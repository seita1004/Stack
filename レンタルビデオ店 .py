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
    
video_stack = Stack()
    
#開店時に棚にあるビデオの個数 
N = int(input())

#開店時に棚にあるビデオの管理番号が末尾から順に与えられる
for _ in range(N):
    ref_num = int(input())
    video_stack.push(ref_num)

#与えられる貸出・返却の回数
K = int(input())
orders = [input().split() for _ in range(K)]

for order in orders:
    if order[0] == "rent":
        video_stack.pop()
    elif order[0] == "return":
        ref_num = int(order[1])
        video_stack.push(ref_num)

#棚にあるビデオの管理番号を先頭から順に出力する
video_stack.print_from_top()

    

