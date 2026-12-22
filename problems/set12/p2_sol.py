s = input()
words = 1
for c in s:
    if c == " ":
        words += 1
print(f"단어 수: {words}")
print(s[::-1])  # [::-1] 은 뒤집은 새 문자열
