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

## 이부분 과제부분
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