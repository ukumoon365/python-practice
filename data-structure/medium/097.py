# 단어 종류 개수
# 1. 중복 제거
# 2. 개수 출력

words = input().split()

# 집합으로 중복 제거
words_set = set(words)

# 결과 출력
print(len(words_set))