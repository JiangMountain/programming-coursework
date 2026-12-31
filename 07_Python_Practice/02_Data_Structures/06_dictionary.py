from urllib.parse import ParseResult

xinhua = {
    '麓': '山脚下',
    '路': '道，往来通行的地方；方面，地区：南～货，外～货；种类：他俩是一～人',
    '蕗': '甘草的别名',
    '潞': '潞水，水名，即今山西省的浊漳河；潞江，水名，即云南省的怒江'
}
print(xinhua)

person = {
    'name': '王大锤',
    'age': 55,
    'height': 168,
    'weight': 60,
    'addr': '成都市武侯区科华北路62号1栋101',
    'tel': '13122334455',
    'emergence contact': '13800998877'
}

# dict函数(构造器)中的每一组参数就是字典中的一组键值对
print(person)
person=dict(name='david',age=44,height=145,weight=40,addr='asdf')
print(person)
# 可以通过Python内置函数zip压缩两个序列并创建字典
items1=dict(zip('ABCDE','12345'))
print(items1)
items2=dict(zip('abcde',range(1,10)))#存疑
print(items2)
# 用字典生成式语法创建字典
items3={x:x**3 for x in range(1,6)}
print(items3)
person={
    'name':'david',
    'age':22,
    'height':198,
    'weight':50
}
print(len(person))
for key in person:
    print(key)

person = {
    'name': '王大锤',
    'age': 55,
    'height': 168,
    'weight': 60,
    'addr': ['成都市武侯区科华北路62号1栋101', '北京市西城区百万庄大街1号'],
    'car': {
        'brand': 'BMW X7',
        'maxSpeed': '250',
        'length': 5170,
        'width': 2000,
        'height': 1835,
        'displacement': 3.0
    }
}
print(person)

person={'name':'david','age':44,'height':150,'weight':50,'addr':'abcd'}
print('name' in person)
#索引运算
print(person['name'])
print(person['addr'])
person['age']=25
person['height']=179
person['signature']='nothing ever last forever'
print(person,'\n')
for key in person:
     print(f'{key}:\t{person[key]}','\n')
     #print(key) #只打印键,不包括值

#字典的方法 get获得键对应的值
person = {'name': '王大锤', 'age': 25, 'height': 178, 'addr': '成都市武侯区科华北路62号1栋101'}
print(person.get('name'))
print(person.get('set'))
print(person.get('set',True))#IF HAVE NOT SET ,RETURN TURE
#获得所有值
print(person.keys())
print(person.values())
print(person.items())
for k,v in person.items():
    print(f'{k}:\t{v}')
#update用法
person1 = {'name': '王大锤', 'age': 55, 'height': 178}
person2 = {'age': 25, 'addr': '成都市武侯区科华北路62号1栋101'}
person2.update(person1)
print('\n',person2)  # {'name': '王大锤', 'age': 25, 'height': 178, 'addr': '成都市武侯区科华北路62号1栋101'}
#删除元素
print(person.pop('age'))
print(person)
print(person.popitem())
print(person)
person.clear()
print(person)
person = {'name': '王大锤', 'age': 25, 'height': 178, 'addr': '成都市武侯区科华北路62号1栋101'}
del person['age']
print(person)  # {'name': '王大锤', 'height': 178}
#字典的应用
#Men always remember love because of romance only.
sentence = input('请输入一段话: ')
counter = {}
for ch in sentence:
    if 'A'<=ch<='Z' or 'a'<= ch <= 'z':
        counter[ch]=counter.get(ch,0)+1
sorted_key=sorted(counter,key=counter.get,reverse=True)
for key in sorted_key:
    print(f'{key} happens {counter[key]}')

stocks={
    'AAPL': 191.88,
    'GOOG': 1186.96,
    'IBM': 149.24,
    'ORCL': 48.44,
    'ACN': 166.89,
    'FB': 208.09,
    'SYMC': 21.29
}
stocks2={key:value for key,value in stocks.items() if value>=100}
print(stocks2)