# 채점용(Python): __KJ_SRC 자리에 제출한 코드가 문자열로 들어간다. 입력과 출력 약속은 harness.h 와 같다.
# 오류가 나면 출력 뒤에 "\n@@KX\n<오류 메시지>" 를 붙이고, 문법 오류면 테스트를 돌리지 않고 "\n@@KE\n<메시지>" 만 낸다.
# 여기부터
import os, select, signal, sys, time, traceback
SRC = __KJ_SRC
def note(e):
    s = traceback.format_exception(type(e), e, e.__traceback__)
    keep, on = [], False
    for x in s:   # 채점기 자신의 줄은 빼고 제출한 코드(main.py)의 줄만 남긴다
        if x.startswith('  File "') and 'main.py' not in x.split('\n')[0]: continue
        keep.append(x)
    return ''.join(keep)[-1500:]
def main():
    data = sys.stdin.buffer.read(); out = sys.stdout.buffer
    k = data.index(b'\n'); t, lim, cap = map(int, data[:k].split()); p = k + 1
    try: code = compile(SRC, 'main.py', 'exec')
    except (SyntaxError, ValueError) as e:
        out.write(b'\n@@KE\n' + ''.join(traceback.format_exception_only(type(e), e)).encode()); out.flush(); os._exit(0)
    t0 = time.monotonic(); slow = 0
    for i in range(t):
        k = data.index(b'\n', p); n = int(data[p:k]); inp = data[k + 1:k + 1 + n]; p = k + 1 + n
        a, b = os.pipe(); o, q = os.pipe(); w = os.fork()
        if w == 0:
            os.close(a); os.close(o); os.close(q); j = 0
            try:
                while j < n: j += os.write(b, inp[j:j + 65536])
            except OSError: pass
            os._exit(0)
        c = os.fork()
        if c == 0:
            os.dup2(a, 0); os.dup2(q, 1)
            for f in (a, b, o, q): os.close(f)
            sys.stdin = open(0, encoding='utf-8'); sys.stdout = open(1, 'w', encoding='utf-8'); rc = 0; msg = ''
            sys.argv = ['main.py']
            try: exec(code, {'__name__': '__main__', '__builtins__': __builtins__})
            except SystemExit as e:
                rc = e.code if isinstance(e.code, int) else int(e.code is not None)
                if isinstance(e.code, str): msg = e.code
            except BaseException as e: rc = 1; msg = note(e)
            try: sys.stdout.flush()
            except Exception: pass
            if msg: os.write(1, b'\n@@KX\n' + msg.encode('utf-8', 'replace'))
            os._exit(rc & 255)
        os.close(a); os.close(b); os.close(q); s0 = time.monotonic(); got = b''; dead = 0; po = select.poll(); po.register(o, select.POLLIN)
        while True:
            left = lim - (time.monotonic() - s0) * 1000
            if left <= 0 or not po.poll(left): dead = 1; break
            x = os.read(o, 65536)
            if not x: break
            got += x
            if len(got) >= cap + 1600: dead = 2; break
        if dead: os.kill(c, signal.SIGKILL)
        os.close(o); st = os.waitpid(c, 0)[1]
        try: os.kill(w, signal.SIGKILL)
        except OSError: pass
        os.waitpid(w, 0)
        out.write(b'\n@@KJ %d %d %d %d %d\n' % (i, dead, st & 127, st >> 8 & 255, (time.monotonic() - s0) * 1000) + got[:cap + 1600]); out.flush()
        slow += dead == 1
        if slow > 1 or time.monotonic() - t0 > 4: break
    os._exit(0)
main()
