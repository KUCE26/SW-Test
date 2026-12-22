/* 실행·채점기
   - 브라우저에서는 C · C++ 을 컴파일할 수 없어서 Compiler Explorer(godbolt.org) 공개 API 로 보내 컴파일하고 실행해요. Python 도 같은 곳에서 PyPy 로 돌려요(반복이 많은 문제에서 훨씬 빨라요).
   - 실행: 입력 하나로 한 번 돌려요.
   - 채점: 코드 앞에 tools/harness.h(C · C++) 또는 harness.py(Python)를 붙여(→ assets/harness.js) 한 번만 컴파일하고, 테스트 수십 개를 요청 한 번에 차례로 돌려요.
     서버의 출력 한도를 넘지 않게 테스트를 몇 묶음으로 나누고, 답이 오지 않은 테스트는 다음 요청에서 이어서 돌려요. */
window.SW_JUDGE = (function () {
  var API = 'https://godbolt.org/api/compiler/';
  /* ids: 앞의 컴파일러부터 쓰고, 없어졌으면 다음 것. ms: 테스트 하나의 시간 */
  var LANG = {
    cpp: { ids: ['g151', 'g142', 'g141'], args: '-std=c++17 -O2', ce: 'c++', file: 'main.cpp', ms: 2000 },
    c: { ids: ['cg151', 'cg142', 'cg141'], args: '-std=c11 -O2 -lm', ce: 'c', file: 'main.c', ms: 2000 },
    py: { ids: ['pypy311', 'pypy310', 'python313'], args: '', ce: 'python', file: 'main.py', ms: 3000 }
  };
  var WAIT = 30000, IN_MAX = 300000, OUT_MAX = 24000;

  function lines(a) { return (a || []).map(function (l) { return l.text == null ? String(l) : l.text; }).join('\n').replace(/\x1b\[[0-9;]*[A-Za-z]/g, ''); }
  function request(L, source, stdin) {
    var ctrl = new AbortController(), t = setTimeout(function () { ctrl.abort(); }, WAIT);
    return fetch(API + L.ids[0] + '/compile', {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, signal: ctrl.signal,
      body: JSON.stringify({ source: source, lang: L.ce, allowStoreCodeDebug: false,
        options: { userArguments: L.args, compilerOptions: { executorRequest: true }, filters: { execute: true }, executeParameters: { args: [], stdin: stdin } } })
    }).then(function (r) {
      clearTimeout(t);
      if (r.status === 404 && L.ids.length > 1) { L.ids.shift(); return request(L, source, stdin); }
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }, function (e) {
      clearTimeout(t);
      throw new Error(e.name === 'AbortError' ? '컴파일 서버의 답이 ' + WAIT / 1000 + '초 안에 오지 않았어요. 잠시 뒤 다시 해 보세요' : '컴파일 서버(godbolt.org)에 연결하지 못했어요. 인터넷 연결을 확인하고 다시 해 보세요');
    });
  }
  function compileError(L, j) {
    var b = j.buildResult || {};
    return b.code ? (lines(b.stderr) || lines(j.stderr) || '컴파일 오류').replace(/<source>:/g, L.file + ':') : '';
  }
  function why(sig, code, py) {
    if (sig === 11 || sig === 7) return '잘못된 메모리 접근: 배열 범위를 벗어났거나 재귀가 너무 깊어요';
    if (sig === 8) return '0 으로 나누었어요';
    if (sig === 6) return '프로그램이 스스로 멈췄어요: 빈 통에서 꺼냈거나 잘못된 위치를 읽었는지 보세요';
    if (sig) return '프로그램이 신호 ' + sig + ' 로 멈췄어요';
    if (py) return '';
    return code ? '종료 코드가 ' + code + ' 예요. main 은 return 0; 으로 끝나야 해요' : '';
  }

  /* 입력 하나로 실행 → {out, err, compile, timeout} */
  function run(lang, code, stdin) {
    var L = LANG[lang], py = lang === 'py';
    return request(L, code, stdin).then(function (j) {
      var ce = compileError(L, j);
      if (ce) return { out: '', err: ce, compile: true };
      var c = j.code | 0, sig = c > 128 ? c - 128 : c < 0 ? -c : 0, err = lines(j.stderr);
      if (py) err = err.replace(/File "[^"]*"/g, 'File "main.py"');
      if (j.timedOut) return { out: lines(j.stdout).slice(0, 4000), err: '시간 초과', timeout: true };
      return { out: lines(j.stdout), err: [err, why(sig, c, py)].filter(Boolean).join('\n') };
    });
  }

  /* 테스트 전부로 채점. lang: cpp · c · py, cases: [[입력, 정답]…], step(결과 배열) 은 묶음이 끝날 때마다 불러요
     → {compile: 메시지} 또는 {res: [{out, ms, err, tle}…]} (멈춘 뒤의 테스트는 null) */
  function grade(lang, code, cases, step) {
    var enc = new TextEncoder(), res = new Array(cases.length).fill(null), slow = 0, plain = false;
    var L = LANG[lang], py = lang === 'py', H = window.SW_HARNESS;
    var src = py ? H.py.replace('__KJ_SRC', function () { return JSON.stringify(code); }) : H.c + '\n#line 1 "' + L.file + '"\n' + code;
    function next(i) {
      if (step) step(res);
      if (i >= cases.length || slow > 1) return { res: res };
      if (plain && i >= 10) return { res: res.slice(0, i) };     // 하나씩 돌릴 때는 앞의 10개만
      if (plain) return run(lang, code, cases[i][0]).then(function (r) {
        if (r.compile) return { compile: r.err };
        res[i] = { out: r.out, ms: null, err: r.err, tle: !!r.timeout }; slow += +!!r.timeout;
        return next(i + 1);
      });
      var body = '', n = 0, inn = 0, out = 0, cap = 0;
      for (var k = i; k < cases.length; k++) {
        var len = enc.encode(cases[k][0]).length, o = Math.min(enc.encode(cases[k][1]).length * 2 + 400, OUT_MAX);
        if (n && (inn + len > IN_MAX || out + o > OUT_MAX)) break;
        body += len + '\n' + cases[k][0]; n++; inn += len; out += o; if (o > cap) cap = o;
      }
      return request(L, src, n + ' ' + L.ms + ' ' + cap + '\n' + body).then(function (j) {
        var ce = compileError(L, j), all = '\n' + lines(j.stdout), bad = all.split('\n@@KE\n')[1];
        if (ce || bad) return { compile: ce || bad };
        var parts = all.split(/\n@@KJ (\d+) (\d+) (\d+) (\d+) (\d+)(?:\n|$)/), got = 0;
        for (var p = 1; p + 5 < parts.length; p += 6) {
          var last = p + 6 >= parts.length, dead = +parts[p + 1], text = parts[p + 5], x = text.split('\n@@KX\n');   // x[1]: Python 오류 메시지
          if (+parts[p] !== got) break;
          if (last && got && j.truncated) break;             // 끝이 잘렸으면 이 테스트는 다시
          res[i + got] = { out: x[0], ms: +parts[p + 4], tle: dead === 1, err: dead === 1 ? '시간 초과: ' + L.ms / 1000 + '초 안에 끝나지 않았어요' : dead === 2 ? '출력이 너무 많아요: 끝나지 않는 반복문이 있는지 보세요' : x[1] || why(+parts[p + 2], +parts[p + 3], py) };
          slow += +(dead === 1); got++;
        }
        if (!got) plain = true;                              // 묶음 실행이 안 되는 서버면 하나씩
        return next(i + got);
      });
    }
    return Promise.resolve(next(0));
  }
  return { run: run, grade: grade, LANG: LANG };
})();
