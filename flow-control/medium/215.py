# 성적 히스토그램
# 1. 학생 수 입력
# 2. 학생 수 만큼 반복
#    1) 점수 입력
#    2) 10점 구간별 학생 구별  -> 리스트에 값 보관
# 3. 결과 출력

n = int(input())

# 점수 구간 딕셔너리
grade_section = {"0~9":[], "10~19":[], "20~29":[], "30~39":[], "40~49":[], "50~59":[], "60~69":[], \
                "70~79":[], "80~89":[], "90~100":[]}

# n번 반복 for문
for _ in range(n):
    score = int(input()) # 점수 입력
    # 점수 분류 if문
    if 90 <= score <= 100:
        grade_section["90~100"].append(score)
    elif 80 <= score <= 89:
        grade_section["80~89"].append(score)
    elif 70 <= score <= 79:
        grade_section["70~79"].append(score)
    elif 60 <= score <= 69:
        grade_section["60~69"].append(score)
    elif 50 <= score <= 59:
        grade_section["50~59"].append(score)
    elif 40 <= score <= 49:
        grade_section["40~49"].append(score)
    elif 30 <= score <= 39:
        grade_section["30~39"].append(score)
    elif 20 <= score <= 29:
        grade_section["20~29"].append(score)
    elif 10 <= score <= 19:
        grade_section["10~19"].append(score)
    elif 0 <= score <= 9:
        grade_section["0~9"].append(score)

# 결과 출력
for section in grade_section:
    if grade_section[section]:
        print(f"{section}: {'#' * len(grade_section[section])}")
