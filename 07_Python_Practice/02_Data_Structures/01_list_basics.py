# import random
# f1=0
# f2=0
# f3=0
# f4=0
# f5=0
# f6=0
# for i in range(1,6001):
#     counter=random.randrange(1,7)
#     match counter:
#         case 1:f1+=1
#         case 2:f2 +=1
#         case 3:f3 += 1
#         case 4:f4 += 1
#         case 5:f5 +=1
#         case 6:f6 += 1
# print(f'f1={f1},f2={f2},f3={f3},f4={f4},f5={f5},f6={f6},')
# 元素是按照特定顺序放在列表中的
items1=[35,12,99,68,55,35,87]
items2=['python','javav','go','kotlin']
items3 = [100, 12.3, 'Python', True]
print(items1)
print(items2)
print(items3)
print(type(items1))
items4=list(range(1,10))
items5=list('hello')
print(items4)
print(items5)

print(items1+items2)
print(items3*2)
print(35 in items1)
print('go' not in items2)

items8=['apple','waxberry', 'pitaya', 'peach', 'watermelon']
print(items8[0],items8[-1],items8[-2])
# items8[-4]='strawberry'
# print(items8)
print(items8[-6:-2:1])
print(items8[-1:-6:-2])#注意,stride是负数
print(items8[:3:1])
print(items8[::2])
items8[1:2]='x','o'
print(items8)

languages=['python','c++','java']
for index in range(len(languages)):
    print(languages[index])
print(len(languages))

for i in languages:
    print(i)

# 标准答案
# import random
# counters = [0] * 6
# for _ in range(6000):
#     face = random.randrange(1, 7)
#     counters[face - 1] += 1
# for face in range(1, 7):
#     print(f'{face}点出现了{counters[face - 1]}次')
import random
counters=6*[0]
for i in range(6000):
    face = random.randrange(6)
    counters[face]+=1
for i in range(6):
    print(f'{i+1} {counters[i]}')


