'''
print('hello,world')
str='123456789'
print(str)
print(str[0:-1])#从0到倒数第二个数
print(str[0])#打印第一个数
print(str[2:5])#打印第三到第五个数字
print(str[0:5:2])#打印135,隔一个字符长度
print(str*2)#打印两遍
print(str+'你好')#后接字符串
print('------------------')
print('hello\nrunoob')
print(r'hello\nrunoob')

input("\n\n按下 enter 键后退出.")
'''

import sys; x='runoob'; sys.stdout.write(x+ '\n')
print('hello,world')

x="a"
y="b"
print(x)
print(y)
print(x,end=" ")#end表示不换行
print(y,end=" ")
print()

import sys
print('===========python import mode')
for i in sys.argv:
    print(i)
print('\n python 路径为',sys.path)

'''
from sys import argv,path
print('path',path)
'''