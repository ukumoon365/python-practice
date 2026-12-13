# 기준 초과 개수
# 1. 기준 초과 개수 카운트 및 반환 함수
# 2. 정보 입력
# 3. 함수 호출 및 출력
def count_above(threshold: int, *nums: int) -> int:
    """
    기준 초과 개수 카운트 및 반환 함수

    Args:
        threshold (int): 초과 기준 값
        *nums (int): 임의 개수의 정수들
    
    Returns:
        int: 기준 값 초과 개수 값 반환
    """
    
    return sum(n > threshold for n in nums )

parts = input().split()
threshold = int(parts[0])
nums = [int(x) for x in parts[1:]]

# 결과 출력
print(count_above(threshold, *nums))