# some confuse ,more practice
for i in range(10,-1,-1):
    print(i)

for i in range(2):
    print('#' * 8)
    for k in range(3):
        print('#'*8)
fruit = ['banana', 'orange', 'mango', 'lemon']
print(fruit[::-1])

#isinstance
x=5
print(isinstance(x,float))
def check_season(month):
    if not isinstance(month,int):
        print('invalid value')
    season={1:'winter',2:'winter',12:'winter',4:'spring',5:'spring',6:'summer',7:'sumer'}
