# def fac(num):
#     result = 1
#     for n in range(2,num+1):
#         result*=n
#     return result
# m=int(input('m=' ))
# n=int(input('n=' ))
# print(fac(m)//fac(n)//fac(m-n))
#
# from math import factorial
# # from math import factorial as f
# m = int(input('m = '))
# n = int(input('n = '))
# print(factorial(m) // factorial(n) // factorial(m - n))

def make_judgement(a,b,c):
    return a+b>c and a+c>b and b+c>a
print(make_judgement(3,2,2))

def add(*args):
    total = 0
    # 对保存可变参数的元组进行循环遍历
    for val in args:
        # 对参数进行了类型检查（数值型的才能求和）
        if type(val) in (int, float):
            total += val
    return total
print(add(2,9))

def foo(*args,**kwargs):#前者元组,后者字典
    print(args)
    print(kwargs)
foo(3,2,1.11,name='jiang')


def foo():
    print('hello, world!')


def foo():
    print('goodbye, world!')

import module1 as m1
import module2 as m2

m1.foo()  # hello, world!
m2.foo()  # goodbye, world!


