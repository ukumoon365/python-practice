# 라벨 붙은 합계
# 1. 점수 합계 계산 및 라벨과 함께 반환 함수 정의
# 2. 정보 입력
# 3. 함수 호출 및 결과 출력
def report(label: str, *scores: int) -> str:
    """
    점수 합계 계산 및 라벨과 함께 반환 함수
    
    Args:
        label (str): 라벨
        *scores (int): 임의 개수의 점수들
    
    Retruns:
        str: f"{label}: {result}" / result (int): 점수 총합  
    """
    return f"{label}: {sum(scores)}"

parts = input().split()
label = parts[0]
scores = [int(x) for x in parts[1:]]

# 결과 출력
print(report(label, *scores))
