import random

# 집합 A = {1,2,3,4,5}
A = [1, 2, 3, 4, 5]
N = len(A)


# -----------------------------
# 0. 관계 행렬 입력 / 랜덤 생성
# -----------------------------
def input_relation_matrix():
    """사용자로부터 5x5 관계 행렬을 입력받는 함수"""
    print("집합 A = {1,2,3,4,5} 에 대한 5x5 관계행렬을 입력하세요.")
    print("(각 줄에 0과 1을 공백으로 구분하여 5개씩 입력)")

    R = []
    for i in range(N):
        while True:
            row = input(f"{i+1}번째 행: ").split()
            if len(row) == 5 and all(x in ("0", "1") for x in row):
                R.append([int(x) for x in row])
                break
            else:
                print("잘못된 입력입니다. 0과 1 다섯 개를 입력하세요.")
    return R


def generate_random_relation(p_one=0.5):
    """
    랜덤 관계 행렬을 생성하는 함수.
    p_one: 1이 될 확률 (기본 0.5)
    """
    R = []
    for i in range(N):
        row = []
        for j in range(N):
            # 0 또는 1을 확률 p_one로 결정
            val = 1 if random.random() < p_one else 0
            row.append(val)
        R.append(row)
    return R


# -----------------------------
# 1. 관계 성질 판별 함수들
# -----------------------------
def is_reflexive(R):
    """반사 관계인지 확인: 모든 i에 대해 (i,i)가 포함되어야 함"""
    for i in range(N):
        if R[i][i] != 1:
            return False
    return True


def is_symmetric(R):
    """대칭 관계인지 확인: (i,j)가 있으면 (j,i)도 있어야 함"""
    for i in range(N):
        for j in range(N):
            if R[i][j] != R[j][i]:
                return False
    return True


def is_transitive(R):
    """추이 관계인지 확인: (i,j), (j,k) 있으면 (i,k)도 있어야 함"""
    for i in range(N):
        for j in range(N):
            if R[i][j] == 1:
                for k in range(N):
                    if R[j][k] == 1 and R[i][k] == 0:
                        return False
    return True


def is_equivalence(R):
    """동치 관계인지 한 번에 판별"""
    return is_reflexive(R) and is_symmetric(R) and is_transitive(R)


# -----------------------------
# 2. 관계 행렬 출력
# -----------------------------
def print_matrix(R):
    for i in range(N):
        print(" ".join(str(R[i][j]) for j in range(N)))


# -----------------------------
# 3. 동치류 계산 및 출력
# -----------------------------
def equivalence_classes(R):
    """
    동치 관계라고 가정하고,
    각 원소 a에 대해 [a] = { b in A | (a,b) ∈ R } 를 계산
    """
    classes = []
    for i in range(N):
        eq_class = []
        for j in range(N):
            if R[i][j] == 1:
                eq_class.append(A[j])
        classes.append(eq_class)
    return classes


def print_equivalence_classes(R, title="동치류"):
    print(f"\n[{title}]")
    classes = equivalence_classes(R)
    for i, eq_class in enumerate(classes):
        print(f"{A[i]}의 동치류: {{{', '.join(map(str, eq_class))}}}")


# -----------------------------
# 4. 폐포(closure) 함수들
# -----------------------------
def reflexive_closure(R):
    """반사 폐포: 모든 (i,i)를 추가"""
    new_R = [row[:] for row in R]
    for i in range(N):
        new_R[i][i] = 1
    return new_R


def symmetric_closure(R):
    """대칭 폐포: (i,j)가 있으면 (j,i)도 추가"""
    new_R = [row[:] for row in R]
    for i in range(N):
        for j in range(N):
            if new_R[i][j] == 1:
                new_R[j][i] = 1
    return new_R


def transitive_closure(R):
    """추이 폐포: Warshall 알고리즘"""
    new_R = [row[:] for row in R]
    for k in range(N):
        for i in range(N):
            for j in range(N):
                if new_R[i][j] == 1 or (new_R[i][k] == 1 and new_R[k][j] == 1):
                    new_R[i][j] = 1
    return new_R


def check_and_print_properties(R, title="관계"):
    print(f"\n===== {title} =====")
    print("관계 행렬:")
    print_matrix(R)

    r = is_reflexive(R)
    s = is_symmetric(R)
    t = is_transitive(R)

    print("\n성질 판별 결과:")
    print(f"반사(reflexive): {'예' if r else '아니오'}")
    print(f"대칭(symmetric): {'예' if s else '아니오'}")
    print(f"추이(transitive): {'예' if t else '아니오'}")

    if is_equivalence(R):
        print("=> 이 관계는 동치 관계입니다.")
        print_equivalence_classes(R, title="동치 관계의 동치류")
    else:
        print("=> 이 관계는 동치 관계가 아닙니다.")


# -----------------------------
# 5. main 부분
# -----------------------------
def main():
    print("=== 관계 행렬 입력 방식 선택 ===")
    print("1. 직접 입력")
    print("2. 랜덤 생성")
    choice = input("번호를 선택하세요 (1/2): ").strip()

    if choice == "2":
        # 랜덤 생성 선택
        print("\n랜덤 관계 행렬을 생성합니다.")
        R = generate_random_relation(p_one=0.5)

        print("\n[랜덤 생성된 관계 행렬]:")
        print_matrix(R)
    else:
        # 기본은 직접 입력
        R = input_relation_matrix()

    # (1) 원래 관계에 대해 동치 관계 여부 판별
    check_and_print_properties(R, title="원래 관계 R")

    # (2) 반사/대칭/추이 폐포 각각 구해서 출력 및 동치 여부 재판별
    # 2-1. 반사 폐포
    R_ref = reflexive_closure(R)
    check_and_print_properties(R_ref, title="반사 폐포 R_ref")

    # 2-2. 대칭 폐포
    R_sym = symmetric_closure(R)
    check_and_print_properties(R_sym, title="대칭 폐포 R_sym")

    # 2-3. 추이 폐포
    R_tran = transitive_closure(R)
    check_and_print_properties(R_tran, title="추이 폐포 R_tran")

    # (선택) 반사+대칭+추이를 모두 
    #  만족하는 '동치 폐포'
    R_equiv_closure = transitive_closure(
        symmetric_closure(
            reflexive_closure(R)
        )
    )
    check_and_print_properties(R_equiv_closure, title="동치 폐포 (반사+대칭+추이 적용)")


if __name__ == "__main__":
    main()
