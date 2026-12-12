# 최저점 학생 이름
# 1. 시나리오 번호 입력
# 2. 최소값, 인덱스 반환
# 3. 이름 출력

names_sets = [
    ["윤서", "지우", "민준", "서윤", "도윤"],
    ["A", "B", "C"],
    ["X", "Y"],
]
scores_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
names = names_sets[t]
scores = scores_sets[t]


min_score = min(scores) # 최솟값 반환

min_score_index = scores.index(min_score) # 최솟값 인덱스 반환

# 최저점 학생 이름 출력
print(names[min_score_index])