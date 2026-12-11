# #if语句的初步学习和了解
# score=input("请输入你本次高考的最终成绩：")
# if(int(score)>=600):
#     print("你可以来报考清华大学")
#     print("祝你开心")
# print("拜拜")

# ture_account = "15364084994"
# ture_secret = "200702wjx"
# the_account=input("请输入你的B站账号：")
# the_secret=input("请输入你的B站密码：")
# if the_account==ture_account and the_secret==ture_secret:
#     print("恭喜用户完成登录")
#
# if the_account != ture_account or the_secret != ture_secret:
#     print("很抱歉你完成不了登录1")

# num = int(input("请输入数字:"))
# if num>0:
#     print(f"{num}这个是一个正数")
# elif num<0:
#     print(f"{num}这个是一个负数")
# else:
#     print("0")

#开始今天的代码：if elif else
# day=input("请输入今天的时间：")
# if day=="1":
#     print("新的一周开始了")
# elif day=="2":
#     print("昨天已经过去了，今天是周二")
# elif day=="3":
#     print("今天已经周三啦")
# elif day=="4":
#     print("终于到周四啦")
# elif day=='5':
#     print("今天已经周五啦，加油加油")
# elif day=="6" or day=="7":
#     print("其实可以开始耍起了")
# else:
# #     print("错误")
#
# day=input("请输入今天的时间：")
# match day:
#     case "1":
#         print("新的一周开始了")
#     case "2":
#         print("昨天已经过去了，今天是周二")
#     case "3":
#         print("今天已经周三啦")
#     case "4":
#         print("终于到周四啦")
#     case "5":
# #         print("今天终于要放假了")
# #     case "6" | "7":
# #         print("现在是耍起时间")
# #     case _:
# #         print("输入错误！！！")
#
# i = 0
# while i<10:
#     print("输出我是一个帅哥")
#     i=i+1
# else:
#     print("lll")

# i = 0
# sum = 0
# while i<=10:
#     sum+=i
#     i+=2
#
# print(f"从0到10，所有的偶数之和是{sum}")

# name  = "Haijimo"
# age   = 18
# score = 100.99
# male  = True
#
# print(name)
# print(age)
# print(score)
# print(male)

# score = 0           # score is 0
# score = 4 + 3       # score is now 7
# score = 4 - 3       # score is now 1
# score = 4 * 3       # score is now 12
# score = 4 / 3       # score is now 1.3333
#
# print(score)        # Output: 1.3333

# day = int(input("请输入今天的天数："))
# match day:
#     case 1:
#         print("今天周1")
#     case 2:
#         print("今天周2")
#     case 3:
#         print("今天周3")
#

# n = 0
# while n<5:
#     print("*",flush=True)m = 0
#     while m<2:
#         print('*******')
#         m=m+1
#     n=n+1
# total=0
# for i in range(1,20):
#     if i%2==0:
#         total += i
# # print(total)
# #本一次实验的长度
# m = int(input("请你输入这一次的长度: "))
# #本一次实验的宽度
# n = int(input("请你输入这一次的宽度："))
#
# for i in range(n):
#     for i in range(1,m):
#         print("*",end = '  ')
#     print()

s=[88,33,67,12,45,9.99,"经济报",'ture',True]
print(s)
print(s[2])
print(type(s))
print(type(s[1]))
print(type(s[5]))
print(type(s[7]))
print(type(s[-1]))
print(type(s[-2]))
print(type(s[-4]))

for item in s:
    print(item)

