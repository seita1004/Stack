from stack import Stack
    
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

    

