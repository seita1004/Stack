from stack import Stack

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
            

