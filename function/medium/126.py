# 키워드 이름 정렬해 잇기
# 1. 키워드 인자 정렬 및 반환 함수 정의
# 2. 키워드 인자 입력
# 3. 결과 출력
def list_keys(**kwargs: str) -> str:
    """
    키워드 이름 정렬 및 반환 함수

    Args:
        kwargs (str): 임의 개수의 키워드 인자들
    
    Returns:
        str: 키워드 이름 정렬 및 ","로 연결한 문자열 반환
    """
    return ",".join(sorted(kwargs))

opts = {} # 키워드 인자 딕셔너리
for token in input().split():
    k, v = token.split("=")
    opts[k] = v

# 결과 출력
print(list_keys(**opts))