class UnbreakableAlpaca:
    def __init__(self):
        self.name = "김혁규"
        self.species = "전투형 알파카"
        self.core_mindset = "중요한 것은 꺾이지 않는 마음 (중꺾마)"
        self.tears_stacked = 9999  # 누적된 아쉬움의 눈물 (단위: 리터)

    def execute_last_dance(self, year):
        # 1급 비밀: 어느 팀 소속인지는 보안 규정상 출력할 수 없음
        if year == 2022:
            self.tears_stacked = 0
            return """
            [SYSTEM] 궁극기 '라스트 댄스'가 발동되었습니다!
            이름을 말할 수 없는 동료들과 함께 마침내 세계 대회 우승 컵을 들어 올립니다.
            알파카가 기쁨의 탭댄스를 추며 전 세계 팬들의 눈물샘을 폭발시킵니다. 🦙💃🏆
            """
        else:
            self.tears_stacked += 500
            return "눈물을 닦으며 다음 넥서스를 부수기 위해 칼을 갑니다."

# 데프트의 서사 실행
deft = UnbreakableAlpaca()
print(f"[{deft.name} 패시브] {deft.core_mindset}")
print(deft.execute_last_dance(2022))
