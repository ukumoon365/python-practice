# 턴제 RPG 전투 시뮬레이션
# 1. 플레이어 hp와 몬스터 hp를 입력
# 2. 시작 멘트 출력
# 3. while문으로 무한 루프
#    플레이어 또는 몬스터의 0 이하가 되면 반복 종료
#    공격력 공식에 따라 공격계산
#    매 턴 카운트
#    매 턴 멘트 출력
#    파운드 변수로 승패 확인 후 결과 출력

turn = 0
win_found = True
player_hp = int(input())
monster_hp = int(input())

# 시작 멘트 출력
print("=== RPG 전투 시작! ===")
print(f"플레이어 HP: {player_hp} | 몬스터 HP: {monster_hp}")
print() # 빈 줄로 구분

# 무한 루프 / HP가 0이 되면 반복 종료 break
while True:
    turn += 1
    print(f"--- {turn}턴 ---")

    player_damage = 15 + (turn * 7 + 3) % 11  
    monster_hp -= player_damage
    print(f"플레이어 공격! 데미지: {player_damage} | 몬스터 HP: {monster_hp}")

    if monster_hp <= 0:     # 몬스터 사망
        break
    else:
        monster_damage = 10 + (turn * 13 + 5) % 11
        player_hp -= monster_damage
        print(f"몬스터 공격! 데미지: {monster_damage} | 플레이어 HP: {player_hp}")

    if player_hp <= 0:    # 플레이어 사망
        win_found = False
        break
    print()

print()
if win_found:
    print(f"플레이어 승리! ({turn}턴 만에 승리)")
else:
    print("몬스터 승리... (플레이어 패배)")