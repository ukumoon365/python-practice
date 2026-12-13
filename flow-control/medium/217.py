# 가위바위보 N판
# 1. 판 수 입력
# 2. N번 반복
#   1) 컴퓨터 패턴 반복 (바위, 가위, 보) / 승 패 무 판별 / 각각 결과 저장
# 3. 결과 출력

n = int(input())
play_count = 0
win_count = 0
lose_count = 0
draw_count = 0
computer_pattern = ["바위", "보", "가위"]
# kye = player / value = computer
win_dict = {"보":"바위", "바위":"가위", "가위":"보"}
found = False

for i in range(n):
    player = input()
    computer = computer_pattern[i % 3]
    if computer == player:
        draw_count += 1
        result = "무"
    elif win_dict[player] == computer:
        win_count += 1
        result = "승"
    else:
        lose_count += 1
        result = "패"
    print(f"{i + 1}판: 플레이어({player}) vs 컴퓨터({computer}) -> {result}")
print(f"전적: {win_count}승 {lose_count}패 {draw_count}무")