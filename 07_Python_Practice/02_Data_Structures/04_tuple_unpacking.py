a=()
print(type(a))
b=(100,)
print(type(b))
t1=(35,12,15)
print(t1)

c=1,2,3
print(c)
i,j,k=c
print(i,k,j)
#unpack
d=1,10,100,1000
z,x,*v=d
print(z,x,v)
# z,*x,v=d
# print(z,x,v)
# *z,x,v=d
# print(z,x,v)
# *z,x=d
# print(z,x,)
# *z,x,v,l,o=d
# print(z,x,v,l,o)
#
# q,w,*e=range(1,10)
# print(q,w,e)
# q,w,e=[1,10,100]
# print(q,w,e)
# q,*w,e='hello'
# print(q,w,e)
#
# import timeit
#
# print('%.3f 秒' % timeit.timeit('[1, 2, 3, 4, 5, 6, 7, 8, 9]', number=10000000))
# print('%.3f 秒' % timeit.timeit('(1, 2, 3, 4, 5, 6, 7, 8, 9)', number=10000000))
#
# infos=('hellp',15,True)
# print(list(infos))
#
# frts=['apples','banana']
# print(tuple(frts))

