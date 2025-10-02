# # 1
# list= [2, 4, 8, 7, 9]
# print(list[:5:2])


# # 2
# a = [1,3,5,7,9,7,5,3,1]
# a.remove(5) 
# print(a)  #[1, 3, 7, 9, 7, 5, 3, 1]
# a.remove(3)
# print(a)  #[1, 7, 9, 7, 5, 3, 1]
# a.remove(3) 
# print(a)  #[1, 7, 9, 7, 5, 1]


# # 3
# a = [1,5,7,5,7,5,3,1]

# print(a.count(5)) #3
# print(a.count(3)) #1
# print(a.count(7)) #2


# # 4
# a = [4, 8, 7, 2, 1]   요소 in 배열  <- 존재 여부 True/ False로 
# print(8 in a) #True
# print(9 in a) #False


# # 5
# a = [4, 8, 7, 2, 1]  #배열.index(확인요소) <- 인덱스 위치 확인
# print(a.index(8)) #1  
# print(a.index(1)) #4


## 6
# a = [4, 8, 7, 2, 1]
# a.insert(2, 5) #insert(x,y) x index 위치에 y 삽입
# print(a) #[4, 8, 5, 7, 2, 1]
# a.insert(1,[1,6])
# print(a) #[4, [1, 6], 8, 5, 7, 2, 1]


# # 7
# a = [4,8,7,2,1]
# a.sort()
# print(a) #[1, 2, 4, 7, 8]
# a.append('a')
# print(a) #[1, 2, 4, 7, 8, 'a']
# a.sort()
# print(a) #TypeError: not supported between instances of 'str' and 'int'


# # 8
# b = ['g', 'o', 'o', 'd']
# b.sort()
# print(b) #['d', 'g', 'o', 'o']


# # 9
# a = [4, 8, 7, 2, 1]
# a.reverse()
# print(a) #[1, 2, 7, 8, 4]

# # 10
# a = [4, 8, 7, 2, 1]
# for n in a:
#     print(n) # 4 8 7 2 1

# l = [1, 'g', 'h', 2, "abc"]
# for n in l:
#     print(n) # 1 g h 2 abc

# # 리스트에서 4보다 큰 정수만 출력
# for n in a:
#     if n > 4:
#         print(n) # 8 7


# # 실습문제 1
# def InputInt(n):
#     list = []
#     for i in range(n): # n번 반복하겠다는 의미
#         num = int(input("정수를 입력하세요 : ")) #사용자로부터 키보드 입력을 받는 부분
#         list.append(num) # 리스트의 맨 끝에 새로운 요소를 추가하는 메서드
#     return list # 반복문이 모두 실행된 후, 모든 정수가 추가된 list를 반환

# list1 = InputInt(5)
# print(list1)

# for n in list1:
#     print(n)


# 실습문제 2
def createDivisorsList(n):
    list = []
    for i in range(1, n+1):
        if n % i == 0:
            list.append(i)
    return list
# 사용자로부터 정수 입력받기
n = int(input("1000이하의 정수 한 개를 입력하세요 : "))

# 약수 리스트 생성
list1 = createDivisorsList(n)
print(list1) # 약수 리스트 확인을 위해 화면에 출력

# 약수의 합 구하기
sum = 0
for i in list1:
    sum += i
print(f"약수들의 총 합 : {sum}") # 합계 출력