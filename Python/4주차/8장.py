# # 1

# a = [] # a = list()
# a.append(4)
# a.append('5')
# a.append([2,3])

# print(a)

# # 2

# e = []
# l1 = [1,2,3,"abc"]
# l2 = [1,2,3,[1,2]]
# len([])
# len(e)
# len(l1)
# len(l2)
# len([1,2,3,"abc"])
# len([1,2,3,[1,2]])

# print(len([]))
# print(len(e))
# print(len(l1))
# print(len(l2))
# print(len([1,2,3,"abc"]))
# print(len([1,2,3,[1,2]]))


# # 3

# l = [1,2,3,"abc"]
# print(l[0], l[1], l[2],l[3])
# print(l[-1],l[-2],l[-3],l[-4])


# # 4

# a = [1, 2, 3, "abc"]
# print(a[1:3])

# # 5

# ls1 = [1, 2, 3, "abc", 4, 5]
# print(ls1[2:4])
# print(ls1[:3])
# print(ls1[2:])
# print(ls1[:])


# # 6

# ls = [1, 2, 3, "abc", 4, 5]
# print(ls[2:5:2])
# print(ls[2:6:2])
# print(ls[:3:2])
# print(ls[2::2])

# # 7
# a = [1, 2, 3]
# b = [4, 5]
# ls = a + b
# print(ls)


# # 8
# 리스트이름[인덱스] = 새로운 값
# a = [1, 2, 3, "abc"]
# a[2] = 4
# print(a)
# a[3] = ["ab", "a", "def"]
# print(a)

# # 9
# # 리스트이름[시작인덱스:끝인덱스] = 새로운 값
# a = [1, 2, 3, "abc"]
# a[1:2] = ['g', 'h']
# print(a)
# a[2:4] = ['ab', 'a', 'def']
# print(a)


# 10
# 리스트 요소 삭제
a = [1, 2, 3, "abc", 'g', 'h']
del a[1] 
print(a)


# 11

a = [1, 2, 3, "abc", 'g', 'h']
a[1:2] = []
print(a)
a[2:4] = []
print(a)
del(a[0:2])
print(a)