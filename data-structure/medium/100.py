# 허용 목록 검사
# 1. 정수 입력
# 2. n번 반복 -> 문자열 입력
# 3. 허용 목록 포함 검사 및 결과 출력

allowed = {"apple", "banana", "cherry", "date", "fig"}
n = int(input())

# n번 단어 입력 받아 set으로 저장
words_set = {input() for _ in range(n) }

# 부분집합으로 포함 유무 검사
if words_set <= allowed:
    print("모두 포함")
else:
    print("미포함 있음")