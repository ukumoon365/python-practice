# 구간 소수
# 1. 시작과 끝의 값을 입력
# 2. 시작 값 (최소 2)부터 끝 값까지 반복
#    1부터 i ** 0.5  + 1를 반복하여 나누기 -> 약수를 찾으면 반복 중지
#    약수가 자기자신과 1뿐이라면 소수 (카운트가 2라면) -> 리스트에 보관
# 3. 소수 리스트 출력

start = int(input())
end = int(input())

# 소수 리스트
primes = []

for i in range(max(2, start), end + 1):
    is_prime = True  # 소수 여부 플래그
    for j in range(2, int(i ** 0.5) + 1):  
        if i % j == 0:
            is_prime = False
            break  # 약수를 찾으면 반복 중지
    if is_prime:
        primes.append(i)

print(" ".join(map(str, primes)))