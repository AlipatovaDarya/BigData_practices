try:
    dict = {}
    operations = {'read': 'r', 'write':'w', 'execute': 'x'}
    k = int(input())
    for _ in range(k):
        inputs = input().split()
        dict[inputs[0]] = set(inputs[1:])

    m = int(input())
    for i in range(m):
        inputs = input().split()
        if (operations[inputs[0]] in dict[inputs[1]]):
            print("OK")
        else:
            print("Access denied")
except Exception:
    print("Ошибка")
