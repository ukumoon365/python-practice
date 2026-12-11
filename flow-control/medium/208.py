# 가격 할인 누적
# 1. 상품 개수 입력
# 2. 개수만큼 반복
#       1) 가격 계산
# 3. 결과 출력

n = int(input())

total_price = 0

for _ in range(n):
    price = int(input())
    if price >= 10000:
        price *= 0.8
    total_price += price

# 결과 출력
print(f"총액: {int(total_price)}원")