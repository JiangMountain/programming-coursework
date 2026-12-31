from ctypes import pythonapi
from http.cookiejar import uppercase_escaped_char
from multiprocessing.managers import ProcessLocalSet
from statistics import median
from tkinter.font import names

print('complex:',1+1j)
age=21
height=180
# bottom=input("enter the bottom")
# height=input("enther the height")
# area=2*bottom*height

first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am %s %s. I teach %s' %(first_name, last_name, language)
print(formated_string)

print('{}+{}={}'.format(age,height,age+height))

a=1
b=2
print(f'{a}+{b}={a+b}')

lauguage='python'
a,b,c,d,e,f=lauguage
print(a)

letter='p'
print(letter)
one='thirty days of pthon'
company='Code For All'
print(one)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())
print(company[:1])
print(company.find("Coding"))
print(company.startswith('coding'))
print(company.isalnum())
print(company.split())
print(company.split(','))

#list
empty_list = list() # 这是一个空列表
print(len(empty_list)) # 0
fruit=['banana','orange']
print(fruit,'the number of fruits:',len(fruit))

#index
first_fruit=fruit[0]
print(fruit[1])
first_fruit=fruit[-2]
print(first_fruit)

#unpacking
lst=['item1','item2','item3','item4','item5']
first_item,second_item,*rest,five=lst
print(first_item)
print(rest)
print(five)

#slice
one=lst[::2]
print(one)
two=lst[-3::-1]
print(two)
fruit[0]='avocado'
print(fruit)

#check item in list
exit='avocado'in fruit
print(exit)
fruit.append('apple')
print(fruit)

#insert
fruit.insert(1,'lime')
print(fruit)
fruit.remove('avocado')
print(fruit)
fruit.pop()
print(fruit)
del fruit[0]
print(fruit)
fruits=fruit.copy()
print(fruits)

#join list
positive=[1,2,3,4,5]
negative=[-1,-2,-3,-4]
zero=[0]
integer=positive+negative+zero
print(integer)
num1=[0,1,2,3]
num2=[4,5,6]
num1.extend(num2)
print(num1)
negative.extend(zero)
print(negative)

#delete
del num1[0:2]
print(num1)
del num2
num1.clear()
print(num1)
num3=[1,5,1,2,3,4]
num1.extend(num3)
print(num1)
print(num1.count(1))
print(num1.index(5))
num1.reverse()
print(num1)
num1.sort()
print(num1)
num1.sort(reverse=True)
print(num1)
print(sorted(num1))
print(sorted(num1,reverse=True))
front_end=['html','css','js','react','redux']
back_end=['node','express']
front_end.extend(back_end)
print(front_end)
front_end.insert(1,'python')
print(front_end)

