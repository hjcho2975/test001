def calculate(a, op, b):
    if op == '+': return a + b
    if op == '-': return a - b
    if op == '*': return a * b
    if op == '/':
        if b == 0:
            return "오류: 0으로 나눌 수 없습니다"
        return a / b
    return "오류: 알 수 없는 연산자"

tests = [
    (10, '+', 5),
    (10, '-', 3),
    (4,  '*', 7),
    (20, '/', 4),
    (9,  '/', 0),
]

print("=== 계산기 테스트 ===")
for a, op, b in tests:
    result = calculate(a, op, b)
    print(f"  {a} {op} {b} = {result}")
