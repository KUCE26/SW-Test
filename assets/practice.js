/* 실습 페이지: practice.html?set=12&q=K
   - 문제 데이터: assets/problems.js (tools/build.py 가 problems/ 에서 생성)
   - C++ 실행: 브라우저에서 컴파일할 수 없어서 Compiler Explorer(godbolt.org) 공개 API 로 g++ 컴파일·실행 결과를 받아요. 실행마다 2~4초.
   - 채점 규칙: 줄 끝 공백과 맨 끝 빈 줄은 무시, 그 외는 글자 하나까지 같아야 통과. */
(function () {
  var D = window.BP_PROBLEMS;
  if (!D || !window.BP || !document.getElementById('ide')) return;

  var GODBOLT = 'https://godbolt.org/api/compiler/';
  /* Compiler Explorer 컴파일러 id (앞의 것부터 시도, 없으면 다음) · 옵션은 tools/langs.py 와 같게 */
  var CE = {
    cpp: { ids: ['g151', 'g142', 'g141'],    args: '-std=c++17 -O2',   lang: 'c++', file: 'main.cpp', mode: 'ace/mode/c_cpp', name: 'C++ (g++)' }
  };
  var esc = BP.escapeHtml;

  /* ── 주소 → 세트·문제 ── */
  var qs = new URLSearchParams(location.search);
  /* 세트는 목록 순서가 아니라 세트 번호(n)로 찾아요 */
  function setByN(n) {
    for (var i = 0; i < D.sets.length; i++) if (D.sets[i].n === n) return D.sets[i];
    return null;
  }
  var setNo = parseInt(qs.get('set'), 10);
  var qNo = parseInt(qs.get('q'), 10);
  var S = setByN(setNo);
  if (!S) { S = D.sets[0]; setNo = S.n; }
  if (!(qNo >= 1 && qNo <= S.problems.length)) qNo = 1;
  var Q = S.problems[qNo - 1];
  var LANG = S.lang || 'cpp';
  var UNIT = !!S.concept;   // 유형별 단원이면 문제마다 단계(입문~심화)가 있어요
  var NEXT = D.sets[D.sets.indexOf(S) + 1];
  document.body.setAttribute('data-lang', LANG);
  var here = document.querySelector('.top-nav a[aria-current="page"]');   // 머리띠의 「실습」은 지금 보는 문제로
  if (here) here.href = 'practice.html?set=' + setNo + '&q=' + qNo;
  document.getElementById('set-title').textContent = S.title;
  document.getElementById('set-name').textContent = S.title;
  (function () {   // 세트 탭
    var box = document.getElementById('set-tabs'), h = '';
    D.sets.forEach(function (set) {
      h += '<a class="tab" href="practice.html?set=' + set.n + '" data-set="' + set.n + '">' + esc(set.label) + '</a>';
    });
    box.innerHTML = h;
  })();

  var progress = BP.loadProgress();
  var codes = BP.loadCode();

  document.title = qNo + '. ' + Q.title + ' · ' + S.title + ' · SW 테스트 준비';

  /* ── 세트 탭 · 문제 번호 · 진행률 ── */
  function renderTabs() {
    var tabs = document.querySelectorAll('#set-tabs a[data-set]');
    for (var i = 0; i < tabs.length; i++) {
      var n = parseInt(tabs[i].getAttribute('data-set'), 10);
      var set = setByN(n);
      if (!set) { tabs[i].hidden = true; continue; }
      tabs[i].setAttribute('data-level', set.level || 0);
      var st = BP.setStats(set, progress);
      tabs[i].title = set.title + ' — ' + set.sub + ' (통과 ' + st.pass + '/' + st.total + ')';
      tabs[i].classList.toggle('done', st.pass === st.total);
      if (n === setNo) tabs[i].setAttribute('aria-current', 'page'); else tabs[i].removeAttribute('aria-current');
    }
  }
  function statusOf(q) {
    var r = progress[q.id];
    if (!r) return '';
    return r.passed === r.total ? 'ok' : 'retry';
  }
  function renderNums() {
    var html = '';
    S.problems.forEach(function (q) {
      var st = statusOf(q);
      html += '<a href="practice.html?set=' + setNo + '&q=' + q.no + '" class="row ' + st + '"' + (q.no === qNo ? ' aria-current="page"' : '') + '>' +
        '<span class="tx"><span class="tt">' + esc(q.title) + '</span><span class="st">' + (UNIT ? esc(q.lesson) + ' · ' : '') + esc(q.slot) + (st === 'ok' ? ' · 통과 ✓' : st === 'retry' ? ' · 다시 풀기' : '') + '</span></span>' +
        '<span class="no">' + (q.no < 10 ? '0' : '') + q.no + '</span></a>';
    });
    document.getElementById('qnums').innerHTML = html;
    var st = BP.setStats(S, progress);
    document.getElementById('p-ok').textContent = st.pass;
    document.getElementById('p-total').textContent = st.total;
    document.getElementById('p-score').textContent = st.pass * 10;
    document.getElementById('p-score-wrap').hidden = !S.scored;   // 과제·연습 세트는 점수 대신 통과 수만
    document.getElementById('bar-ok').style.width = (st.pass / st.total * 100) + '%';
    document.getElementById('bar-retry').style.width = ((st.tried - st.pass) / st.total * 100) + '%';
  }
  function renderState() {
    var el = document.getElementById('q-state');
    var r = progress[Q.id];
    el.className = 'state';
    if (!r) { el.textContent = '아직 제출 전'; return; }
    if (r.passed === r.total) { el.className = 'state ok'; el.textContent = '통과 ✓ ' + r.passed + '/' + r.total; }
    else { el.className = 'state retry'; el.textContent = '다시 풀기 ' + r.passed + '/' + r.total; }
  }
  renderTabs(); renderNums(); renderState();
  (function () {
    var list = document.getElementById('qnums'), cur = list.querySelector('[aria-current="page"]');
    if (cur) list.scrollTop = cur.offsetTop - (list.clientHeight - cur.offsetHeight) / 2;
  })();

  /* ── 문제 본문 ── */
  document.getElementById('q-no').textContent = qNo;
  document.getElementById('q-title').textContent = Q.title;
  document.getElementById('q-slot').textContent = Q.slot;
  document.getElementById('q-lesson').textContent = Q.lesson;
  if (S.level) { var lv = document.createElement('span'); lv.className = 'pill tag lv'; lv.textContent = 'Lv' + S.level; document.getElementById('q-slot').before(lv); }
  (function () {
    var h = Q.story + '<h3>지시사항</h3>' + Q.instructions;
    Q.examples.forEach(function (ex, i) {
      h += '<h3>입출력 예시 ' + (i + 1) + '</h3><div class="ex"><div><span class="lbl">입력</span><pre>' + esc(ex['in'].replace(/\n$/, '')) + '</pre></div>' +
        '<div><span class="lbl">출력</span><pre>' + esc(ex.out) + '</pre></div></div>';
    });
    if (Q.tips) h += '<div class="tips"><span class="lbl">TIPS</span>' + Q.tips + '</div>';
    document.getElementById('q-body').innerHTML = h;
  })();
  var prev = document.getElementById('q-prev'), next = document.getElementById('q-next');
  if (qNo <= 1) prev.disabled = true; else prev.onclick = function () { go(qNo - 1); };
  if (qNo < S.problems.length) next.onclick = function () { go(qNo + 1); };
  else if (NEXT) { next.textContent = '다음 단원 →'; next.onclick = function () { saveCodeNow(); location.href = 'practice.html?set=' + NEXT.n + '&q=1'; }; }
  else next.disabled = true;
  function go(n) { saveCodeNow(); location.href = 'practice.html?set=' + setNo + '&q=' + n; }

  /* ── 편집기 (Ace) ── */
  var editor = null, plain = null;
  var startCode = codes[Q.id] != null ? codes[Q.id] : Q.starter;
  if (window.ace) {
    ace.config.set('basePath', 'https://cdnjs.cloudflare.com/ajax/libs/ace/1.36.2/');
    editor = ace.edit('editor', {
      mode: CE[LANG].mode, theme: 'ace/theme/tomorrow_night',
      fontSize: 13, tabSize: 4, useSoftTabs: true, showPrintMargin: false, wrap: true,
      highlightActiveLine: true, displayIndentGuides: true
    });
    editor.session.setValue(startCode, -1);
    editor.commands.addCommand({ name: 'run', bindKey: { win: 'Ctrl-Enter', mac: 'Cmd-Enter' }, exec: function () { runClick(); } });
    editor.commands.addCommand({ name: 'submit', bindKey: { win: 'Ctrl-Shift-Enter', mac: 'Cmd-Shift-Enter' }, exec: function () { submitClick(); } });
    editor.focus();
  } else {
    // Ace 를 못 불러오면 평범한 textarea 로
    var box = document.getElementById('editor');
    plain = document.createElement('textarea');
    plain.className = 'stdin'; plain.style.height = '100%'; plain.spellcheck = false; plain.value = startCode;
    box.appendChild(plain);
  }
  function getCode() { return editor ? editor.getValue() : plain.value; }
  function setCode(s) { if (editor) editor.session.setValue(s, -1); else plain.value = s; }
  var saveTimer = null;
  function saveCodeNow() {
    codes = BP.loadCode();
    var c = getCode();
    if (c === Q.starter) delete codes[Q.id]; else codes[Q.id] = c;
    BP.saveCode(codes);
  }
  function scheduleSave() { clearTimeout(saveTimer); saveTimer = setTimeout(saveCodeNow, 400); }
  if (editor) editor.session.on('change', scheduleSave); else plain.addEventListener('input', scheduleSave);
  window.addEventListener('pagehide', saveCodeNow);

  document.getElementById('ed-reset').onclick = function () {
    if (this.classList.contains('armed')) { setCode(Q.starter); saveCodeNow(); this.classList.remove('armed'); this.textContent = '시작 코드로 되돌리기'; }
    else { this.classList.add('armed'); this.textContent = '정말 되돌릴까요? 한 번 더 누르세요'; var b = this; setTimeout(function () { b.classList.remove('armed'); b.textContent = '시작 코드로 되돌리기'; }, 3000); }
  };
  var solBox = document.getElementById('sol'), solBtn = document.getElementById('ed-sol');
  document.getElementById('sol-code').textContent = Q.solution;
  solBtn.onclick = function () {
    var open = solBox.hidden;
    solBox.hidden = !open;
    solBtn.setAttribute('aria-pressed', open ? 'true' : 'false');
    solBtn.textContent = open ? '정답 닫기' : '정답 보기';
  };
  document.getElementById('sol-copy').onclick = function () { setCode(Q.solution); saveCodeNow(); if (editor) editor.focus(); };

  /* ── 입력 탭 ── */
  var stdin = document.getElementById('stdin');
  stdin.value = Q.examples.length ? Q.examples[0]['in'] : '';
  (function () {
    var h = '';
    Q.examples.forEach(function (ex, i) { h += '<button class="chip" type="button" data-i="' + i + '">입력 예시 ' + (i + 1) + '</button>'; });
    h += '<button class="chip" type="button" data-i="clear">비우기</button>';
    var box = document.getElementById('in-presets');
    box.innerHTML = h;
    box.onclick = function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var i = b.getAttribute('data-i');
      stdin.value = i === 'clear' ? '' : Q.examples[+i]['in'];
    };
  })();

  /* ── 출력 탭 ── */
  var tabs = document.querySelectorAll('.otab');
  function showTab(name) {
    for (var i = 0; i < tabs.length; i++) {
      var on = tabs[i].getAttribute('data-tab') === name;
      tabs[i].setAttribute('aria-selected', on ? 'true' : 'false');
      document.getElementById('panel-' + tabs[i].getAttribute('data-tab')).hidden = !on;
    }
  }
  for (var t = 0; t < tabs.length; t++) tabs[t].onclick = function () { showTab(this.getAttribute('data-tab')); };

  /* ── 실행 상태 ── */
  var busy = false;
  var pystat = document.getElementById('pystat');
  var btnRun = document.getElementById('btn-run'), btnSubmit = document.getElementById('btn-submit');
  function setStat(cls, text) { pystat.className = 'pystat ' + cls; pystat.innerHTML = '<span class="dot"></span>' + esc(text); }
  function setButtons() { btnRun.disabled = busy; btnSubmit.disabled = busy; }

  /* ── C++: Compiler Explorer ── */
  var CE_TIMEOUT_MS = 25000;
  function ceLines(a) { return (a || []).map(function (l) { return l.text == null ? String(l) : l.text; }).join('\n'); }
  function ceOnce(id, code, input) {
    var ctrl = typeof AbortController !== 'undefined' ? new AbortController() : null;
    var t = setTimeout(function () { if (ctrl) ctrl.abort(); }, CE_TIMEOUT_MS);
    var body = { source: code, options: { userArguments: CE[LANG].args, compilerOptions: { executorRequest: true }, filters: { execute: true },
      executeParameters: { args: [], stdin: input } }, lang: CE[LANG].lang, allowStoreCodeDebug: false };
    return fetch(GODBOLT + id + '/compile', { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(body), signal: ctrl ? ctrl.signal : undefined })
      .then(function (r) { clearTimeout(t); if (!r.ok) { var e = new Error('HTTP ' + r.status); e.status = r.status; throw e; } return r.json(); })
      .then(function (j) {
        var br = j.buildResult || {};
        if (br.code != null && br.code !== 0) {
          var ce = ceLines(br.stderr) || ceLines(j.stderr) || '컴파일 오류';
          return { out: '', err: ce.replace(/<source>:/g, CE[LANG].file + ':').replace(/\x1b\[[0-9;]*[A-Za-z]/g, ''), compileError: true };
        }
        var out = ceLines(j.stdout), err = ceLines(j.stderr).replace(/\x1b\[[0-9;]*[A-Za-z]/g, '');
        if (j.timedOut) err += (err ? '\n' : '') + '시간 초과 — 끝나지 않는 반복문이 있는지, 입력을 기다리며 멈추지는 않는지 확인하세요';
        else if (j.code != null && j.code !== 0 && !j.timedOut) err += (err ? '\n' : '') + '(프로그램이 종료 코드 ' + j.code + ' 로 끝났어요' + (j.code < 0 || j.code > 128 ? ' — 잘못된 메모리 접근이나 0 으로 나누기를 확인하세요' : ' — main 이 return 0; 으로 끝나는지 확인하세요') + ')';
        return { out: out, err: err.trim(), timedOut: !!j.timedOut };
      });
  }
  function ceRun(code, input, k) {
    k = k || 0;
    return ceOnce(CE[LANG].ids[k], code, input).catch(function (e) {
      if (e.status === 404 && k + 1 < CE[LANG].ids.length) return ceRun(code, input, k + 1);
      throw e;
    });
  }
  function execute(code, inputs, handlers) {
    if (busy) return;
    busy = true; setButtons(); setStat('busy', '컴파일·실행 중… (' + CE[LANG].name + ', 2~4초)');
    var results = new Array(inputs.length), done = 0, failed = null, next = 0, running = 0, LIMIT = 3;
    function finish() {
      busy = false; setStat('ready', CE[LANG].name + ' · godbolt.org 에서 실행'); setButtons();
      if (failed) handlers.done([], failed);
      else {
        // 컴파일 오류면 테스트마다 같은 오류가 반복되니 하나만 보여 준다
        var allTimeout = results.length && results.every(function (r) { return r.timedOut; });
        if (allTimeout && handlers.timeout) handlers.timeout(); else handlers.done(results);
      }
    }
    function pump() {
      while (running < LIMIT && next < inputs.length && !failed) {
        (function (i) {
          running++;
          ceRun(code, inputs[i]).then(function (r) { results[i] = r; }, function (e) {
            failed = e.name === 'AbortError' ? '컴파일 서버 응답이 ' + (CE_TIMEOUT_MS / 1000) + '초 안에 오지 않았어요 — 잠시 뒤 다시 시도하세요' :
              '컴파일 서버(godbolt.org)에 연결하지 못했어요 (' + (e.message || e) + '). 인터넷 연결을 확인하고 잠시 뒤 다시 시도하세요';
          }).then(function () { running--; done++; if (handlers.progress) handlers.progress(done); if (done === inputs.length || failed) { if (running === 0) finish(); } else pump(); });
        })(next++);
      }
    }
    pump();
  }

  setButtons(); setStat('ready', CE[LANG].name + ' · 실행하면 godbolt.org 로 보내 컴파일해요');

  /* ── 실행 ── */
  var con = document.getElementById('console');
  function runClick() {
    if (btnRun.disabled) return;
    saveCodeNow();
    showTab('run');
    con.className = 'console';
    con.innerHTML = '<span class="meta">실행 중…</span>';
    var input = stdin.value;
    execute(getCode(), [input], {
      done: function (results, error) {
        if (error) { con.innerHTML = '<span class="err">' + esc(error) + '</span>'; return; }
        var r = results[0];
        var h = r.out ? esc(r.out) : '';
        if (r.err) h += (h ? '\n' : '') + '<span class="err">' + esc(r.err) + '</span>';
        if (!h) h = '<span class="meta">(출력이 없어요 — ' + 'cout' + ' 를 빠뜨리지 않았는지 확인하세요)</span>';
        con.innerHTML = h;
      },
      timeout: function () {
        con.className = 'console timeout';
        con.innerHTML = '<span class="err">시간 초과</span>\n<span class="meta">끝나지 않는 반복문이 있는지 확인하세요. while 조건이 바뀌는지, break 가 실행되는지, 입력 횟수가 입력 줄 수보다 많지 않은지 보세요.</span>';
      }
    });
  }
  btnRun.onclick = runClick;

  /* ── 제출(채점) ── */
  function norm(s) { return s.replace(/\n+$/, '').split('\n').map(function (l) { return l.replace(/\s+$/, ''); }).join('\n'); }
  function diffPre(mine, expected) {
    // 내 출력을 줄 단위로, 기대 출력과 다른 줄은 표시
    var a = mine.split('\n'), b = expected.split('\n'), h = '';
    var n = Math.max(a.length, b.length);
    for (var i = 0; i < n; i++) {
      if (i >= a.length) h += '<span class="dl miss">(줄 없음 — 기대: ' + esc(b[i]) + ')</span>';
      else if (i >= b.length || a[i] !== b[i]) h += '<span class="dl diff">' + esc(a[i] === '' ? ' ' : a[i]) + '</span>';
      else h += '<span class="dl">' + esc(a[i] === '' ? ' ' : a[i]) + '</span>';
    }
    return h;
  }
  var gradeBox = document.getElementById('grade'), gradeCnt = document.getElementById('grade-cnt');
  function submitClick() {
    if (btnSubmit.disabled) return;
    saveCodeNow();
    showTab('grade');
    gradeBox.innerHTML = '<p class="g-tip">채점 중… (0/' + Q.cases.length + ')</p>';
    var inputs = Q.cases.map(function (c) { return c[0]; });
    execute(getCode(), inputs, {
      progress: function (k) { gradeBox.innerHTML = '<p class="g-tip">채점 중… (' + k + '/' + Q.cases.length + ')</p>'; },
      done: function (results, error) {
        if (error) { gradeBox.innerHTML = '<p class="g-tip">' + esc(error) + '</p>'; return; }
        if (results.length && results[0].compileError) {
          gradeBox.innerHTML = '<div class="g-sum fail"><span class="big">컴파일 오류</span><span>코드가 컴파일되지 않아 채점할 수 없어요.</span><small>아래 메시지의 줄 번호를 보고 고친 뒤 다시 제출하세요.</small></div><div class="err" style="white-space:pre-wrap">' + esc(results[0].err) + '</div>';
          gradeCnt.textContent = '0/' + Q.cases.length; gradeCnt.className = 'cnt bad';
          return;
        }
        var passed = 0, h = '';
        results.forEach(function (r, i) {
          var exp = Q.cases[i][1], got = norm(r.out), ok = !r.err && got === exp;
          if (ok) passed++;
          h += '<details class="gcase ' + (ok ? 'ok' : 'bad') + '"' + (ok ? '' : ' open') + '><summary>테스트 ' + (i + 1) +
            '<span class="res">' + (ok ? '통과' : '틀림') + '</span></summary><div class="gbody">' +
            '<div><span class="lbl">입력</span><pre>' + esc(Q.cases[i][0].replace(/\n$/, '') || '(없음)') + '</pre></div>' +
            '<div><span class="lbl">기대 출력</span><pre>' + esc(exp) + '</pre></div>' +
            '<div><span class="lbl">내 출력</span><pre>' + (ok ? esc(got) : (got ? diffPre(got, exp) : '<span class="dl miss">(출력 없음)</span>')) + '</pre></div>' +
            (r.err ? '<div class="err">' + esc(r.err) + '</div>' : '') + '</div></details>';
        });
        finishGrade(passed, results.length, h, false);
      },
      timeout: function () {
        finishGrade(0, Q.cases.length, '<p class="g-tip">시간 초과 — 끝나지 않는 반복문이 있는지 확인하세요. 실행 탭에서 입력 예시로 먼저 돌려 보세요.</p>', true);
      }
    });
  }
  function finishGrade(passed, total, body, timedOut) {
    var all = passed === total;
    progress = BP.loadProgress();
    progress[Q.id] = { passed: passed, total: total, at: Date.now() };
    BP.saveProgress(progress);
    renderTabs(); renderNums(); renderState();
    var sum = '<div class="g-sum ' + (all ? 'pass' : 'fail') + '"><span class="big">' + passed + ' / ' + total + '</span>' +
      (all ? '<span>모든 테스트 통과!' + (S.scored ? ' 이 문제는 10점이에요.' : '') + '</span>' : '<span>' + (timedOut ? '시간 초과' : '틀린 테스트가 있어요') + ' — 시험에선 모두 맞아야 점수를 받아요.</span>') +
      '<small>' + (all ? '다음 문제로 넘어가세요.' : '빨간 줄이 기대 출력과 다른 줄이에요. 띄어쓰기·콜론·소수점 자리까지 보세요.') + '</small>' +
      (all && qNo < S.problems.length ? '<button class="tool" type="button" id="g-next">다음 문제 →</button>' : '') + '</div>';
    gradeBox.innerHTML = sum + body;
    gradeCnt.textContent = passed + '/' + total;
    gradeCnt.className = 'cnt ' + (all ? 'ok' : 'bad');
    var gn = document.getElementById('g-next');
    if (gn) gn.onclick = function () { go(qNo + 1); };
  }
  btnSubmit.onclick = submitClick;
})();
