from stack import Stack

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

