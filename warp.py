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

N,K = map(int,input().split())

#j回目の移動をマスiからおこなう場合、その移動先はマス map[i][j] となる。
to_map = [
    list(map(int,input().split())) for _ in range(N)
]

#to_mapの値は1から始まるので、0から始まるように-1する
for i in range(N):
    for j in range(K):
        #to_map[i][j]が-1のときはワープがないことを表すので、-1のままにする
        if to_map[i][j] != -1:
            to_map[i][j] -= 1

pre_stack = Stack() #ワープ前の位置を保存するスタック

now = 0    #現在の位置

for i in range(K):
    #to_map[now][i]が-1のときはワープがないことを表すので、ワープ前の位置に戻る
    if to_map[now][i] == -1:    
        now = pre_stack.pop()
    else:
        pre_stack.push(now) #ワープ前の位置をスタックに保存する
        now = to_map[now][i]    #ワープする

    print(now+1)

