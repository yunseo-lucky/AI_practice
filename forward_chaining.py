# 전방향 추론 예시 (Forward Chaining - PPT 124쪽 버전)

rules = [
    ("체모가 있다", "포유류이다"),
    ("포유류이다 and 젖을 먹인다", "육식동물이다"),
    ("육식동물이다 and 이빨이 있다", "개이다"),
    ("육식동물이다 and 발톱이 있다", "고양이이다"),
    ("포유류이다 and 발톱이 있다", "곰이다"),
]

facts = {"체모가 있다", "젖을 먹인다", "이빨이 있다"}  # PPT의 F1~F3에 해당
new_facts = set()

print("초기 사실 집합:", facts)
print("-" * 40)

changed = True
while changed:
    changed = False
    for cond, result in rules:
        if "and" in cond:
            parts = [x.strip() for x in cond.split("and")]
            if all(p in facts for p in parts) and result not in facts:
                facts.add(result)
                new_facts.add(result)
                print(f"규칙 발화: {cond} → {result}")
                changed = True
        elif cond in facts and result not in facts:
            facts.add(result)
            new_facts.add(result)
            print(f"규칙 발화: {cond} → {result}")
            changed = True

print("-" * 40)
print("최종 사실 집합:", facts)
