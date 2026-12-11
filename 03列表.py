#查看list里面的所有方法
print([m for m in dir(list) if not m.startswith('_')])

#搞清楚这些方法是怎么用的
num_list=[11,45,67,89,"sdfd",'sdas',True,False,None]
print(num_list)

#append 增加
list.append(num_list,'jinnitaim')
print(num_list)

# #clear 清空
# list.clear(num_list)
# print(num_list)

#copy

#count看数字出现的次数
num=list.count(num_list,11)
print(num)

#extend
#整箱搬(append) vs 拆箱散(extend)。
num_list.append([33,345,6456])
print(num_list)
num_list.extend([33,345,6456])
print(num_list)

#index
#注意索引的情况，一定是先小后大
num1=list.index(num_list,67,0,6)
print(num1)
num2=list.index(num_list,67,-13,-1)
print(num2)

# insert，在下标为多少之前插入一个值
list.insert(num_list,2,'manga')
print(num_list)

#pop出栈删除并且返回固定下标的元素
new_list=list.pop(num_list,3)
print(new_list)
print(num_list)

#remove(x),移走和X相同的元素
list.remove(num_list,11)
print(num_list)

#reverse(num_list) 反转num_list里面所有的元素
list.reverse(num_list)
print(num_list)

#sort(),开始排序
num1_list=[11,234,768,33,26,868,980,3]
list.sort(num1_list)
print(num1_list)