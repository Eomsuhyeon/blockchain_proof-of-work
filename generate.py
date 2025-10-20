import hashlib
import json

# 거래 목록
transactions = [
    "$: 50 From Alice To Bob",
    "$: 120 From Carol -> Dave",
    "$: 7.25 From Eve -> Frank",
    "$: 250 From Grace -> Heidi",
    "$: 15 From Ivan -> Judy",
    "$: 999.99 From Karl -> Laura",
    "$: 3.50 From Mallory -> Nathan",
    "$: 45 From Olivia -> Paul",
    "$: 60 From Quinn -> Rachel",
    "$: 180 From Steve -> Trudy"
]

# 목표값 (2^240)
TARGET = 2**240

# 이전 블록 해시
prev_hash = "0"

# 채굴된 블록을 담아둘 리스트
blocks = []

for i, tx in enumerate(transactions, start=1):
    nonce = 0 #Nonce초기값. 0부터 시작해 실패할 때마다 +1
    while True:
        # 블록 데이터 구성
        block_data = f"Block:{i}|Nonce:{nonce}|Tx:{tx}|Prev:{prev_hash}"
        # SHA256 해시
        hash_val = hashlib.sha256(block_data.encode()).hexdigest()
        # 조건 검사
        if int(hash_val, 16) < TARGET:
            print(f"Block {i} mined! Nonce={nonce}")
            block = {
                "Block": i,
                "Nonce": nonce,
                "Tx": tx,
                "Prev": prev_hash,
                "Hash": hash_val
            }
            blocks.append(block)
            prev_hash = hash_val  # 다음 블록에 넘김
            break
        nonce += 1

# 블록 파일 저장
for b in blocks:
    with open(f"block{b['Block']}.txt", "w") as f:
        json.dump(b, f, indent=4)
