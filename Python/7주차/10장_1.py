# SyntaxError 는 문법 오류
# ValueError 는 적절하지 못한 값이 함수의 인자로 전달될 때 주로 발생 : 실행 오류
# NameError 는 값이 저장되지 않은 변수(생성되지 않은)가 사용될 때 발생
# UniCodeDecodeError 는 파일을 읽을 때 파일이 저장된 인코딩 방식과 파일을 읽을 때 지정된 인코딩 방식이 다를 때 발생
# TypeError 는 허용되지 않은 자료형을 사용할 때 발생
# FileNotFoundError 는 open() 함수를 사용할 때 주어진 파일이 없으면 발생
# ZeroDivisionError 는 0으로 나눌 때 발생



# print("예외 처리 확인 프로그램")
# try:
#     s = input("정수를 입력하세요 : ")
#     n = int(s)
#     print(f"사용자가 입력한 정수 : {n}")
# except:
#     print(f"정수로 변환할 수 없는 값을 입력했습니다. 입력값 : {s}")
# print("프로그램 종료")


# lst = [1,2,3]
# idx = int(input("변경할 요소의 위치(인덱스)를 입력하세요 : "))
# n = int(input("새로운 값을 입력하세요 : "))
# lst[idx] = n
# print(lst) 
# # Value , IndexError 발생 가능성 있음

# # 모든 오류에 대해 한꺼번에 대응
# try:
#     lst = [1, 2, 3]
#     idx = int(input("변경할 요소의 위치(인덱스)를 입력하세요 : "))
#     n = int(input("새로운 값을 입력하세요 : "))
#     lst[idx] = n
#     print(lst)
# except:
#     print("오류 발생, 인덱스 범위를 벗어났거나 정수가 아닌 문자열을 입력했음")


# # 각 오류에 대해서 따로 대응
# try:
#     lst = [1, 2, 3]
#     idx = int(input("변경할 요소의 위치(인덱스)를 입력하세요 : "))
#     n = int(input("새로운 값을 입력하세요 : "))
#     lst[idx] = n
#     print(lst)
# except ValueError:
#     print("오류 발생 : 정수가 아닌 문자열을 입력했습니다.")
# except IndexError:
#     print("오류 발생 : 인덱스 범위를 벗어났습니다.")


# import sys
# try:
#     fname = "C:\\temp\\a.ini"
#     f = open(fname)
#     lines = f.readlines()
#     f.close()
# except FileNotFoundError:
#     print(f"Could not open : {fname}" )
#     print("End of the program")
#     sys.exit()
# except:
#     print("Other error occurred")
#     print("End of the program")



# filename = input("파일 이름을 입력하세요 : ")
# try:
#     f = open(filename)
# except FileNotFoundError:
#     filename = input("파일이 없습니다. 다시 파일 이름을 입력해주세요 : ")
#     f = open(filename)
# for line in f:
#     print(line.strip())
# f.close()


# 실습 문제 1
# while True:
#     filename = input("파일 이름을 입력하세요 : ")
#     try:
#         with open(filename) as f:
#             for line in f:
#                 print(line.strip())           
#             break
#     except FileNotFoundError:
#         print(f"'{filename}' 파일이 없습니다. 다시 입력해주세요. ")



# 실습 문제 2
filename = input("파일 이름 입력 : ")
try:
    f = open(filename, encoding= "cp949")
    s = f.read()
except UnicodeDecodeError:
    f = open(filename, encoding="utf-8")
    s = f.read()
f.close()

print(s)