#exercise
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(ages)
max1=max(ages)
min1=min(ages)
print(max1,min1)
ages.append(max1)
n=len(ages)
if n%2==0:
    median=(ages[n//2]+ages[n//2+1])
else:
    median=ages[n//2]
print(median)
average=sum(ages)/len(ages)
print(average)
age_range=max1-min1
print(age_range)
countries = [
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe',
];
n1=len(countries)
mid=n1//2
if n1%2==0:
    coutry=countries[:mid]
    coutry1=countries[mid:]
else:
    country=countries[:mid+1]
    country1=countries[mid+1:]
print(len(country))
print(len(country1))
print(country)
print(country1)

#tuple
tuple1=('item1','item1','item2')
print(tuple1)
print(len(tuple1))

#slicing tuples
print(tuple1[:-1])

#check
print('item1' in tuple1)

#change to list
tuple1=list(tuple1)
print(tuple1)
tuple1=tuple(tuple1)
print(tuple1)
fruits = ('banana', 'orange', 'mango', 'lemon')
print('orange' in fruits)

#joint tuples
vegetables=('tomato','potato','onion','carrot')
all=fruits+vegetables
print(all)

#delete.can't delete single item,but itself
tpl1=('1','2','3')
del tpl1

#exercises
empty=()
print(empty)
sister=('ana','avanti','susan')
brother=('john','smith','mike')
siblings=sister+brother
print(siblings)
print('how many siblings do you have:',len(siblings))
brother=list(brother)
brother.append('dad')
brother=tuple(brother)
family=brother+sister
print(family)
animal_products=('chiken','beef')
food=fruits+vegetables+animal_products
print(food)
mid=len(food)//2
print(food[:mid])
print(food[-3:])
print(food[:3])
del food
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)

#set
fruits={'banana','orange','mango'}
len(fruits)
print(fruits)
#check
print('item'in fruits)
#add
fruits.add('apple')
vegetables=('tomato','potaro')
fruits.update(vegetables)
print(fruits)
#remove
fruits={'banana','orange','mango'}
fruits.pop()
remove_item=fruits.pop()
print(fruits)
print(remove_item)
#clear set
fruits.clear()
print(fruits)
#deleting set
st={'item1','item2'}
del st
#converting list to set
lst=['item1','converting','reserved']
st=set(lst)
print(st)

#joining sets
fruits = {'banana', 'orange', 'mango', 'lemon'}
vegetables = {'tomato', 'potato', 'cabbage','onion', 'carrot'}
print(fruits.union(vegetables))
#inserts
# syntax
st1 = {'item1', 'item2', 'item3', 'item4'}
st2 = {'item5', 'item6', 'item7', 'item8'}
st1.update(st2)
print(st2)
#intersection
python = {'p', 'y', 't', 'h', 'o','n'}
dragon = {'d', 'r', 'a', 'g', 'o','n'}
print(python.intersection(dragon))
#check subset and super set

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
print(even_numbers.issubset(whole_numbers))
print(whole_numbers.issuperset(even_numbers) )
#check difference between two sets

whole_numbers = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
even_numbers = {0, 2, 4, 6, 8, 10}
print(whole_numbers.difference(even_numbers))
print(even_numbers.difference(whole_numbers))
#check if is disjoint
even_numbers = {0, 2, 4 ,6, 8}
odd_numbers = {1, 3, 5, 7, 9}
print(even_numbers.isdisjoint(odd_numbers))

#exercise
# 集合
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]
print(len(it_companies))
it_companies.add('twitter')
print(it_companies)
it={'x','reddit','instram'}
it_companies.update(it)
print(it_companies)
print(it_companies.pop())

#level 2
print(A.union(B))
print(A.intersection(B))
print(A.issubset(B))
print(A.isdisjoint(B))
print(A.symmetric_difference(B))
del A,B
#level 3
print(len(age))
print(len(set(age)))
sentence='I am a teacher and I love to inspire and teach people'
words=sentence.split()
print(words)
words=set(words)
print(len(words))

#dictionary
person={
  'first_name':'asa',
  'last_name':'yeta',
  'age':250,
  'country':'finland',
  'is_married':True,
  'skills':['javascript','react','node'],
  'address':{
    'street':'space street',
    'zipcode':'02210'
  }
}
print(person)
print(len(person))

#access dictionary
print(person['first_name'])
print(person['age'])

#get method to check if a key exist
print(person.get('first_name'))

#add items to dictionary
person['jobtitle']='instructor'
person['skills'].append('html')
print(person)

#modify items
person['first_name']='eyob'
person['age']=252
print(person)

#check keys in dictionary
print('age' in person)

#remove key and value pairs from a dictionary
person.pop('first_name')
print(person)
person.popitem()
print(person)
del person['last_name']
print(person)

#changing dictionary to a list of items
print(person.items())

#clear
print(person.clear())

#deleting
del person

#copy a dictionary
dct={'key1':'value1','key2':'value2','key3':'value3'}
dct2=dct.copy()
print(dct2)

#keys() 返回字典中所有键
keys=dct.keys()
print(keys)
#values gives all the value of dictionary as list
values=dct.values()
print(values)

#exercise
dog={}
dog['name']='bobby'
dog['color']='white'
dog['breed']='wolf'
print(dog)
student={'first_name':'alice','gender':'female','skills':['c','java','vue']}
print(type(student))
print(len(student))
print(student.get('skills'))
skill=student['skills']
print(skill)
student['skills'].append('css')
print(student)
student_keys=student.keys()
print(student_keys)
student_values=student.values()
print(student_values)
print(student.items())
student.pop('first_name')
print(student)
del student

#if
a=3
if a>0:
  print('here is a')
elif a<9:
  print('none')
else:
  print('zero')

# shor hand
#code if condition else code
print('a is here') if a>0 else print('nagative')

#nested conditions
a=3
if a>0:
  if a%2==0:
    print('is even interger')
  else:
    print('is positive')
elif a==0:
  print('a is zero')
else:
  print('is nagative')

#exercise
# age=int(input('enter your age:' ))
# if age >= 18:
#   print('enough')
# else:
#   print(f'need {18-age} to drive')

# your_age=20
# my_age=int(input('enter your ages:'))
# if your_age-my_age==1 or my_age-your_age==1:
#   print('you are 1 year older than me')
# elif your_age>my_age:
#   print(f'your are {your_age-my_age} years older')
# elif your_age==my_age:
#   print('we are the same age')
# else:
#   print(f'i am {my_age-your_age} years older than you')

# a=int(input('enter the months'))
# if a==1 or a==2 or a==12:
#   print('is winter')
# elif a==3 or a==4:
#   print('is spring')
# elif a==7 or a==8:
#   print('is summer')
# else:
#   print('is autoum')

# fruits = ['banana', 'orange', 'mango', 'lemon']
# a=input('enter the fruit ')
# if a in fruits:
#   print('is exits')
# else:
#   fruits.append(a)
#   print(fruits)

person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': '芬兰',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': '太空街',
        'zipcode': '02210'
    }
}
skills = person['skills']

