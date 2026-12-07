# 배수를 곱한 합
# 1. 배수를 곱한 합의 계산 및 반환 함수 정의
# 2. 값 입력
# 3. 함수 호출 및 출력
def sum_scaled(factor: int, *nums: int) -> int:
    """
    배수를 곱한 합의 계산 및 반환 함수

    Args:
        factor (int): 배수
        *nums (int): 임의 개수의 정수들
    
    Returns:
        int: 배수를 곱합 합
    """
    return factor * sum(nums)

parts = input().split()
factor = int(parts[0])
nums = [int(x) for x in parts[1:]]

# 결과 출력
print(sum_scaled(factor, *nums))
