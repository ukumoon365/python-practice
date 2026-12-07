# 별 마름모
# 1. 홀수 입력
# 2. 반복문을 통해 마름모 출력
#    별 개수를 1 ~ n 까지 피라미드 모양 출력
#    별 개수를 n - 1  ~ 1 까지 역삼각형 모양 출력

n = int(input())

# 피라미드 별 출력
for star_count in range (1, n + 1, 2):
    print(" " * ((n - star_count) // 2) + "*" * star_count)
# 역피라미드 별 출력
for star_count in range(n - 2, 0, -2):
    print(" " * ((n - star_count) // 2) + "*" * star_count)
