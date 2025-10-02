# {} # 빈 딕서너리
# {"name": "홍길동", "age":20, "취미":["영화 감상","게임","독서"]} # 딕셔너리 예

# d = { 1: 2, False : 20, (1, 2) : "튜플" } 
# print(d[1])
# print(d[False])
# print(d[(1, 2)])

# d = {} # 비어있는 딕셔너리
# d1 = { 'a':1, 'b':2, 'c':3 }
# print(len({})) # 0
# print(len(d))  # 0
# print(len(d1)) # 3
# print(len({ 'a':1, 'b':2, 'c':3 })) # 0

# d = { "name" :"홍길동", "age" :20, "취미" :["영화 감상","게임","독서"] }

# print(d["name"]) # 홍길동
# print(d["취미"]) # ["영화 감상","게임","독서"]
# print(d["이름"]) # 오류 발생 KeyError

# #get()함수 사용
# print(d.get("name")) # 홍길동
# print(d.get("취미")) # ["영화 감상","게임","독서"]
# print(d.get("이름")) # None

# d = { 1: 2, True : 20, (1, 2) : "튜플" }
# print(d[1]) # 20 출력 True는 1 이기에 덮어쓰기 당함
# print(d[True]) # 20
# print(d[(1, 2)]) # 튜플

# d = { "name":"홍길동", "age":20, "취미" :["영화 감상","게임","독서"], "name" : "김길동" }
# print(d["name"])
# print(d["취미"])

# d = { 1: 2, False : 20, (1, 2) : "튜플" }
# d[1] = 3
# d[False] = "불린 값"
# d[(1, 2)] = [1, 2]
# d["key"] = "value"
# print(d[1])         # 3
# print(d[False])     # 불린 값
# print(d[(1, 2)])    # [1, 2]
# print(d["key"])     # value

# d = { 1: 2, False : 20, (1, 2) : "튜플" }
# d.update({1: 3, False: "불린 값", (1, 2): [1, 2], "key": "value"})

# print(d[1])         # 3
# print(d[False])     # 불린 값
# print(d[(1, 2)])    # [1, 2]
# print(d["key"])     # value

# # 기본적으로 for문과 함께 사용되면 key를 순차적으로 변수에 저장, 단 순서는 정해진 것이 없음
# d = { 1: 2, False : 20, (1, 2) : "튜플" }
# for key in d:
#     print(f"{key}:{d[key]}") # 1:2 False:20 (1, 2):"튜플"

# # keys() 함수를 이용해도 같은 결과를 얻을 수 있음
# for key in d.keys():
#     print(f"{key} : {d[key]} ") # 1:2 False:20 (1, 2):"튜플"

## values() 함수를 이용하면 값을 한 개씩 변수에 저장
# d = { 1:2, False: 20, (1, 2):"튜플" }
# for n in d.values():
#     print(n)            # 2 20 튜플

## 키와 값을 동시에 접근하고 싶으면 items() 함수 사용
# d = { 1:2, False: 20, (1, 2):"튜플" }
# for k, v in d.items():
#     print(k, v)

# # 키가 딕셔너리에 있는 지 확인
# d = { 1:2, False: 20, (1, 2):"튜플" } 
# if 1 in d:
#     print(d[1])
# else:
#     print("1은 d의 키가 아닙니다.")

# # del(딕셔너리_이름[키])
# d = { 1:2, False: 20, (1, 2):"튜플" }
# del(d[1])
# print(d) # { False: 20, (1, 2):"튜플" }

# # 실습문제 1
# sentences = """Lorem ipsum dolor sit amet, consectetuer adipiscing elit.
# Maecenas porttitor congue massa.
# Fusce posuere, magna sed pulvinar ultricies, purus lectus malesuada libero, sit amet
# commodo magna eros quis urna.
# Nunc viverra imperdiet enim."""

# # 빈 딕셔너리 생성
# d = {}

# lowerSentences = sentences.lower()
# # 각 글자들이 딕셔너리에 있는지 확인하고 1을 증가시키거나 1로 초기화
# for s in lowerSentences:
#     if s in d:
#         d[s] += 1
#     else:
#         d[s] = 1

# # 각 글자들이 딕셔너리에 있는지 확인하고 1을 증가시키거나 1로 초기화
# for k, v in d.items():
#     if k == ' ':
#         k = "SPACE"
#     elif k == '\t':
#         k = "TAB"
#     elif k == '\n':
#         k = "NEWLINE"
#     print(f"{k}:{v}")

# 실습 문제 2
guPopulation = "강남구,233363,강동구,199088,강북구,144410,강서구,267442,관악구,273736,광진구,166638,구로구,180027,금천구,114402,노원구,217272,도봉구,138120"

# 문자열에서 리스트 구성, 리스트의 요소는 구, 인구, 구, 인구,...
lst = guPopulation.split(',')  # 구분을 ',' 으로 하고 있음

# 리스트로부터 딕셔너리 생성
d = {} # 빈 딕셔너리 생성
for i in range(0, len(lst),2):  # range(시작, 끝, 단계)
    d[lst[i]] = int(lst[i+1])   # int(lst[i+1]) -> 값을 만드는 과정
                                # d[lst[i]] -> 키를 지정하고 값을 할당하는 과정
                                # i+1 번째 리스트 원소를 정수형 값으로 만든다.

# 인구 입력 받기
num = int(input("비교할 인구를 입력하세요: "))

# 딕셔너리에 있는 구/인구 정보와 인구 비교
count = 0
for gu, population in d.items():
    if population < num:
        print(f"{gu}:{population}")
        count += 1

# count == 0 이면 출력된 구가 없음
if count == 0:
    print(f"인구가 {num}보다 작은 구가 없습니다.")


# 비교를 위한 변수 초기화
min_diff = float('inf')  # 최소 차이를 저장할 변수, 처음엔 무한대(아주 큰 수)로 설정
same_gu = ""          # 가장 비슷한 구의 이름을 저장할 변수

# 딕셔너리를 순회하며 가장 차이가 적은 구 찾기
for gu, population in d.items():
    diff = abs(population - num)  # 현재 구와 입력 인구의 차이(절대값) 계산
    if diff < min_diff:  # 만약 현재 차이가 지금까지의 최소 차이보다 작다면
        min_diff = diff      # 최소 차이를 현재 차이로 업데이트
        same_gu = gu      # 가장 비슷한 구의 이름도 현재 구로 업데이트

# 최종 결과 출력
print(f"가장 비슷한 구는'{same_gu}'이며, 인구는 {d[same_gu]}명 입니다. (차이: {min_diff}명)")
