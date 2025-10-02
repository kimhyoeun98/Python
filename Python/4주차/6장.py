# # 1

# def printAfterAdding5IfPositive(num):
#     if num < 0:
#         return
#     print(num + 5)

# printAfterAdding5IfPositive(-1) # 출력 안됌 

# printAfterAdding5IfPositive(3) # 8 출력


# # 2

# def add5IfPositive(num):
#     if num < 0:
#         return
#     return num + 5

# a = add5IfPositive(-3)
# print(a) # None 출력

# a1 = add5IfPositive(4)
# print(a1) # 9 출력


# # 3

# def add(num1, num2, num3):
#     return num1 + num2 + num3

# s1 = add(2, 3, 5)
# print(s1) # 10 출력

# s2 = add(num3 = 4, num2 = 7, num1 = 3)
# print(s2) # 14 출력


# # 4

# def printNum(n1 = 1, n2 = 10):
#     print(f"n1 = {n1}, n2 = {n2}")

# printNum() # n1 = 1, n2 = 10 출력

# printNum(3, 13) # n1 = 3, n2 = 13 출력

# printNum(3,) #n1 = 3, n2 = 10 출력

# printNum(4) #n1 = 4, n2 = 10 출력


# # 5 실습문제

# def gradeupSort(score1,score2,score3):

#     if score1 >= score2 and score1 >= score3:
#         if score2 >= score3:
#             print(score1, score2, score3)
#         else:
#             print(score1, score3, score2)
#     elif score2 >= score1 and score2 >= score3:
#         if score1 >= score3:
#             print(score2, score1, score3)
#         else:
#             print(score2, score3, score1)
#     else:
#         if score1 >= score2:
#             print(score3, score1, score2)
#         else:
#             print(score3, score2, score1)

# gradeupSort(70,30,90)

# def gradeDownSort(score1,score2,score3):
#     if score1 < score2 and score1 < score3:
#         if score2 < score3:
#             print(score1, score2, score3)
#         else:
#             print(score1, score3, score2)
#     elif score2 < score1 and score2 < score3:
#         if score1 < score3:
#             print(score2, score1, score3)
#         else:
#             print(score2, score3, score1)
#     else:
#         if score1 < score2:
#             print(score3, score1, score2)
#         else:
#             print(score3, score2, score1)

# gradeDownSort(70,30,90)

# def allprint(score3, score2, score1):
#     print("내림차순")
#     gradeupSort(score3, score2, score1)

#     print("오름차순")
#     gradeDownSort(score3, score2, score1)

# allprint(70,30,90)


# # 6

# sum = 0

# def add(a,b,c):
#     global sum # global = 앞에서 만들어진 sum 변수를 함수 내부에서 사용하겠다는 의미
#     sum = a+b+c
#     print(sum)

# add(3,2,4) # 9 출력
# print(sum) # 9 출력


# # 7

# sum = 0

# def add(a,b,c):
#     sum = a+b+c
#     print(sum)

# add(3,2,4) # 9 출력
# print(sum) # 0 출력


# # 8

# def factorial(n):
#     if n <= 1:
#         return 1
#     else:
#         return n * factorial(n-1)


# print(factorial(1)) # 1 출력
# print(factorial(10)) # 3628800 출력


# # 9

# def fibonacci(n):
#     if n == 1 or n == 2:
#         return 1
#     else:
#         return fibonacci(n-1)+fibonacci(n-2)
    

# print(fibonacci(1)) # 1 출력
# print(fibonacci(2)) # 1 출력
# print(fibonacci(3)) # 2 출력
# print(fibonacci(6)) # 8 출력


# 10 실습문제

def Sum(n):
    if n == 1:
        return 1
    return n + Sum(n - 1)

print(Sum(1))   # 1 출력
print(Sum(10))  # 55 출력
print(Sum(100)) # 5050 출력