if 'skills' in person:
    mid = len(skills) // 2
    print("中间技能：", skills[mid])

    has_python = 'Python' in skills
    print("是否具备 Python 技能：", has_python)

    # 优先判断全栈，其次后端，最后前端
    if 'React' in skills and 'Node' in skills and 'MongoDB' in skills:
        print('fullstack')
    elif 'Node' in skills and 'Python' in skills and 'MongoDB' in skills:
        print('backen')
    elif 'JavaScript' in skills and 'React' in skills:
        print('front')
    else:
        print('未知头衔')

if person['is_married'] and person['country']=='芬兰':
  print('Asabeneh Yetayeh住在芬兰。他已婚。')

#loop
print('  ')
#continue
var=5
while var<10:
    if var==6:
        var+=1
        print('a')
        continue
        print('b')
    print(var)
    var=1+var

#for
numbers=[1,2,3,4]
for num in numbers:
   print(num)

#foor loop with strings
s='python'
for i in s:
    print(i)

#for loop with tuple
t=(1,2,3)
for i in t:
    print(i)

#for loop with dictionary
d={'name':'asd','age':12}
for i in d:
    print(i)
print(' ')
items=person.items()
for i,n in d.items():
    print(i,n)

#break continue part2
numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    print('Next number should be ', number + 1) if number != 5 else print("loop's end") # 简而言之，对于简短的条件，需要同时使用if和else语句
print('outside the loop')

#range
lst=list(range(11))
print(lst)

lst=set(range(5,10,2))
print(lst)

for i in range(4):
    print(i)

#nested for loop
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_marred': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}
for key in person:
    if key == 'skills':
        for i in person['skills']:
            print(i)

#for else
#one is if else,it's for else,use for loop
for i in range(5):
    print(i)
else:
    print('the loop stop at' ,i)

#pass :does noting ,similar to continue,but allow code to run.
for i in range(4):
    pass

#exercise
for i in  range(11):
    print(i)
a=0
while a<11:
    print(a)
    a+=1
#2 为什么没反应，不能倒着打印？
print(' ')
#for i in range(11,0,-1):
#    print(i)
#2
num=10
for i in range(11):
    print(num)
    num-=1
print('pppp',num)

num=10
while num>0:
    print(num)
    num-=1
print(' ')

#3
# count=1
s='#'
# for i in range(7):
#     if i>0:
#         print(s*count)
#         count+=1
#3.1
for i in range(7):
    print(s*i)
print('  ')
#4
for k in range(8):
    print(s*8)
