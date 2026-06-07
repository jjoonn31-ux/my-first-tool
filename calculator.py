def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "오류: 0으로 나눌 수 없습니다"
    return a / b

def main():
    print("=== 간단한 계산기 ===")
    print("연산자: + - * /  |  종료: q")

    while True:
        print()
        expr = input("계산식 입력 (예: 3 + 5): ").strip()

        if expr.lower() == 'q':
            print("종료합니다.")
            break

        parts = expr.split()
        if len(parts) != 3:
            print("형식이 올바르지 않습니다. 예: 3 + 5")
            continue

        try:
            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])
        except ValueError:
            print("숫자를 올바르게 입력해 주세요.")
            continue

        if op == '+':
            result = add(a, b)
        elif op == '-':
            result = subtract(a, b)
        elif op == '*':
            result = multiply(a, b)
        elif op == '/':
            result = divide(a, b)
        else:
            print(f"지원하지 않는 연산자입니다: {op}")
            continue

        print(f"결과: {result}")

if __name__ == "__main__":
    main()
