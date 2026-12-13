# dict 평균 점수
# 1. 시나리오 번호 입력
# 2. 평균 점수 계산
# 3. 출력
data_sets = [
    {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95},
    {"A": 80, "B": 90, "C": 70},
    {"X": 50, "Y": 60},
]
t = int(input())
scores = data_sets[t]

# 평균 계산
average = sum(scores.values()) / len(scores)

# 결과 출력 
print(f"평균: {average:.1f}")