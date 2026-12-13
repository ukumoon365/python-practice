# N등 학생
# 1. 정수 입력 
# 2. 점수 내림차순 정렬
# 3. 해당 정수번째 학생 출력

names  = ["윤서", "지우", "민준", "서윤", "도윤"]
scores = [85, 92, 65, 78, 95]
n = int(input())

# (점수, 이름) 튜플 리스트화 / 내림차순 정렬
students = sorted(zip(scores, names), reverse = True)


# 튜플 언패킹
score, name = students[n - 1]
# n번째 학생 출력
print(f"{name}: {score}")

