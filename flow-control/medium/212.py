# 계산기 반복
# 1. 3번 반복
#    식을 입력 -> 각각 띄어쓰기를 기준으로 분류 -> 리스트 보관
#    리스트 값 [0],[2]를 [1]로 계산 -> 값을 출력
#    값을 누적하여 합산
# 2. 결과 출력

total = 0

for _ in range(3):
    # 불필요한 빈 리스트 초기화 제거 + 언패킹으로 바로 변수에 할당
    first_number, symbol, second_number = input().split()
    first_number = int(first_number)
    second_number = int(second_number)
    
    if symbol == "+":
        result = first_number + second_number
    elif symbol == "-":
        result = first_number - second_number
    elif symbol == "*":
        result = first_number * second_number
    elif symbol == "/":
        result = first_number // second_number
    print(result)
    total += result

# 결과 출력
print(f"합계: {total}")
