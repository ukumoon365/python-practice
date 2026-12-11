# 점수 오름차순 명단
# 1. 시나리오 번호 입력
# 2. 튜플리스트로 중복 제거
# 3. 오름차순 정리
# 4. 출력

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

# (이름, 점수) 튜플 리스트
total_list = [(score, name) for score, name in zip(scores, names)]
# 오름차순으로 정리
total_list.sort()

# 리스트 순회로 한줄에 한명씩 출력
for score, name in total_list:
    print(f"{name}: {score}")