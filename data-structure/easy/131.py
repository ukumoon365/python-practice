# 최고점 학생 이름
# 1. 시나리오 번호 입력
# 2. 최댓값, 인덱스 반환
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

# max시퀀스로 최댓값 반환
max_score = max(scores)
# 최고점의 인덱스 반환
max_score_index = scores.index(max_score)

# 최고점의 학생 이름 출력
print(names[max_score_index])