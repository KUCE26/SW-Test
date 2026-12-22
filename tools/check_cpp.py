#!/usr/bin/env python3
"""단원 세트 검사:  python3 check.py 101 [102 ...]   (문제만: python3 check.py 101 3 5)
형식 · 컴파일 경고 · 예시 일치 · 시작 코드 컴파일 · 입문 빈칸 규칙 · 테스트 개수/크기 · 시작 코드가 우연히 통과하는지 · 메모리 오류(ASan/UBSan) · 실행 시간을 본다."""
import json, os, re, subprocess, sys, tempfile, time
BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "problems")
STAGES = ["따라 치기"] * 2 + ["빈칸"] + ["직접 쓰기"] * 2 + ["도전"]
BAD = []
def bad(w, m): BAD.append(f"{w}: {m}"); print("✗", w, m)
def norm(s): return "\n".join(l.rstrip() for l in s.rstrip("\n").split("\n"))
def cc(src, out, extra=()):
    return subprocess.run(["g++", "-std=c++17", "-O2", "-Wall", "-Wextra", *extra, "-o", out, src], capture_output=True, text=True)
def run(b, inp, t=5):
    s = time.time()
    try: r = subprocess.run([b], input=inp, capture_output=True, text=True, timeout=t)
    except subprocess.TimeoutExpired: return None, "시간 초과", t
    return r.stdout, (r.stderr or (f"종료 코드 {r.returncode}" if r.returncode else "")), time.time() - s
