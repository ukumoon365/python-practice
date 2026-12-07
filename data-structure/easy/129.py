# N점 이상 학생 명단
# 1. n점 이상 학생 판별 -> 리스트화
# 2. 결과 출력

names  = ["윤서", "지우", "민준", "서윤", "도윤"]
scores = [85, 92, 65, 78, 95]
n = int(input())

# n 이상의 점수인 학생만 리스트화
n_over_students = [name for name, score in zip(names, scores) if score >= n]

# 결과 출력
print(" ".join(n_over_students))