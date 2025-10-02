# # 1

# for 반복문은 정해진 횟수만큼 반복하거나 제한된 개수의 요소들을 순회하면서 처리할 때 주로 사용되는 반복문

# s = "hello"
# for ch in s:
#     print(ch)

# # 2
# 패턴 반복
# for 변수 in range(범위):
#     코드블록

# range()는 range 객체를 반환

# # 3

# range(c)        #range(0,1,2,...,c-1)
# range(c,d)      #range(c, c+1, c+2, ... ,d-1)
# range(c,d,e)    #range(c, c+e,C+2*e,...,c+n*e(c < d and e> 0 이면, c+n*e는 d보다 작은 가장 큰 정수,
#                 #                             c > d and e < 0이면, c+n*e는 d보다 큰 가장 작은 정수))

# 4


# # a = range(-5, -2)
# for a in range(-5, -2):
#     print(a)

# # a = range(-5, 3, 2)
# for a in range(-5, 3, 2):
#     print(a)

# # a = range(7, 1, -3)
# for a in range(7, 1, -3):
#     print(a)

# # a = range(7, -3, -2)
# for a in range(7, -3, -2):
#     print(a)


# # 5

# for i in range(3):
#     print("hello")


# # 6

# sum = 0
# for n in range(1, 11):
#     sum += n 
# print(sum)  # 55 출력


# # 7 실습 문제

# def num(n):
#     for i in range(1, n+1):
#         if n % i == 0:
#             print(i)

# print("12의 약수들")
# num(12)

# print("16의 약수들")
# num(16)


# # 8 실습 문제
# import random

# def flipC(n):
#     cntF = 0
#     cntB = 0

#     for i in range(n):
#         if random.randint(0,1) == 0:
#             cntF += 1
#         else:
#             cntB += 1
    
#     print(n, "번 동전을 던짐")
#     print("앞면이 나올 확률: ", cntF/n)
#     print("뒷면이 나올 확률: ", cntB/n)

# flipC(100)
# flipC(1000)
# flipC(10000)


# # 9 실습문제

# for i in range(1, 9):
#     if i < 8:
#         print(f"{i}* n", end = '\t')    # 탭 문자로 구분하기
#     else:
#         print(f"{i}*n")                 # 마지막 요소 줄 바꿈  
# for n in range(1, 11):
#     for i in range(1, 9):
#         if i < 8:
#             print(i*n, end = '\t')          # 탭 문자 구분
#         else:
#             print(i*n)                      # 마지막 요소 줄 바꿈


# # 10

# s = "What are the 10 best-selling products in this shopping mall?"
# idx = 0                         # 첫 번째 문자의 인덱스부터 시작
# while idx < len(s):
#     if s[idx].isdigit():        # idx위치의 문자가 숫자면 idx 출력
#         print(idx)
#         break
#     idx += 1


# # 11

# cnt = 0
# sum = 0
# while cnt < 10:
#     n = int(input("양의 정수를 입력하세요: "))
#     if n <= 0: 
#         continue
#     sum += n
#     cnt += 1
#     print("카운트 = ", cnt)
# print("합 = ", sum)


# 12

