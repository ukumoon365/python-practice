# 첫 중복 발견
# 1. 정수 입력
# 2. n번 반복
#       1) 단어 입력
#       2) 중복 검사
#           1. 중복 있을 때 반복 종료 및 출력
#           2. 중복 없을 때 반복 종료
n = int(input())

# 중복 확인 set
seen = set()
# n번 만큼 단어 입력
for _ in range(n):
    word = input()
    # 중복 검사 후 중복 시 반복 종료 / 중복 단어 출력
    if word in seen:
        print(word)
        break
    seen.add(word) # 집합에 단어 추가
else: # break 없이 반복 종료시
    print("중복 없음")
