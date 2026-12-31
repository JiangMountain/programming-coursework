set1={1,2,3,3,3,2}
print(set1)
set2={'banana','pitaya','apple', 'apple', 'banana', 'grape'}
print(set2)
set3=set('hello')
print(set3)
set4=set([1,2,2,3,3,3,2,1])
print(set4)
set5={num for num in range(1,20) if num %3==0 or num % 7 ==0 }
print(set5)
set1 = {'Python', 'C++', 'Java', 'Kotlin', 'Swift'}
for elem in set1:
    print(elem)

set1={11,12,13,14,15}
print(10 in set1)
print(15 in set1)

set1 = {1, 2, 3, 4, 5, 6, 7}
set2 = {2, 4, 6, 8, 10}
#intersection
print(set1 & set2)
print(set1.intersection(set2))
#union
print(set1 | set2)
print(set1.union(set2))
#difference
print(set1 - set2)
print(set1.difference(set2))
#symmetric
print(set1 ^ set2)
print(set1.symmetric_difference(set2))

set1 = {1, 3, 5, 7}
set2 = {2, 4, 6}
set1 |= set2
print(set1)
set3={3,6,9}
set1 &= set3
print(set1)
set2-=set1
print(set2)
#比较运算
set1 = {1, 3, 5}
set2 = {1, 2, 3, 4, 5}
set3 = {5, 4, 3, 2, 1}
print(set1 < set2)#真子集
print(set2 <= set3)#子集

#添加 删除集合中的元素
set1={1,10,100}
set1.add(1000)
set1.add(10000)
print(set1)

set1.discard(10)
if 100 in set1:
    set1.remove(100)
print(set1)
set1.clear()
print(set1)
#判断是否有相同元素
set1 = {'Java', 'Python', 'C++', 'Kotlin'}
set2 = {'Kotlin', 'Swift', 'Java', 'Dart'}
set3 = {'HTML', 'CSS', 'JavaScript'}
print(set1.isdisjoint(set2))  # False
print(set1.isdisjoint(set3))  # True

#不可变集合
fset1=frozenset({1,3,5,7})
fset2=frozenset(range(1,6))
print(fset1)
print(fset2)
print(fset1 & fset2)
print(fset1 | fset2)
print(fset1 - fset2)
print(fset1 ^ fset2)

tower=int(input("height "))
for i in range(1,tower):
    for j in range(1,i+1):
        print('.')
        print("#",end='\t')

