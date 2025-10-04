
from copy import deepcopy
import random

EPS = 1e-12 

def read_matrix_rows(n):
    A = []
    for i in range(n):
        row = list(map(float, input().split()))
        if len(row) != n:
            raise ValueError(f"{i+1}번째 줄에 {n}개가 아닌 {len(row)}개의 값이 입력되었습니다.")
        A.append(row)
    return A

def print_matrix(M, name=None, digits=6):
    if name:
        print(f"\n[{name}]")
    if M is None:
        print("None")
        return
    fmt = f"{{:.{digits}f}}"
    for r in M:
        print(" ".join(fmt.format(x) for x in r))

def is_close(a, b, tol=1e-9):
    return abs(a - b) <= tol

def matrices_equal(A, B, tol=1e-9):
    if A is None or B is None:
        return False
    if len(A) != len(B) or len(A[0]) != len(B[0]):
        return False
    n, m = len(A), len(A[0])
    for i in range(n):
        for j in range(m):
            if not is_close(A[i][j], B[i][j], tol):
                return False
    return True

def transposeMatrix(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]

def getMatrixMinor(A, i, j):
    return [row[:j] + row[j+1:] for row in (A[:i] + A[i+1:])]

def getMatrixDeterminant(A):
    n = len(A)
    if n == 1:
        return A[0][0]
    if n == 2:
        return A[0][0]*A[1][1] - A[0][1]*A[1][0]

    det = 0.0
    for c in range(n):
        det += ((-1)**c) * A[0][c] * getMatrixDeterminant(getMatrixMinor(A, 0, c))
    return det

def has_inverse(A):
    determinant = getMatrixDeterminant(A)
    if abs(determinant) < EPS:
        print('오류! 해당 행렬의 행렬식은 0입니다.')
        print('역행렬 계산은 불가능합니다!')
        return False
    return True

def getMatrixInverse(A):
    n = len(A)
    detA = getMatrixDeterminant(A)
    if abs(detA) < EPS:
        raise ValueError("행렬식이 0이어서 역행렬이 존재하지 않습니다.")

    if n == 1:
        return [[1.0 / A[0][0]]]

    if n == 2:
        return [
            [ A[1][1] / detA,     -A[0][1] / detA],
            [-A[1][0] / detA,      A[0][0] / detA]
        ]

    cofactors = []
    for r in range(n):
        row = []
        for c in range(n):
            minor = getMatrixMinor(A, r, c)
            row.append(((-1)**(r+c)) * getMatrixDeterminant(minor))
        cofactors.append(row)

    adjugate = transposeMatrix(cofactors)
    inv = [[adjugate[i][j] / detA for j in range(n)] for i in range(n)]
    return inv

def inverse_via_determinant(A):
    try:
        inv = getMatrixInverse(A)
        detA = getMatrixDeterminant(A)
        return inv, detA
    except ValueError:
        return None, getMatrixDeterminant(A)

def det_gauss(A):
    n = len(A)
    M = deepcopy(A)
    det = 1.0
    swaps = 0
    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[pivot_row][col]) < EPS:
            return 0.0
        if pivot_row != col:
            M[col], M[pivot_row] = M[pivot_row], M[col]
            swaps += 1
        pivot = M[col][col]
        det *= pivot
        for r in range(col + 1, n):
            factor = M[r][col] / pivot
            if abs(factor) < EPS:
                continue
            for c in range(col, n):
                M[r][c] -= factor * M[col][c]
    if swaps % 2 == 1:
        det = -det
    return det

def inverse_gauss_jordan(A):
    n = len(A)
    M = [row[:] + [0.0]*n for row in deepcopy(A)]
    for i in range(n):
        M[i][n+i] = 1.0

    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[pivot_row][col]) < EPS:
            return None  # singular
        if pivot_row != col:
            M[col], M[pivot_row] = M[pivot_row], M[col]

        pivot = M[col][col]
        for c in range(2*n):
            M[col][c] /= pivot

        for r in range(n):
            if r == col:
                continue
            factor = M[r][col]
            if abs(factor) < EPS:
                continue
            for c in range(2*n):
                M[r][c] -= factor * M[col][c]

    inv = [row[n:] for row in M]
    return inv

def random_invertible(n, lo=-3, hi=3, max_trials=1000):
    for _ in range(max_trials):
        A = [[float(random.randint(lo, hi)) for _ in range(n)] for __ in range(n)]
        for i in range(n):
            if abs(A[i][i]) < EPS:
                A[i][i] = random.choice([1.0, 2.0, -1.0, -2.0])
        if abs(det_gauss(A)) > 1e-12:
            return A
    raise RuntimeError("충분한 시도에도 역행렬 가능한 랜덤 행렬 생성에 실패했습니다. (범위/시도수 조정 필요)")

def main():
    n = int(input("Input n : ").strip())
    mode = input("랜덤 행렬을 생성할까요? (y/n) : ").strip().lower()

    if mode == "y":
        rng = input("정수 범위 입력(예: -3 3, 엔터=기본): ").strip()
        if rng:
            lo, hi = map(int, rng.split())
            A = random_invertible(n, lo=lo, hi=hi)
        else:
            A = random_invertible(n)
        print_matrix(A, name="무작위로 생성된 A")
    else:
        print(f"{n}×{n} 행렬을 행 단위로 입력하세요 (공백 구분).")
        A = read_matrix_rows(n)

    inv1, detA = inverse_via_determinant(A)
    if inv1 is None:
        print("\n[행렬식 기반 역행렬] det(A) = {:.6f}".format(detA))
        print("오류! 해당 행렬의 행렬식은 0입니다.")
        print("역행렬 계산은 불가능합니다! (수반행렬/행렬식 방법)")
    else:
        print_matrix(inv1, name=f"행렬식 기반 역행렬 (det(A) = {detA:.6f})")

    inv2 = inverse_gauss_jordan(A)
    if inv2 is None:
        print("\n[가우스-조던 기반 역행렬] 오류! 피벗이 0(또는 너무 작음)으로 판정되었습니다.")
        print("역행렬 계산은 불가능합니다! (가우스-조던 방법)")
    else:
        print_matrix(inv2, name="가우스-조던 기반 역행렬")

    if inv1 is None or inv2 is None:
        print("\n[비교] 두 방법 중 하나 이상이 역행렬을 구하지 못했습니다.")
    else:
        same = matrices_equal(inv1, inv2, tol=1e-8)
        if same:
            print("\n[비교] 두 방법으로 계산한 역행렬이 (수치 오차 허용 범위 내에서) 동일합니다.")
        else:
            print("\n[비교] 두 방법의 결과가 다릅니다. (수치 오차/입력 데이터 확인 필요)")

if __name__ == "__main__":
    main()
