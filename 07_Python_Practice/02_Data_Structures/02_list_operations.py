from random import randrange, random

from select import select

language=['Python', 'Java', 'C++','python']
language.append('javascript')
print(language)
language.insert(1,'sql')
print(language)
if 'Java' in language:
    language.remove('Java')
if 'swift' in language:
    language.remove('swift')
if 'python' in language: #if there are multiple pthon in the list,remove the last one
    language.remove('python')
print(language,"\n")

languages=['Python', 'Java', 'C++','python']
# languages.pop()#remove the last one
# print(languages)
# languages.pop(1)
print(languages)#指定删除
temp=languages.pop(1)#remove the object at first index
print(temp)
# print(language)
# language.clear()
# print(language)

#元素位置和频次
# items=['python', 'Java', 'Java', 'C++', 'Kotlin', 'Python']
# print(items.index('python'))
# print(items.index('Python', 1))
# print(items.count('Kotlin'))
# items1 = ['Python', 'Java', 'C++', 'Kotlin', 'Swift']
# items1.sort()
# print(items1)
# items1.reverse()#反转
# print(items1)
# nums1=[1,2,3,4]
# items2=[]
# for i in range(1,100):
#     if i % 3==0 or i%5 ==0:
#         items2.append(i)
# print(items2)
# items3 = [i for i in range(1, 100) if i % 3 == 0 or i % 5 == 0]
# print(items3)
#
# # nums1=[35, 12, 97, 64, 55]
# # nums2=[]
# # for num in nums1:
# #     nums2.append(num**2)
# # print(nums2)
# nums1=[35, 12, 97, 64, 55]
# nums2=[num**2 for num in nums1]
# print(nums2)
#
# # nums3=[35, 12, 97, 64, 55]
# # nums4=[]
# # for num in nums3:
# #     if num>50:
# #         nums4.append(num)
# # print(nums4)
# nums3=[35, 12, 97, 64, 55]
# nums4=[num for num in nums3 if num>50]
# print(nums4,"\n")
#
# scores=[[95,83,92],[80,75,82], [92, 97, 90], [80, 78, 69], [65, 66, 89]]
# print(scores[2])
# print(scores[1][1])
#
# scores1=[]
# temp=[]
# for _ in range(2):
#     for _ in range(2):
#         score=int(input("please input "))
#         temp.append(score)
#     scores1.append(temp)
# print(scores1)

import random
red_ball=[i for i in range(1,34)] #0-33
blue_ball=[]
select_red=[]
for _ in range(6):
    count=random.randrange(len(red_ball))
    select_red.append(red_ball.pop(count))
select_red.sort()
blue_ball.append(random.randrange(1,17))
print(select_red)
print(blue_ball)