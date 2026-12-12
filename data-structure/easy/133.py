# 점수 범위 
# 1. 시나리오 번호 입력
# 2. 해당 리스트의 최고점, 최저점의 차를 계산 및 출력
data_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
scores = data_sets[t]

# 해당 리스트의 최고점 최저점의 차를 출력
print(max(scores) - min(scores))