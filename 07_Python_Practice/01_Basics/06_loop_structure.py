import time
for i in range(3600):
    print('hello, world')
    time.sleep(0.5)

total=0
for i in range(0,101,2):
    total += i
print(total)

print(sum(range(0,101,2)))

total=0
i=1
while i<101:
    total+=i
    i+=1
print(total)

total=0
j=2
while 1:
    total+=j
    j+=2
    if j>100:
        break
print(total)

total=0
for i in range(1,101):
    if i % 2!=0:
        continue
    total+=i
print(total)

#乘法表
for i in range(1,10):
    for k in range(1,i+1):
        print(f'{i}*{k}={i*k}', end='\t')
    print( )

#f格式
f = float(input('请输入华氏温度: '))
c = (f - 32) / 1.8
print(f'hua={ f:.1f}')

#猜数字

# import random
# from multiprocessing.connection import answer_challenge
answer=random.randrange(1,101)
counter=0
while 1:
    counter+=1
    a = int(input('input a number'))
    if a==answer:
        print(f'the truth is {answer}')
        print(f'counter is {counter}')
    elif a<answer:
        print('too small')
    else:
        print('too big')

#花旗骰 制作此赌博游戏
#第一次 7,11       玩家胜
#      2,3,12     庄家
#第二次  7,         庄家
#        与第一次一样 玩家

import random
stake=1000
first_point=0
while stake>0:
    dice = random.randrange(1, 7)+random.randrange(1, 7)
    a=int(input(f'now,your stake is {stake} ,please place a bet '))

    if 0<a<=stake:
        first_point = dice
        print(f'the number is {dice}')

        if dice == 7 or dice == 11:
            stake += a
            print(f'you win ,and you stake is {stake}\n')

        elif dice == 2 or dice == 3 or dice == 12:
            stake -= a
            print(f'you lose ,and you stake is {stake} \n')

        else:
            while True:
                three=random.randrange(1, 7)+random.randrange(1, 7)
                print(f'the number is {three},once again')

                if three == first_point:
                    stake += a
                    print(f'you win ,and you stake is {stake}\n')
                    break

                elif three  == 7:
                    stake -= a
                    print(f'you lose ,and you stake is {stake}\n')
                    break

    if stake==0:
        print('your are bankrupt')
        break

# import random
#
# money = 1000
# while money > 0:
#     print(f'你的总资产为: {money}元')
#     # 下注金额必须大于0且小于等于玩家的总资产
#     while True:
#         debt = int(input('请下注: '))
#         if 0 < debt <= money:
#             break
#     # 用两个1到6均匀分布的随机数相加模拟摇两颗色子得到的点数
#     first_point = random.randrange(1, 7) + random.randrange(1, 7)
#     print(f'\n玩家摇出了{first_point}点')
#     if first_point == 7 or first_point == 11:
#         print('玩家胜!\n')
#         money += debt
#     elif first_point == 2 or first_point == 3 or first_point == 12:
#         print('庄家胜!\n')
#         money -= debt
#     else:
#         # 如果第一次摇色子没有分出胜负，玩家需要重新摇色子
#         while True:
#             current_point = random.randrange(1, 7) + random.randrange(1, 7)
#             print(f'玩家摇出了{current_point}点')
#             if current_point == 7:
#                 print('庄家胜!\n')
#                 money -= debt
#                 break
#             elif current_point == first_point:
#                 print('玩家胜!\n')
#                 money += debt
#                 break
# print('你破产了, 游戏结束!')
