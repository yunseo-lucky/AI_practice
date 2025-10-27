import random

# 적합도 함수: 최대화하려는 간단한 예제 (x^2)
def fitness(x):
    return x ** 2

# 초기 개체군 생성
population = [random.randint(0, 31) for _ in range(6)]

for generation in range(10):
    # 적합도 계산
    scores = [fitness(x) for x in population]

    # 선택 (상위 절반)
    sorted_pop = [x for _, x in sorted(zip(scores, population), reverse=True)]
    parents = sorted_pop[:3]

    # 교차
    children = []
    for i in range(len(parents)):
        p1, p2 = random.sample(parents, 2)
        cut = random.randint(1, 4)
        c = ((p1 >> cut) << cut) | (p2 & ((1 << cut) - 1))
        children.append(c)

    # 돌연변이
    for i in range(len(children)):
        if random.random() < 0.1:
            children[i] ^= 1 << random.randint(0, 4)

    # 세대 교체
    population = parents + children
    best = max(population, key=fitness)
    print(f"{generation+1}세대 최고 해: {best}, 적합도: {fitness(best)}")

print("최종 최고 해:", max(population, key=fitness))
