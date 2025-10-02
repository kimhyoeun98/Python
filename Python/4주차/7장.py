# # 1
# def getSum(s):
#     n = int(input("정수 한 개를 입력하세요: "))
#     s += n
#     return s

# sum = 0
# sum = getSum(sum)
# sum = getSum(sum)
# sum = getSum(sum)
# print(sum)


# # 2

# n = 1
# while n < 4:
#     print(n)
#     n += 1  # 1 2 3 출력 후 멈춤


# 3

sum = 0
n = 1
while n <= 10:
    sum += n
    n += 1

print(sum) # 55 출력


# # 4 실습문제

# def numBig():
#     n1 = int(input("정수 입력 1번째 : "))
#     n2 = int(input("정수 입력 2번째 : "))
#     n3 = int(input("정수 입력 3번째 : "))
#     n4 = int(input("정수 입력 4번째 : "))
#     n5 = int(input("정수 입력 5번째 : "))

#     max = n1
#     if n2 > max:
#         max = n2
#     if n3 > max:
#         max = n3
#     if n4 > max:
#         max = n4
#     if n5 > max:
#         max = n5

#     print("최대값 : ", max)

# numBig()

# def numbb():
#     print("5개 정수를 입력하면 가장 큰 값을 화면에 출력합니다.")

#     max = 0
#     cnt = 1
#     while cnt < 6:
#         n = int(input("0보다 큰 정수 한 개를 입력하세요: "))
#         if n > max:
#             max = n

#         cnt += 1
#     print("최대값 = ", max)

# numbb()


# 5 실습문제

def numb():
    n = int(input("1 ~ 100 사이의 정수를 한 개 입력하세요 : "))
    while n < 1 or n > 100:
        n = int(input("1 ~ 100 사이의 정수를 한 개 입력하세요 :"))
    print(n)

numb()