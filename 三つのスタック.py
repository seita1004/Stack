class Stack():
    def __init__(self):
        self._stack = []

    def push(self,x):
        self._stack.append(x)

    def pop(self):
        if self.is_empty():
            return None
        
        return self._stack.pop()

    def is_empty(self):
        return len(self._stack) == 0     #スタックが空ならTrueを返す
    
    def size(self):
        return len(self._stack)
    
    def print_from_top(self):
        if not self.is_empty():
            for i in range(self.size()-1,-1,-1):
                print(self._stack[i])
    
#与えられる指示の回数 
N = int(input())

s_1 = Stack()
s_2 = Stack()
s_3 = Stack()

#三つのスタックを格納したリスト
S = [s_1,s_2,s_3]

for _ in range(N):
    orders = input().split()

    if orders[0] == "push":
        s_num = int(orders[1]) - 1
        push_num = int(orders[2])

        S[s_num].push(push_num)
    
    elif orders[0] == "pop":
        s_num = int(orders[1]) - 1
        S[s_num].pop()

#スタックの内容を出力
#enumarate関数を使って、スタックの番号と内容を出力する
for idx, s in enumerate(S, start=1):
    print(f"stack{idx}")
    s.print_from_top()




    