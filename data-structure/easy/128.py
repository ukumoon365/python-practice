# cutoff 이상 학생 수

scores = [85, 92, 65, 78, 95]
cutoff = int(input())

# cutoff 이상 점수 0/1로 구분 / 합산 = 인원 수
print(sum(score >= cutoff for score in scores))
