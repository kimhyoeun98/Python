# def getSecondWord(s):
#     s = s.strip()
#     pos1 = s.find(' ')
#     pos2 = s.find('\t')
#     pos3 = s.find('\n')
#     p1 = max(pos1, pos2, pos3) + 1
#     s2 = s[p1:]
#     pos1 = s2.find(' ')
#     pos2 = s2.find('\t')
#     pos3 = s2.find('\n')
#     p2 = max(pos1, pos2, pos3)
#     if p2 == -1:
#         p2 = len(s)
#     else:
#         p2 += p1
#     return s[p1:p2]



# print(getSecondWord("what a beautiful day"))
# print(getSecondWord("beautiful day"))



# def merge_and_sort(list1, list2):
#     """두 개의 정렬된 리스트를 받아 하나로 합쳐 정렬한 후 반환하는 함수"""
#     # 두 리스트를 + 연산자로 합치고 sorted() 함수로 정렬
#     combined_list = sorted(list1 + list2)
#     return combined_list

# # 문제에 주어진 두 리스트
# list_a = [1, 5, 8, 10, 14]
# list_b = [2, 4, 5, 9]

# # 함수를 호출하여 결과 얻기
# final_list = merge_and_sort(list_a, list_b)

# # 결과 출력
# print(final_list)

# import math

# def distance(p1, p2):
#     """n차원 공간의 두 점 p1, p2 사이의 거리를 계산하는 함수 (zip 미사용)"""
#     sum_of_squares = 0
    
#     # 0부터 리스트의 마지막 인덱스까지 반복
#     for i in range(len(p1)):
#         # i번째 인덱스를 사용해 각 리스트의 요소에 접근
#         x = p1[i]
#         y = p2[i]
        
#         diff = x - y
#         sum_of_squares += diff ** 2
    
#     return math.sqrt(sum_of_squares)

# # --- 테스트 ---
# point1 = [10, 10, 10, 10]
# point2 = [20, 20, 20, 20]

# dist = distance(point1, point2)
# print(f"두 점 사이의 거리: {dist}")

import math

def distance(p1, p2):
    """두 점 p1, p2 사이의 거리를 계산하는 함수"""
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

def get_triangle_points():
    """사용자로부터 세 꼭짓점의 좌표를 입력받아 리스트로 반환하는 함수"""
    print("삼각형의 세 꼭짓점 좌표 (x, y)를 차례대로 입력해주세요.")
    
    x1 = float(input("첫 번째 점의 x좌표: "))
    y1 = float(input("첫 번째 점의 y좌표: "))
    x2 = float(input("두 번째 점의 x좌표: "))
    y2 = float(input("두 번째 점의 y좌표: "))
    x3 = float(input("세 번째 점의 x좌표: "))
    y3 = float(input("세 번째 점의 y좌표: "))
    
    return [[x1, y1], [x2, y2], [x3, y3]]

def calculate_triangle_area(points):
    """꼭짓점 좌표 리스트를 이용해 삼각형의 면적을 계산하는 함수 (헤론 공식)"""
    p1, p2, p3 = points[0], points[1], points[2]

    # 1. 세 변의 길이(a, b, c)를 구합니다.
    a = distance(p2, p3)
    b = distance(p1, p3)
    c = distance(p1, p2)
    
    # 2. 헤론 공식을 적용합니다.
    s = (a + b + c) / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    
    return area

# --- 메인 프로그램 실행 ---
if __name__ == "__main__":
    # 함수 1: 사용자로부터 좌표 입력받기
    triangle_coordinates = get_triangle_points()
    
    # 함수 2: 입력받은 좌표로 면적 계산하기
    area = calculate_triangle_area(triangle_coordinates)
    
    # 최종 결과 출력
    print(f"\n입력된 좌표: {triangle_coordinates}")
    print(f"계산된 삼각형의 면적: {area:.2f}")