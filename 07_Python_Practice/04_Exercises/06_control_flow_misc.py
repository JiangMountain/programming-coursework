for i in range(7):
    if i % 5==0:
        break
    else:
        print(i)
d={"q":1,"s":2,"e":"asd"}
print(d.get("q","asd"))
# try:
#     n=input("integer")
#     def pow():
#         return n*n
#
# except:
#     print("执行程序错误")

sum=1
for i in range(1,11):
    sum += i
print(sum)
for i in "miss":
    for j in range(3):
        print(i,end="")
        if i =="i":
            break


def fun(x):
    try:
        return x*3
    except:
        return x
print(fun("4"))

a=10
b=12
print(a//b)
