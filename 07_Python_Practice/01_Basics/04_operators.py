#2025 3//1
a=10
b=3
a+=b #a=a+b
print(a)
a*=a+2 #a=a*(a+2)
print(a)

print((a:=10))#海象运算符
print(a)

flag0 =1 == 1
flag1 = 3 > 2
flag2= flag0 and flag1
print('flag0=',flag0)
print('flag1=',flag1)
print('flag2=',flag2)
print(1<2 or 4<3)

t=float(input('please'))
h=(t - 32) / 1.8
print('%.2ftem=%.1ftem'%(t,h))
print(f'{t:.1f}华氏度 = {h:.2f}摄氏度')
print(f'{t:.1f}tem={h:.2f}tem')