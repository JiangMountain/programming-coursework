'''
height=float(input('your height is'))#单位m
weight=int(input('your weight is '))
bmi=weight/(height*height)
print(f'{bmi=:.2f}')
if bmi<18:
    print('your body is health')
elif 18<bmi<25:
    print('your body is common')
else:
    print('how bad your body')

status=int(input('the code is '))
match status:
    case 1:description='bad'
    case 2:description='common'
    case 3:description='good'
    case _:description='unknow'
print('the describe is',description)
'''
from multiprocessing.managers import Array

# x=float(input('the x is '))
# if x>1:
#     y=3*x-5
#
# elif -1<=x<=1:
#     y=x+2
#
# elif x<-1:
#     y=5*x+3
# print(f'{y=}')

# grade=int(input('your score is '))
# if 90<=grade:
#     score='a'
# elif 80<=grade<90:
#     score='b'
# elif 70<=grade<80:
#     score='c'
# elif 60 <= grade < 70:
#     score = 'd'
# else:
#     score='e'
# print('your grade is',score)

a=float(input('one is '))
b=float(input('two is '))
c=float(input('three is '))

if a+b>c and a+c>b and b+c>b:
    perimeter=a+b+c
    print('the perimeter is', perimeter)
else:
    print('can not build')