def blocks(md, name): return re.findall(rf"^## {name} \d+\s*\n```\n(.*?)```", md, re.S | re.M)
def check(n, only):
    d = f"{BASE}/set{n}"
    m = json.load(open(f"{d}/meta.json", encoding="utf-8"))
    for k in ("label", "title", "sub", "lead", "scored", "lang", "level", "slots", "swea"):
        if k not in m: bad(f"set{n} meta", f"{k} 없음")
    if [s[1] for s in m["slots"]] != STAGES: bad(f"set{n} meta", "slots 단계가 따라 치기2·빈칸1·직접 쓰기2·도전1 순서가 아님")
    c = open(f"{d}/concept.md", encoding="utf-8").read()
    for h in ("## 언제 쓰나요", "## 기본 코드 틀", "## 자주 하는 실수"):
        if h not in c: bad(f"set{n} concept", f"{h} 없음")
    titles = set()
    for k in only or range(1, 7):
        w = f"set{n} p{k}"
        try: md = open(f"{d}/p{k}.md", encoding="utf-8").read()
        except FileNotFoundError: bad(w, "md 없음"); continue
        t = md.split("\n", 1)[0]
        if not t.startswith("# "): bad(w, "첫 줄이 # 제목이 아님")
        if t in titles: bad(w, "제목 중복")
        titles.add(t)
        w2 = re.search(r"토끼|앨리스|엘리스|체셔|여왕|티 파티|당근|병정|모자 장수|회중시계|동화|타르트|다과회|고양이", md)
        if w2: bad(w, f"상황극 소재 「{w2[0]}」")
        order = re.findall(r"^## (.+)$", md, re.M)
        if [x for x in order if x != "따라 쓸 코드"] != ["제약 사항", "입력", "출력", "시작 코드", "입력 예시 1", "출력 예시 1", "입력 예시 2", "출력 예시 2", "Tips"]: bad(w, f"절 순서 {order}")
        st = re.search(r"## 시작 코드\n```cpp\n(.*?)```", md, re.S)
        if not st: bad(w, "시작 코드 블록 형식"); continue
        st = st.group(1); sol = open(f"{d}/p{k}_sol.cpp", encoding="utf-8").read()
        tests = [x if x.endswith("\n") else x + "\n" for x in open(f"{d}/p{k}_tests.txt", encoding="utf-8").read().split("=====\n")]
        ins, outs = blocks(md, "입력 예시"), blocks(md, "출력 예시")
        if len(ins) != 2 or len(outs) != 2: bad(w, "예시 블록 2개가 아님"); continue
        if not 5 <= len(tests) <= 9: bad(w, f"테스트 {len(tests)}개 (5~8개)")
        if [x.strip() for x in tests[:2]] != [x.strip() for x in ins]: bad(w, "앞 테스트 두 개가 입력 예시와 다름")
        if len(set(tests)) != len(tests): bad(w, "같은 테스트가 있음")
        for i, x in enumerate(tests):
            if len(x) > 2500: bad(w, f"테스트 {i+1} 이 {len(x)}자 (2500자 이하)")
        with tempfile.TemporaryDirectory() as tmp:
            r = cc(f"{d}/p{k}_sol.cpp", tmp + "/a")
            if r.returncode or r.stderr.strip(): bad(w, "모범 답안 컴파일 경고/오류\n" + r.stderr[:600]); 
            if r.returncode: continue
            cc(f"{d}/p{k}_sol.cpp", tmp + "/s", ("-g", "-fsanitize=address,undefined", "-fno-sanitize-recover=all"))
            exp = []
            for i, x in enumerate(tests):
                o, e, dt = run(tmp + "/a", x)
                if o is None or e: bad(w, f"테스트 {i+1} 실행 오류 {e}"); exp.append(""); continue
                if dt > 0.5: bad(w, f"테스트 {i+1} 이 {dt:.2f}초")
                if not o.strip(): bad(w, f"테스트 {i+1} 출력이 비어 있음")
                exp.append(norm(o)); _, e, _ = run(tmp + "/s", x, 20)
                if e: bad(w, f"테스트 {i+1} 메모리/정의되지 않은 동작\n{e[:500]}")
            for i in range(2):
                if exp[i] != norm(outs[i]): bad(w, f"출력 예시 {i+1} 불일치\n--- md\n{outs[i]}--- 실행\n{exp[i]}")
            if len(exp) > 2 and STAGES[k - 1] != "따라 치기" and len(set(exp)) < min(3, len(exp)): bad(w, "테스트들의 정답이 거의 같음 (찍어서 통과할 수 있음)")
            open(tmp + "/st.cpp", "w").write(st); r = cc(tmp + "/st.cpp", tmp + "/b", ("-w",))
            blank = STAGES[k - 1] == "빈칸"
            if r.returncode and not blank and STAGES[k - 1] != "따라 치기": bad(w, "시작 코드 컴파일 오류\n" + r.stderr[:400])
            if not r.returncode and all((lambda o: o is not None and norm(o) == e)(run(tmp + "/b", x, 2)[0]) for x, e in zip(tests, exp)): bad(w, "시작 코드가 그대로 통과함")
            if STAGES[k - 1] == "따라 치기":
                cb = re.search(r"## 따라 쓸 코드\n.*?```cpp\n(.*?)```", md[:md.index("## 시작 코드")], re.S)
                if not cb or norm(cb.group(1)) != norm(sol): bad(w, "따라 치기: 「따라 쓸 코드」와 모범 답안이 다름")
            if blank:
                a, b = st.rstrip().split("\n"), sol.rstrip().split("\n")
                pat = ""; marks = [l for l in a if "// ①" in l or "// ②" in l]
                if not marks: bad(w, "입문인데 // ① 빈칸이 없음")
                pat = r"\n".join(r"[^\n]+" if l in marks else re.escape(l) for l in a)
                if not re.fullmatch(pat, "\n".join(b)): bad(w, "입문: 모범 답안이 시작 코드에서 ①② 줄만 채운 것이 아님")
            elif "// 여기에 코드를 작성하세요." not in st and STAGES[k - 1] != "따라 치기": bad(w, "시작 코드에 안내 주석이 없음")
    print(f"set{n} 검사 끝")
if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:]]; sets = [x for x in a if x > 100]; only = [x for x in a if x <= 100]
    for n in sets: check(n, only)
    print("모두 통과" if not BAD else f"실패 {len(BAD)}개"); sys.exit(bool(BAD))
