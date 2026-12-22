"""입출력 예제(assets/ioref.js)를 세 언어로 모두 컴파일 · 실행해 확인한다 (node, g++, gcc 필요).  python3 tools/check_io.py
출력이 정해진 예제는 그 출력과 견주고, 읽기만 하는 예제는 아래 TAIL 로 읽은 값을 찍어 견준다."""
import json, os, re, subprocess, sys, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IO = json.loads(subprocess.run(["node", "-e", f"global.window={{}};require('{R}/assets/ioref.js');console.log(JSON.stringify(window.SW_IO))"], capture_output=True, text=True, check=True).stdout)
TAIL = {
 "정수 두 개": ("3 5", 'cout << a << " " << b;', 'printf("%d %d", a, b);', "print(a, b)"),
 "정수 N개를 배열에": ("5 3 5", 'cout << n << " " << a[0] << " " << a[4];', 'printf("%d %d %d", n, a[0], a[4]);', "print(n, a[0], a[4])"),
 "공백으로 나뉜 격자": ("2 3 1 6", 'cout << n << " " << m << " " << grid[0][0] << " " << grid[1][2];', 'printf("%d %d %d %d", n, m, grid[0][0], grid[1][2]);', "print(n, m, grid[0][0], grid[1][2])"),
 "붙어 있는 글자 격자": ("2 4 # #", 'cout << n << " " << m << " " << grid[0][2] << " " << grid[1][1];', 'printf("%d %d %c %c", n, m, grid[0][2], grid[1][1]);', "print(n, m, grid[0][2], grid[1][1])"),
 "붙어 있는 숫자 격자": ("2 3 2 3", 'cout << n << " " << m << " " << grid[0][2] << " " << grid[1][0];', 'printf("%d %d %d %d", n, m, grid[0][2], grid[1][0]);', "print(n, m, grid[0][2], grid[1][0])"),
 "낱말, 그리고 공백이 든 한 줄": ("kim 90 [hello coding world]", 'cout << name << " " << score << " [" << line << "]";', 'printf("%s %d [%s]", name, score, line);', 'print(name, score, f"[{line}]")'),
}
bad = 0
with tempfile.TemporaryDirectory() as T:
    for x in IO:
        want, *tail = TAIL.get(x["t"], (x.get("o"), "", "", ""))
        for k, lang in enumerate(("cpp", "c", "py")):
            inc = "\n".join(l for l in x[lang].split("\n") if l.startswith("#include")); body = "\n".join(l for l in x[lang].split("\n") if not l.startswith("#include"))
            if lang == "py": src = x[lang] + "\n" + tail[2]; cmd = [sys.executable, f"{T}/a.py"]; open(f"{T}/a.py", "w").write(src)
            else:
                src = ("#include <iostream>\n" if lang == "cpp" else "#include <stdio.h>\n") + inc + ("\nusing namespace std;\n" if lang == "cpp" else "\n") + "int main(" + ("" if lang == "cpp" else "void") + ") {\n" + body + "\n" + tail[k] + "\nreturn 0;\n}\n"
                open(f"{T}/a.{lang}", "w").write(src); c = subprocess.run((["g++", "-std=c++17"] if lang == "cpp" else ["gcc", "-std=c11"]) + ["-O2", "-Wall", "-Wno-unused-result", "-o", f"{T}/a", f"{T}/a.{lang}"], capture_output=True, text=True); cmd = [f"{T}/a"]
                if c.returncode or c.stderr: bad += 1; print("✗", x["t"], lang, c.stderr[:400]); continue
            r = subprocess.run(cmd, input=x["i"], capture_output=True, text=True, timeout=10); got = "\n".join(l.rstrip() for l in r.stdout.rstrip().split("\n"))
            if got != want or r.returncode: bad += 1; print("✗", x["t"], lang, repr(got), r.stderr[-300:])
print("모두 통과" if not bad else f"실패 {bad}개", f"({len(IO)}개 × 3언어)"); sys.exit(bool(bad))
