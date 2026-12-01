import os
from blockchain import Blockchain

# chain.json(실제 시연용)은 건드리지 않고 테스트 전용 파일을 씀
TEST_FILE = "test_chain.json"

if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)
bc = Blockchain(TEST_FILE)

print("1. user1 예매:", bc.issue_ticket("user1", "show1"))
print("2. user1→user2 70000원 양도:", bc.transfer_ticket("T1", "user1", "user2", 70000))
print("3. user1→user2 50000원 양도:", bc.transfer_ticket("T1", "user1", "user2", 50000))
print("   T1 현재 주인:", bc.get_owner("T1"))
print("4. user1 입장:", bc.use_ticket("user1"))
print("5. user2 입장:", bc.use_ticket("user2"))
print("6. user2 다시 입장:", bc.use_ticket("user2"))
print("7. 미등록자 입장:", bc.use_ticket("unknown"))
print("8. 사용된 티켓 양도:", bc.transfer_ticket("T1", "user2", "user3", 10000))
print("검증 결과:", bc.is_valid()[1])

# 위변조 테스트: 2번 블록 가격을 몰래 바꾸고 다시 불러오기
bc.chain[2].data["price"] = 100000
bc.save()
bc2 = Blockchain(TEST_FILE)
print("9. 조작 후 검증:", bc2.is_valid()[1])
print("10. 조작 후 예매:", bc2.issue_ticket("user3", "show1"))

os.remove(TEST_FILE)