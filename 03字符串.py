# str="Python"
# print(str[0])
# print(f"typr(str[0]=={type(str[0])})")
#
# #字符串的分隔
# str1=str[0:4:1]
# print(str1)
#
# #for循环有关于str
# for i in str:
#     print(i,end=' ')

str = '   Hello-World-Hello-Python   '
num = str.find(' ')
print(num)

num = str.count('o')
print('整个字符串里面o的个数为:',num)

str1 = str.upper()
print('整个字符串使用的upper得到新的字符串:',str1)

str2 = str.lower()
print('整个字符串使用的lower得到新的字符串:',str2)

str3=str.split('-')
print("str3",str3)

str4 = str.strip()
print("str4=str.strip()",str4)
str = str.strip('   ')
print("str.strip('   ')",str4)
str = str.strip(' ')
print("str.strip(' ')",str4)

str5=str.replace('lo','LO')
print("str.replace()",str5)

str6 = str.startswith('i')
print("str.startswich('i')",str6)
