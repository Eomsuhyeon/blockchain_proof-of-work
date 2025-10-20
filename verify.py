import hashlib
import json
import glob

TARGET = 2**240  # 난이도 기준

# block1.txt ~ block10.txt 자동 탐색 (숫자 순 정렬)
block_files = sorted(glob.glob("block*.txt"),
                     key=lambda x: int(x.split('block')[1].split('.txt')[0]))

prev_hash = "0"  # 첫 블록의 Prev 기준값
all_valid = True  # 전체 체인 유효성 상태

for filename in block_files:
    with open(filename, "r") as f:
        block = json.load(f)

    # 블록 데이터 재구성 (채굴 때와 동일하게)
    data = f"Block:{block['Block']}|Nonce:{block['Nonce']}|Tx:{block['Tx']}|Prev:{block['Prev']}"
    computed_hash = hashlib.sha256(data.encode()).hexdigest()

    # 1. 해시값 일치 여부
    if computed_hash != block["Hash"]:
        print(f"{filename}: Hash mismatch!")
        all_valid = False

    # 2. 난이도(2^240) 조건
    if int(block["Hash"], 16) >= TARGET:
        print(f"{filename}: Hash above target!")
        all_valid = False

    # 3. 체인 연결 확인
    if block["Prev"] != prev_hash:
        print(f"{filename}: Previous hash mismatch!")
        all_valid = False

    # 4. 모든 조건 통과 시
    if (
        computed_hash == block["Hash"]
        and int(block["Hash"], 16) < TARGET
        and block["Prev"] == prev_hash
    ):
        print(f"{filename}: Valid!")

    # 다음 블록 검증 시 연결값 갱신
    prev_hash = block["Hash"]

# 전체 요약 출력
if all_valid:
    print("\n All blocks verified successfully!")
else:
    print("\n Some blocks failed verification.")
