from stack import Stack
    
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




    