# 집합 {} 으로 표현
# set()함수에 iterable 객체를 전달해서 생성
# set()함수에 range객체, 문자열, 리스트, 튜플 등 전달 하면 여러 개 요소가 있는 집합 생성


# # 단일 요소 추가
# a = set([1, 2, 3])
# a.add("string")
# print(a) # {1, 2, 3, 'string'} 출력


# # update() 함수 여러개 요소 추가
# a = set([1, 2, 3])
# a.update("string")
# print(a) # {1, 2, 3, 'n', 'r', 'i', 'g', 's', 't'}


# # 교집합 
# # 1. & 연산자 이용
# s1 = { 1, 2, 20, (1, 2), "string"}
# s2 = { 1, 2 ,3 }
# ints = s1 & s2
# print(ints) # {1, 2}
# # 2. intersection() 함수 이용 가능
# use_ints = s1.intersection(s2)
# print(use_ints) # {1, 2}


# # 합집합
# # 1. | 연산자 이용
# s1 = { 1, 2, 20, (1, 2), "string"}
# s2 = { 1, 2 ,3 }
# unions = s1 | s2
# print(unions) # {1, 2, (1, 2), 20, 3, 'string'}
# # 2. union() 함수 이용
# use_unions = s1.union(s2)
# print(use_unions) # {1, 2, (1, 2), 20, 3, 'string'}


# # 차집합
# # 1. - 연산자 이용
# s1 = { 1, 2, 20, (1, 2), "string"}
# s2 = { 1, 2 ,3 }
# diffs = s1 - s2
# print(diffs) # {(1, 2), 20, 'string'}
# # 2. difference() 함수 이용
# use_diffs = s1.difference(s2)
# print(use_diffs) # {(1, 2), 20, 'string'}


# # 요소가 집합에 있는지 확인
# # in 사용 -> 요소 in 집합 #True or False
# s1 = { 1, 2, 20, (1, 2), "문자열" }
# if 1 in s1:
#     print("1은 셋 s1에 포함되어있습니다. ")
# else:
#     print("1은 셋 s1에 포함되어있지 않습니다.")


# # 집합을 리스트로 변환 list()
# s1 = { 1, 2, 20, (1, 2), "문자열" }
# lst1 = list(s1)
# print(lst1) # [1, 2, (1, 2), 20, '문자열']



# # 실습 문제 3
# import random

# numSet = set() # 빈 집합 생성
# # 무작위로 10개의 중복되지 않는 숫자 생성
# while True:
#     n = random.randint(1, 45)
#     numSet.add(n)
#     if len(numSet) == 6:
#         break
# # 리스트로 변환 후 출력
# numList = list(numSet)
# for n in numList:
#     print(n, end=' ')

# 리스트로 구성
import random
numList = []
while(True):
    n = random.randint(1, 45)
    if n not in numList:
        numList.append(n)
    if len(numList) == 6:
        break
for n in numList:
    print(n, end=' ')