try:
    n = int(input())
    db = {}
    for _ in range(n):
        str = input()
        if str in db:
            db[str] += 1
            print(f"{str}{db[str]}")
        else:
            db[str] = 0
            print("OK")
except Exception:
    print("Ошибка")