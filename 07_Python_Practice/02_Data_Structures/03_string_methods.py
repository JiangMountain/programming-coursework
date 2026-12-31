from urllib.parse import ParseResult

s1 = 'hello, world!'
s2 = "你好，世界！❤️"
s3 = '''hello,
wonderful
world!'''
print(s1)
print(s2)
print(s3)
a1='\'hello,world!\''
print(a1)
a2='\\hello,world!\\'
print(a2)

# b1 = '\it \is \time \to \read \now'
# b2 = r'\it \is \time \to \read \now'
# print(b1)
# print(b2)
s1 = '\141\142\143\x61\x62\x63'
s2 = '\u9a86\u660a'
print(s1)
print(s2)

s3='hello'+','+'world'
print(s3)
s4='!'*3
print(s4)

s5 = 'a whole new world'
s6 = 'hello world'
print(s5==s6)
print(s5 < s6)
s7='江山'
print(ord('江'))
print('wh' in s5)
print(len(s5))

s = 'abc123456'
n = len(s)
print(n)
print(s[0],s[n-2])
print(s[1::])
print(s[:2:])
for i in range(len(s)):
    print(s[i])
for elem in s:
    print(elem)
print(s5.capitalize())
print(s6.title())
print(s5.upper())
d3='ABCDEFGBH'
print(d3.lower())
print(d3.find('B'))
print(d3.rfind('B'))
print(d3.rindex('B'))

s = 'hello, world'
print(s.center(30, '*'))  # ****hello, world****
print(s.rjust(30))        #         hello, world
print(s.ljust(20, '~'))   # hello, world~~~~~~~~
print('33'.zfill(5))      # 00033
print('-33'.zfill(5))     # -0033

s1 = '   jackfrued@126.com  '
print(s1.strip())      # jackfrued@126.com
s2 = '~你好，世界~'
print(s2.lstrip('~'))  # 你好，世界~
print(s2.rstrip('~'))  # ~你好，世界
s = 'hello, good world'
print(s.replace('o', '@'))     # hell@, g@@d w@rld
print(s.replace('o', '@', 1))  # hell@, good world
s = 'I love you'
words = s.split()
print(words)            # ['I', 'love', 'you']
print('~'.join(words))  # I~love~you

s = 'I#love#you#so#much'
words = s.split('#')
print(words)  # ['I', 'love', 'you', 'so', 'much']
words = s.split('#', 2)
print(words)  # ['I', 'love', 'you#so#much']