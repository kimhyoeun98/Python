# with open("t.txt","w") as f:
#     f.write("hello")


# with open("python.txt", "w", encoding="utf-8") as f: #한글 인코딩
#     f.write("파이썬을 이용한 파일 입출력")


# with open("python.txt", encoding="utf-8") as f:
#     print(f.read()) # 출력

# # 실습 문제 1
# inputfile1 = input("첫번째 파일 이름을 입력하세요 : ")
# inputfile2 = input("두번째 파일 이름을 입력하세요 : ")
# inputfile3 = input("저장할 파일 이름을 입력하세요 : ")
# with open(inputfile1) as f1:
#     s1 = f1.read()
# with open(inputfile2) as f2:
#     s2 = f2.read()
# with open(inputfile3,"w") as f3:
#     f3.write(s1 + s2)

# # 다른 방법
# inputfile1 = input("첫번째 파일 이름을 입력하세요 : ")
# inputfile2 = input("두번째 파일 이름을 입력하세요 : ")
# outputfile = input("저장할 파일 이름을 입력하세요 : ")

# # 먼저 결과 파일을 쓰기 모드로 엽니다.
# with open(outputfile, "w") as f_out:
#     # 첫 번째 파일을 열어서 한 줄씩 읽고 결과 파일에 씁니다.
#     with open(inputfile1) as f_in1:
#         for line in f_in1:
#             f_out.write(line)
    
#     # 두 번째 파일을 열어서 한 줄씩 읽고 결과 파일에 씁니다.
#     with open(inputfile2) as f_in2:
#         for line in f_in2:
#             f_out.write(line)

# print(f"'{outputfile}' 파일에 성공적으로 저장되었습니다.")


# 실습 문제 2
# lineNum = 1
# found = False
# filename = input("파일 이름을 입력하세요 : ")
# findStr =  input("검색할 문자열을 입력하세요 : ")
# with open(filename) as f:
#     for line in f:
#         if findStr in line:
#             found = True
#             print(f"{lineNum}:{line.strip()}")
#         lineNum += 1

# if found == False:
#     print("검색 단어가 없습니다.")

# 다른 방식, 리스트를 이용
# lineNum = 1
# filename = input("파일 이름을 입력하세요 : ")
# findStr =  input("검색할 문자열을 입력하세요 : ")

# # 찾은 라인들을 저장할 빈 리스트를 만듭니다.
# matching_lines = []

# with open(filename) as f:
#     for line in f:
#         if findStr in line:
#             # 찾으면 리스트에 '줄번호:내용' 형태로 추가합니다.
#             matching_lines.append(f"{lineNum}:{line.strip()}")
#         lineNum += 1

# # 반복문이 끝난 후, 리스트에 내용이 있는지 확인합니다.
# if not matching_lines: # 리스트가 비어있다면 True가 됩니다.
#     print("검색 단어가 없습니다.")
# else:
#     # 리스트에 내용이 있다면, 저장된 모든 내용을 출력합니다.
#     for match in matching_lines:
#         print(match)