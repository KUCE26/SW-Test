def main():
    p, k = input().split()
    k = int(k)
    low = 1
    for i in range(1, len(p)):  # 같은 길이의 가장 작은 수
        low *= 10

    count = 0
    first = -1
    for x in range(low, low * 10):
        if x % k != 0:
            continue
        s = str(x)
        ok = True
        for i in range(len(p)):
            if p[i] != "?" and p[i] != s[i]:  # 남아 있는 숫자와 일치
                ok = False
            if i > 0 and s[i] == s[i - 1]:  # 이웃한 자리는 달라야 해요
                ok = False
        if ok:
            count += 1
            if first == -1:  # 작은 수부터 보므로 처음 것
                first = x
    print(count, first)


main()
