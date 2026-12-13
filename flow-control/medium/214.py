# 도형 넓이 계산기
# 1. 도형 종류를 입력 
# 2. 해당 도형에 필요한 값을 추가 입력
# 3. 넓이 계산
# 4. 결과 출력

shape = input()

# 도형 종류 if문
if shape == "원":
    radius = int(input())
    result = f"{(radius ** 2 * 3.14):.2f}"
elif shape == "삼각형":
    base = int(input())
    hight = int(input())
    result = f"{(base * hight / 2):.1f}"
elif shape == "사각형":
    length = int(input())
    width = int(input())
    result = str(length * width)    # 문자열로 통일

# 결과 출력
print(f"넓이: {result}")