#nested for的原理
for i in range(3):
    print(i)
    for k in range(3):
        print(s)
        for a in range(2):
            print(3)

#5.
for i in range(11):
    print(f'{i}*{i}={i*i}')

#6
skill=['python','pandas','django','flask']
for i in skill:
    print(i)

#7
for i in range(101):
    if i%2==0:
        print(i)
for i in range(101):
    if i%2 !=0:
        print(i)
print(' ')
#level 2
num=0
odd_num=0#奇数
even_num=0
for i in range(101):
    print(i)
    num=num+i
    if i%2==0:
        even_num=even_num+i
    else:
        odd_num=odd_num+i
    if i==100:
        print(num)
        print(odd_num)
        print(even_num)
#level 3
countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Cape Verde',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombi',
  'Comoros',
  'Congo (Brazzaville)',
  'Congo',
  'Costa Rica',
  "Cote d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor Timur)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia, The',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Macedonia',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia and Montenegro',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Swaziland',
  'Sweden',
  'Switzerland',
  'Syria',
  'Taiwan',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe',
];
for i in countries:
    if 'land' in i:
        print(i)

#2
fruit=['banana', 'orange', 'mango', 'lemon']
print(fruit[-1:-5:-1])

#11 function
#none parameter
def generate():
    first_name='name'
    last_name='df'
    space=' '
    full=first_name+space+last_name
    print(full)
generate()
#return
def generate():
    first_name='name'
    last_name='df'
    space=' '
    full=first_name+space+last_name
    return full
print(generate())

#function with parameters
def greeting(name):
    print('welcome ',name)

print(greeting('mike'))

def add_num(num):
    ten=10
    return  ten+num
print(add_num(2))

def squara_two(num):
    all=num * num
    return all
print(squara_two(8))


def sum_of_numbers(n):
    total = 0
    for i in range(n+1):
        total+=i
    print(total)
print(sum_of_numbers(10)) # 55
print(sum_of_numbers(100)) # 5050

#two parameters
def full_name(first,last):
    space=' '
    full=first+space+last
    return full
print(full_name('as','sd'))

#passing argunments with key and value
def add_numbers(num1,num2):
    total=num1+num2
    return total
print(add_numbers(num1=1,num2=4))
print('  ')

#function with default parameters
def greeting(name='mike'):
    message=name+',welcome to python'
    return message
print(greeting('john'))

#arbitrary numbers of arguments
def addnums(*nums):
    total=0
    for i in nums:
        total += i
    return total
print(addnums(2,3,4))

#arbitrary and default parameters
def generate_groups(team,*arg):
    print(team)
    for i in arg:
        print(i)
print(generate_groups('team-1','asbencvh','brook','david'))

#testimony
def add_two_numbers(x,y):
    total=x+y
    return total
print(add_two_numbers(2,3))

#2.
import math
def AreaCircle(r):
    area=math.pi*r*r
    return area
print(AreaCircle(5))
#3.
def add_all_nums(*args):
    total=0
    for i in args:
        total += i
    return total
print(add_all_nums(2,6,1))

#4.
def convert_celsius_to_fahrenheit(x):
    f=(x*9/5)+32
    return f
print(convert_celsius_to_fahrenheit(15))

#5.
def check_season(month):
    winter=(1,2,12)
    spring=(3,4,5)
    summer=(6,7,8)
    autumn=(9,10,11)
    if month in winter:
        print('its winter')
    if month in spring:
            print('its spring')
    if month in summer:
        print('its summer')
    if month in autumn:
        print('its autumn')
check_season(11)
#8
def print_list(*args):
    lst=[]
    for i in args:
        lst.append(i)
    return lst
print(print_list('asdf',1,3))

#9
def reverse_list(*args):
    lst=[ ]
    for i in args:
        lst.append(i)
    lst.reverse()
    return lst
print(reverse_list('xc',5,8,'nj'))

#10
def capitalize_list_item(*args):
    lst=[]
    for i in args:
        lst.append(i)
        print()

#11
def add_item(name,*args):
    food_staff = ['Potato', 'Tomato', 'Mango', 'Milk']


