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


#乗り降りの回数 N とエレベーターの重量制限 X
N,X = map(int,input().split())
lift_stack = Stack()
sum_weight = 0

for _ in range(N):
    values = list(input().split())
    action = values[0]

    if action == "ride":
        num = int(values[1])    #エレベーターに乗る人数

        for i in range(2,num+2):
            weight = int(values[i])  #エレベーターに乗る人の体重

            if sum_weight + weight <= X:
                sum_weight += weight
                lift_stack.push(weight)

    if action == "get_off":
        num = int(values[1])    #エレベーターから降りる人数

        for _ in range(num):
            weight = lift_stack.pop()  #エレベーターから降りる人の体重
            sum_weight -= weight

#エレベーターに乗っている人数と合計の体重を出力
print(lift_stack.size())
print(sum_weight)
            

