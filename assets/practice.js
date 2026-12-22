/* 실습 화면: practice.html?set=101&q=1
   문제는 assets/problems.js, 채점용 테스트는 문제마다 assets/cases/ 아래 파일(둘 다 tools/build.py 가 problems/ 에서 만들어요)
   채점 규칙: 줄 끝 공백과 맨 끝 빈 줄은 무시하고, 나머지는 글자 하나까지 같아야 통과예요. */
(function () {
  var D = window.BP_PROBLEMS;
  if (!D || !window.BP) return;
  var $ = function (id) { return document.getElementById(id); }, esc = BP.escapeHtml, app = $('ide'), root = document.documentElement;

  /* ── 주소 → 단원·문제 ── */
  var qs = new URLSearchParams(location.search), setNo = parseInt(qs.get('set'), 10), qNo = parseInt(qs.get('q'), 10);
  var at = D.sets.findIndex(function (s) { return s.n === setNo; });
  if (at < 0) at = 0;
  var S = D.sets[at], N = S.problems.length;
  if (!(qNo >= 1 && qNo <= N)) qNo = 1;
  var Q = S.problems[qNo - 1], KIND = S.kind || 'unit';
  var progress = BP.loadProgress();
  function link(set, q) { return 'practice.html?set=' + set.n + '&q=' + q; }
  document.title = qNo + '. ' + Q.title + ' · ' + S.title + ' · SW 테스트 준비';
  $('back').href = 'index.html?' + (KIND === 'cpp' ? 'cpp=' + (S.n - 150) : 'unit=' + (S.n > 100 ? S.n - 100 : 0));

  /* ── 화면 취향: 칸 크기·글자 (이 브라우저에만 저장) ── */
  var UKEY = 'sw.ui.v1', ui = {};
  try { ui = JSON.parse(localStorage.getItem(UKEY)) || {}; } catch (e) {}
  function keep(k, v) { ui[k] = v; try { localStorage.setItem(UKEY, JSON.stringify(ui)); } catch (e) {} }
  /* ── 언어: 고른 언어를 기억해요. C++ 문법 문제는 C++ 만 ── */
  var MODE = { cpp: ['main.cpp', 'c_cpp', 'C++'], c: ['main.c', 'c_cpp', 'C'], py: ['main.py', 'python', 'Python'] };
  var START = { c: '#include <stdio.h>\n\nint main(void) {\n    // 여기에 코드를 작성하세요.\n\n    return 0;\n}\n', py: '# 여기에 코드를 작성하세요.\n# 입력을 읽는 방법은 위의 「입출력 예제」에 있어요.\n\n' };
  var LANG = KIND !== 'cpp' && MODE[ui.lang] ? ui.lang : 'cpp';
  function lang() { return (window.SW_LANG && SW_LANG[Q.id] || {})[LANG] || {}; }   // 이 문제의 C · Python 답안과 빈칸 시작 코드
  function starter() { return LANG === 'cpp' ? Q.starter : lang().start || START[LANG]; }
  function codeId() { return LANG === 'cpp' ? Q.id : Q.id + '@' + LANG; }
  if (ui.left) root.style.setProperty('--left', ui.left + '%');
  if (ui.rh) root.style.setProperty('--rh', ui.rh + '%');
  if (ui.fs) root.style.setProperty('--fs', ui.fs + 'px');

  /* ── 문제 ── */
  function pre(s) { return '<pre>' + esc(s.replace(/\n$/, '')) + '</pre>'; }
  $('q-unit').textContent = (KIND === 'cpp' ? '문법 ' : '단원 ') + S.label + ' · ' + qNo + '/' + N;
  $('q-slot').textContent = Q.slot;
  $('q-lesson').textContent = Q.lesson;
  $('q-title').textContent = Q.title;
  $('q-body').innerHTML = Q.story + Q.instructions + Q.examples.map(function (ex, i) {
    return '<h3>입출력 예시 ' + (Q.examples.length > 1 ? i + 1 : '') + '</h3><div class="ex"><div><span class="lbl">입력</span>' + pre(ex['in']) + '</div><div><span class="lbl">출력</span>' + pre(ex.out) + '</div></div>';
  }).join('') + (Q.tips ? '<details class="tips" open><summary>TIPS</summary><div>' + Q.tips + '</div></details>' : '');
  var NO = KIND === 'cpp' ? S.n - 150 : S.n > 100 ? S.n - 100 : 0, B = window.SW_BOOK || {}, book = B[KIND === 'cpp' ? 'cpp' : 'algo'], chap = book && book.chapters[NO];   // 이 단원의 개념서 장
  if (chap) { $('q-book').href = book.file + '#page=' + chap.page; $('q-book').title = '개념서 ' + NO + '장 (' + chap.page + '쪽부터) 새 창'; $('q-book').hidden = false; }
  var vid = (B[KIND === 'cpp' ? 'cppVideos' : 'videos'] || {})[NO];   // 이 단원의 설명 영상
  if (vid) { $('q-video').href = vid.file; $('q-video').title = '설명 영상 (' + vid.time + ') 새 창'; $('q-video').hidden = false; }
  function links() {
    var v = vid, a = function (h, t) { return '<a class="btn" href="' + h + '" target="_blank" rel="noopener">' + t + '</a> '; };
    return '<p class="links">' + (chap ? a(book.file + '#page=' + chap.page, '개념서 ' + NO + '장 ↗') : '') + (v ? a(v.file, '설명 영상 (' + v.time + ') ▶') : '') + '</p>';
  }
  var after = qNo < N ? link(S, qNo + 1) : D.sets[at + 1] && D.sets[at + 1].kind === S.kind ? link(D.sets[at + 1], 1) : '';
  var before = qNo > 1 ? link(S, qNo - 1) : '';
  if (before) $('q-prev').onclick = function () { location.href = before; }; else $('q-prev').disabled = true;
  if (after) $('q-next').onclick = function () { location.href = after; }; else $('q-next').disabled = true;
  if (after && qNo === N) $('q-next').title = '다음 단원으로';

  if (S.concept) $('view-note').innerHTML = '<div class="pills"><span class="pill">' + esc(S.label) + '</span></div><h1>' + esc(S.title) + '</h1>' + links() + '<h3>언제 쓰나요</h3>' + S.concept.when +
    '<h3>기본 코드 틀</h3><pre id="note-code"></pre><h3>자주 하는 실수</h3>' + S.concept.miss;
  else document.querySelector('[data-view="note"]').hidden = true;

  /* ── 목록과 상태 ── */
  function state(q) { var r = progress[q.id]; return !r ? '' : r.passed === r.total ? 'ok' : 'retry'; }
  function renderList() {
    $('set-tabs').innerHTML = D.sets.filter(function (s) { return (s.kind || 'unit') === KIND; }).map(function (s) {
      var st = BP.setStats(s, progress);
      return '<a href="' + link(s, 1) + '" title="' + esc(s.title) + ' (통과 ' + st.pass + '/' + st.total + ')"' + (st.pass === st.total ? ' class="done"' : '') + (s === S ? ' aria-current="page"' : '') + '>' + esc(s.label) + '</a>';
    }).join('');
    $('qnums').innerHTML = S.problems.map(function (q) {
      var st = state(q);
      return '<a href="' + link(S, q.no) + '" class="' + st + '"' + (q.no === qNo ? ' aria-current="page"' : '') + '><span class="no">' + q.no + '</span><span>' + esc(q.title) + '</span><span class="st">' + esc(q.lesson) + (st === 'ok' ? ' · 통과' : st ? ' · 다시' : '') + '</span></a>';
    }).join('');
    $('p-ok').textContent = BP.setStats(S, progress).pass;
    $('p-total').textContent = N;
    var r = progress[Q.id], el = $('q-state');
    el.className = 'pill state ' + state(Q);
    el.textContent = !r ? '아직 제출 전' : state(Q) === 'ok' ? '통과' : '다시 풀기';
  }
  renderList();

  /* ── 탭 ── */
  function tabs(sel, attr, show) {
    var bs = [].slice.call(document.querySelectorAll(sel));
    function pick(name) { bs.forEach(function (b) { b.setAttribute('aria-selected', b.getAttribute(attr) === name); b.tabIndex = b.getAttribute(attr) === name ? 0 : -1; }); show(name); }
    bs.forEach(function (b) {
      b.onclick = function () { pick(b.getAttribute(attr)); };
      b.onkeydown = function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0; if (!d) return;
        var on = bs.filter(function (x) { return !x.hidden; }), t = on[(on.indexOf(b) + d + on.length) % on.length]; t.focus(); t.click(); e.preventDefault();
      };
    });
    pick(bs[0].getAttribute(attr));
    return pick;
  }
  document.querySelectorAll('[data-view]').forEach(function (b, _, all) {   // 목록 · 핵심 정리: 한 번 더 누르면 문제로
    b.onclick = function () {
      var v = b.getAttribute('aria-pressed') === 'true' ? 'prob' : b.getAttribute('data-view');
      all.forEach(function (x) { x.setAttribute('aria-pressed', x.getAttribute('data-view') === v); });
      ['prob', 'note', 'list'].forEach(function (k) { $('view-' + k).hidden = k !== v; });
      if (narrow()) pane('left');
    };
  });
  var showTab = tabs('[data-tab]', 'data-tab', function (v) { ['in', 'run', 'grade'].forEach(function (k) { $('panel-' + k).hidden = k !== v; }); $('btn-in').setAttribute('aria-pressed', v === 'in' && !$('res').hidden); });
  function narrow() { return matchMedia('(max-width: 820px)').matches; }
  function open(on) { $('res').hidden = !on; $('grip-y').hidden = !on || $('res').classList.contains('float'); $('btn-in').setAttribute('aria-pressed', on && !$('panel-in').hidden); }   // 결과 창
  function show(tab) { showTab(tab); open(true); if (narrow()) pane('res'); }
  $('btn-in').onclick = function () { if (this.getAttribute('aria-pressed') === 'true') open(false); else { show('in'); $('stdin').focus(); } };
  $('res-x').onclick = function () { open(false); if (editor) editor.focus(); };
  function pane(p) {
    app.setAttribute('data-pane', p);
    document.querySelectorAll('.tabs-m button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-pane') === p); });
    if (editor) editor.resize();
  }
  document.querySelectorAll('.tabs-m button').forEach(function (b) { b.onclick = function () { pane(b.getAttribute('data-pane')); }; });

  /* ── 칸 크기 조절: 끌기 또는 화살표 키 ── */
  function grip(el, set, step) {
    el.onpointerdown = function (e) {
      el.setPointerCapture(e.pointerId); e.preventDefault();
      el.onpointermove = function (m) { set(m, 0); };
      el.onpointerup = el.onpointercancel = function () { el.onpointermove = null; };
    };
    el.onkeydown = function (e) { var d = step[e.key]; if (d) { set(null, d); e.preventDefault(); } };
  }
  $('grip-x').setAttribute('aria-valuenow', Math.round(ui.left || 38)); $('grip-y').setAttribute('aria-valuenow', Math.round(ui.rh || 46));
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  grip($('grip-x'), function (m, d) {
    var r = $('main').getBoundingClientRect(), v = m ? (m.clientX - 6 - r.left) / r.width * 100 : ($('left').offsetWidth / r.width * 100) + d;
    v = Math.round(clamp(v, 20, 65) * 10) / 10; root.style.setProperty('--left', v + '%'); keep('left', v); $('grip-x').setAttribute('aria-valuenow', Math.round(v)); if (editor) editor.resize();
  }, { ArrowLeft: -2, ArrowRight: 2 });
  grip($('grip-y'), function (m, d) {
    var r = $('left').getBoundingClientRect(), v = m ? (r.bottom - m.clientY - 7) / r.height * 100 : $('res').offsetHeight / r.height * 100 + d;
    v = Math.round(clamp(v, 15, 85) * 10) / 10; root.style.setProperty('--rh', v + '%'); keep('rh', v); $('grip-y').setAttribute('aria-valuenow', Math.round(v));
  }, { ArrowUp: 3, ArrowDown: -3 });

  /* ── 결과 창 떼어 내기: 머리를 잡아끌면 떠서 아무 데나 두고, 「제자리로」를 누르면 문제 아래로 돌아가요 ── */
  (function () {
    var w = $('res'), at = ui.float;   // {x, y, w, h}
    function put(p) {
      p.x = clamp(p.x, 8 - (p.w || 620) + 120, innerWidth - 120); p.y = clamp(p.y, 8, innerHeight - 60);
      w.style.left = p.x + 'px'; w.style.top = p.y + 'px';
    }
    function float(p) {
      w.classList.toggle('float', !!p); $('res-dock').hidden = !p; $('grip-y').hidden = !!p || w.hidden;
      w.style.cssText = p ? 'width:' + (p.w || 620) + 'px;height:' + (p.h || 360) + 'px' : '';
      if (p) put(p);
      at = p; keep('float', p);
    }
    if (at) float(at);
    $('res-dock').onclick = function () { float(null); };
    $('res-h').onpointerdown = function (e) {
      if (narrow() || e.button || e.target.closest('button')) return;
      var r = w.getBoundingClientRect(), dx = e.clientX - r.left, dy = e.clientY - r.top, h = this, on = false;
      h.setPointerCapture(e.pointerId);
      h.onpointermove = function (m) {
        if (!on && Math.hypot(m.clientX - e.clientX, m.clientY - e.clientY) < 6) return;
        if (!on) { on = true; w.classList.add('moving'); if (!at) { float({ x: r.left, y: r.top, w: Math.max(r.width, 420), h: Math.max(r.height, 260) }); } }
        at.x = m.clientX - dx; at.y = m.clientY - dy; put(at);
      };
      h.onpointerup = h.onpointercancel = function () { h.onpointermove = null; w.classList.remove('moving'); if (on) keep('float', at); };
    };
    new ResizeObserver(function () { if (at && !w.hidden && !narrow()) { at.w = w.offsetWidth; at.h = w.offsetHeight; keep('float', at); } }).observe(w);
    addEventListener('resize', function () { if (at) put(at); });
  })();

  /* ── 편집기 ── */
  var editor = null, plain = null, codes = BP.loadCode();
  function stored() { return codes[codeId()] != null ? codes[codeId()] : starter(); }
  if (window.ace) {
    ace.config.set('basePath', 'https://cdnjs.cloudflare.com/ajax/libs/ace/1.36.2/');
    editor = ace.edit('editor', { mode: 'ace/mode/' + MODE[LANG][1], fontSize: ui.fs || 15, tabSize: 4, useSoftTabs: true, showPrintMargin: false, wrap: false, showFoldWidgets: false, scrollPastEnd: .5, useWorker: false });
    editor.renderer.setPadding(10);
    editor.textInput.getElement().setAttribute('aria-label', '코드 편집기. Esc 를 누르면 실행 단추로 나가요');
    editor.commands.addCommand({ name: 'leave', bindKey: 'Esc', exec: function () { $('btn-run').focus(); } });   // Tab 이 들여쓰기라서, 키보드만 쓸 때 나가는 길
  } else {   // 편집기를 못 불러오면 평범한 글 상자
    plain = document.createElement('textarea'); plain.className = 'plain'; plain.spellcheck = false; plain.setAttribute('aria-label', '코드 편집기'); $('editor').appendChild(plain);
  }
  function load() {   // 고른 언어의 코드를 편집기에 올리고 채울 자리로 커서를 보내요. 되도록 맨 위 줄부터 보이게
    var text = stored();
    if (plain) { plain.value = text; return; }
    editor.session.setMode('ace/mode/' + MODE[LANG][1]); editor.session.setValue(text, -1);
    if (narrow()) return;
    var row = bodyLine(text); editor.focus(); editor.gotoLine(row, 99);
    requestAnimationFrame(function () { editor.renderer.scrollToRow(Math.max(0, row - Math.floor($('editor').clientHeight / editor.renderer.lineHeight) + 4)); });
  }
  function bodyLine(s) {   // 채울 자리: ① 표시, 없으면 「작성하세요」, 없으면 main 안의 첫 빈 줄
    var l = s.split('\n'), i = l.findIndex(function (x) { return /①/.test(x); });
    if (i < 0 && LANG === 'py') return l.length;
    if (i < 0) i = l.findIndex(function (x) { return /세요/.test(x); });
    if (i < 0) { i = l.findIndex(function (x) { return /\bmain\s*\(/.test(x); }); if (i >= 0) i = l.findIndex(function (x, k) { return k > i && !x.trim(); }); }
    return Math.max(i, 0) + 1;
  }
  function getCode() { return editor ? editor.getValue() : plain.value; }
  function setCode(s) { if (editor) { editor.session.setValue(s, -1); editor.focus(); editor.gotoLine(bodyLine(s), 99); } else plain.value = s; save(); }
  var timer = null;
  function save() {
    clearTimeout(timer); codes = BP.loadCode();
    var c = getCode(); if (c === starter()) delete codes[codeId()]; else codes[codeId()] = c;
    BP.saveCode(codes); $('saved').textContent = '저장됨';
  }
  function later() { $('saved').textContent = '저장 중'; clearTimeout(timer); timer = setTimeout(save, 400); }
  if (editor) editor.session.on('change', later); else plain.oninput = later;
  addEventListener('pagehide', save);
  function font(d) { var v = clamp((ui.fs || 15) + d, 12, 24); root.style.setProperty('--fs', v + 'px'); keep('fs', v); if (editor) editor.setFontSize(v); }
  $('font-down').onclick = function () { font(-1); };
  $('font-up').onclick = function () { font(1); };
  $('ed-reset').onclick = function () {
    var b = this;
    if (b.classList.contains('armed')) { off(); setCode(starter()); return; }
    b.classList.add('armed'); b.textContent = '한 번 더 누르면 지워요'; setTimeout(off, 3000);
  };
  function off() { $('ed-reset').classList.remove('armed'); $('ed-reset').textContent = '처음 코드로'; }
  $('sol-copy').onclick = function () { setCode($('sol-code').textContent + '\n'); };
  function side(id, on) {   // 오른쪽 칸: 정답과 입출력 예제 가운데 하나만
    ['sol', 'io'].forEach(function (k) { $(k).hidden = !(on && k === id); $('ed-' + k).setAttribute('aria-pressed', !$(k).hidden); });
    $('ed-sol').textContent = $('sol').hidden ? '정답 보기' : '정답 닫기'; if (editor) editor.resize();
  }
  $('ed-sol').onclick = function () { side('sol', $('sol').hidden); };
  $('ed-io').onclick = function () { side('io', $('io').hidden); };
  $('io-x').onclick = function () { side('io', false); $('ed-io').focus(); };
  $('ios').onclick = function (e) {
    var b = e.target.closest('button'); if (!b) return;
    var code = SW_IO[+b.dataset.i][LANG];
    if (plain) { plain.setRangeText(code, plain.selectionStart, plain.selectionEnd, 'end'); later(); return; }
    var need = code.split('\n').filter(function (l) { return /^#include/.test(l); });   // #include 는 커서 자리가 아니라 맨 위로
    if (need.length) {
      code = code.split('\n').filter(function (l) { return !/^#include/.test(l); }).join('\n').replace(/^\n+/, '');
      var doc = editor.session.getDocument(), at = doc.getAllLines().reduce(function (k, l, n) { return /^#include/.test(l) ? n + 1 : k; }, 0);
      need = need.filter(function (l) { return doc.getAllLines().indexOf(l) < 0; });
      if (need.length) editor.session.insert({ row: at, column: 0 }, need.join('\n') + '\n');
    }
    var pos = editor.getCursorPosition(), lines = editor.session.getDocument().getAllLines(), here = lines[pos.row], unit = '    ';
    if (LANG !== 'py' && !depth(lines, pos)) {   // 커서가 함수 밖이면 채울 자리로 옮겨요
      editor.gotoLine(bodyLine(lines.join('\n')), 0); pos = editor.getCursorPosition(); here = lines[pos.row];
    }
    var pad = here.match(/^\s*/)[0];   // 커서 줄의 들여쓰기에 맞춰요
    editor.navigateLineEnd();
    if (here.trim()) { if (/[{:]\s*$/.test(here)) pad += unit; code = '\n' + code; }   // 글이 있는 줄이면 다음 줄부터
    else if (!pad && LANG !== 'py') { pad = unit.repeat(depth(lines, pos)); code = pad + code; }
    editor.insert(code.split('\n').join('\n' + pad)); editor.focus(); if (narrow()) side('io', false);
  };
  function depth(lines, pos) {   // 커서 앞에 열려 있는 { 의 수
    var t = lines.slice(0, pos.row).join('\n') + '\n' + lines[pos.row].slice(0, pos.column);
    return Math.max(0, t.split('{').length - t.split('}').length);
  }
  function language() {   // 언어에 따라 바뀌는 곳
    $('fname').textContent = MODE[LANG][0];
    document.querySelectorAll('#langs button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.lang === LANG); });
    var sol = LANG === 'cpp' ? Q.solution : lang().sol;
    $('sol-code').textContent = sol || Q.solution; $('sol-name').textContent = MODE[sol ? LANG : 'cpp'][2] + ' 모범 답안'; $('sol-copy').hidden = !sol;
    if ($('note-code')) $('note-code').textContent = S.concept[LANG] || S.concept.code;
    $('io-name').textContent = MODE[LANG][2] + ' 입출력 예제';
    $('ios').innerHTML = SW_IO.map(function (x, i) {
      return '<section><h4>' + esc(x.t) + '<button class="tool" type="button" data-i="' + i + '" aria-label="' + esc(x.t) + ' 넣기">넣기</button></h4><div class="iorow"><pre class="ioin">' + esc(x.i.replace(/\n$/, '')) + '</pre>' + (x.o ? '<span aria-label="출력">→</span><pre class="ioin">' + esc(x.o) + '</pre>' : '') + '</div><pre>' + esc(x[LANG]) + '</pre></section>';
    }).join('');
  }
  var RUN0 = $('console').innerHTML, GRADE0 = $('grade').innerHTML;
  $('langs').hidden = KIND === 'cpp';
  $('langs').onclick = function (e) {
    var b = e.target.closest('button'); if (!b || b.dataset.lang === LANG || busy) return;
    save(); off(); LANG = b.dataset.lang; keep('lang', LANG); codes = BP.loadCode(); language(); load(); b.focus(); $('saved').textContent = '자동 저장';
    $('console').innerHTML = RUN0; $('grade').innerHTML = GRADE0; $('grade-cnt').textContent = $('stat').textContent = '';   // 앞 언어의 결과는 비워요
  };
  language(); load(); $('saved').textContent = '자동 저장';

  /* ── 입력 칸 ── */
  $('stdin').value = Q.examples.length ? Q.examples[0]['in'] : '';
  $('in-presets').innerHTML = Q.examples.map(function (ex, i) { return '<button class="chip" type="button" data-i="' + i + '">예시 ' + (i + 1) + '</button>'; }).join('') + '<button class="chip" type="button" data-i="-1">비우기</button>';
  $('in-presets').onclick = function (e) { var b = e.target.closest('button'); if (b) $('stdin').value = +b.dataset.i < 0 ? '' : Q.examples[+b.dataset.i]['in']; };

  /* ── 실행 ── */
  var busy = false;
  var from = null;
  function lock(on, text) {   // 돌리는 동안 단추를 잠그고, 끝나면 키보드 위치를 돌려줘요
    if (on) from = document.activeElement;
    busy = on; $('btn-run').disabled = $('btn-submit').disabled = on; $('stat').textContent = text || '';
    if (!on && from && document.activeElement === document.body) from.focus();
  }
  function norm(s) { return s.replace(/\s+$/, '').split('\n').map(function (l) { return l.replace(/\s+$/, ''); }).join('\n'); }
  function runClick() {
    if (busy) return;
    save(); show('run');
    lock(true, '컴파일하고 실행하는 중이에요');
    $('console').innerHTML = '<span class="meta">실행 중…</span>';
    var input = $('stdin').value;
    SW_JUDGE.run(LANG, getCode(), input).then(function (r) {
      var ex = Q.examples.find(function (x) { return norm(x['in']) === norm(input); }), same = ex && !r.err && norm(r.out) === norm(ex.out);
      $('console').innerHTML = (r.out ? esc(r.out) : '') + (r.err ? (r.out ? '\n' : '') + '<span class="err">' + esc(r.err) + '</span>' : '') || '<span class="meta">출력이 없어요. ' + { cpp: 'cout 을', c: 'printf 를', py: 'print 를' }[LANG] + ' 빠뜨리지 않았는지 보세요.</span>';
      lock(false, r.compile ? '컴파일 오류' : r.timeout ? '시간 초과: 끝나지 않는 반복문이 있는지 보세요' : ex ? (same ? '예시 출력과 같아요' : '예시 출력과 달라요') : '실행을 마쳤어요');
    }, function (e) { $('console').innerHTML = '<span class="err">' + esc(e.message) + '</span>'; lock(false); });
  }

  /* ── 제출 ── */
  function loadCases() {
    if (window.SW_CASES && SW_CASES[Q.id]) return Promise.resolve(SW_CASES[Q.id]);
    return new Promise(function (ok, no) {
      var s = document.createElement('script'); s.src = 'assets/cases/' + Q.id + '.js?v=' + D.v;
      s.onload = function () { ok(SW_CASES[Q.id]); }; s.onerror = function () { no(new Error('채점용 테스트를 불러오지 못했어요. 새로고침한 뒤 다시 제출해 보세요')); };
      document.head.appendChild(s);
    });
  }
  function diff(mine, want) {   // 정답과 다른 줄 표시
    if (!mine) return '<span class="dl miss">(출력 없음)</span>';
    var a = mine.split('\n'), b = want.split('\n'), h = '', cut = 200;
    for (var i = 0; i < Math.max(a.length, b.length) && i < cut; i++)
      h += i >= a.length ? '<span class="dl miss">(줄이 모자라요)</span>' : '<span class="dl' + (a[i] === b[i] ? '' : ' diff') + '">' + (esc(a[i]) || ' ') + '</span>';
    return h;
  }
  function clip(s) { return s.length > 4000 ? s.slice(0, 4000) + '\n… (뒤 ' + (s.length - 4000) + '자 줄임)' : s; }
  function sec(ms) { return ms < 10 ? '0.01초 미만' : ms / 1000 + '초'; }
  function ok(r, c) { return !!r && !r.err && norm(r.out) === norm(c[1]); }
  function submitClick() {
    if (busy) return;
    save(); show('grade');
    lock(true, '컴파일하는 중이에요'); $('grade-cnt').textContent = '';
    $('grade').innerHTML = '<p class="hint">테스트를 불러오는 중…</p>';
    loadCases().then(function (C) {
      cells(C, [], true);
      return SW_JUDGE.grade(LANG, getCode(), C, function (res) { cells(C, res, true); }).then(function (g) { finish(C, g); });
    }).catch(function (e) { $('grade').innerHTML = '<p class="err">' + esc(e.message) + '</p>'; lock(false); });
  }
  function cells(C, res, live) {
    var done = res.filter(Boolean).length;
    if (live) $('stat').textContent = done ? done + '개까지 돌렸어요' : '컴파일하는 중이에요';
    var h = '<div class="cells" role="group" aria-label="테스트 결과">' + C.map(function (c, i) {
      var r = res[i], s = !r ? '' : ok(r, c) ? 'ok' : 'bad';
      return '<button type="button" class="' + s + '" data-i="' + i + '" aria-pressed="false" aria-label="테스트 ' + (i + 1) + (s === 'ok' ? ' 통과' : s ? ' 틀림' : ' 아직') + '"' + (live || !r ? ' disabled' : '') + '>' + (i + 1) + '</button>';
    }).join('') + '</div>';
    if (live) $('grade').innerHTML = h;
    return h;
  }
  function finish(C, g) {
    if (g.res) C = C.slice(0, g.res.length);
    if (g.compile) {
      $('grade').innerHTML = '<div class="verdict fail"><b class="big">' + (LANG === 'py' ? '문법 오류' : '컴파일 오류') + '</b><span>' + (LANG === 'py' ? 'line 뒤의 숫자가' : MODE[LANG][0] + ' 뒤의 숫자가') + ' 줄 번호예요. 고친 뒤 다시 제출하세요.</span></div><pre class="console err">' + esc(g.compile) + '</pre>';
      return lock(false);
    }
    var pass = C.filter(function (c, i) { return ok(g.res[i], c); }).length, all = pass === C.length, bad = C.findIndex(function (c, i) { return g.res[i] && !ok(g.res[i], c); });
    var ms = Math.max.apply(null, g.res.map(function (r) { return r && r.ms || 0; })), left = g.res.filter(function (r) { return !r; }).length;
    progress = BP.loadProgress(); progress[Q.id] = { passed: pass, total: C.length, at: Date.now() }; BP.saveProgress(progress); renderList();
    $('grade-cnt').textContent = pass + '/' + C.length;
    $('grade').innerHTML = '<div class="verdict ' + (all ? 'pass' : 'fail') + '"><b class="big">' + (all ? '통과' : pass + ' / ' + C.length) + '</b><span>' +
      (all ? '테스트 ' + C.length + '개를 모두 맞혔어요. 가장 오래 걸린 테스트: ' + sec(ms) : left ? '시간 초과가 두 번 나와서 멈췄어요. 남은 ' + left + '개는 돌리지 않았어요.' : '모두 맞아야 통과예요. 빨간 칸을 누르면 입력과 정답을 볼 수 있어요.') + '</span>' +
      (all && after ? '<button class="btn" type="button" id="g-next">다음 문제 ›</button>' : '') + '</div>' + cells(C, g.res) + '<div id="one"></div>';
    if ($('g-next')) $('g-next').onclick = function () { location.href = after; };
    $('grade').querySelector('.cells').onclick = function (e) { var b = e.target.closest('button'); if (b) one(+b.dataset.i); };
    function one(i) {
      var r = g.res[i], c = C[i], good = ok(r, c);
      document.querySelectorAll('.cells button').forEach(function (b, k) { b.setAttribute('aria-pressed', k === i); });
      $('one').innerHTML = (r.err ? '<p class="err pre">' + esc(r.err) + '</p>' : '') + '<div class="case"><div><span class="lbl">테스트 ' + (i + 1) + ' 입력</span><pre>' + esc(clip(c[0].replace(/\n$/, '')) || '(없음)') + '</pre></div><div><span class="lbl">정답</span><pre>' + esc(clip(c[1])) + '</pre></div><div><span class="lbl">내 출력' + (r.ms != null ? ' · ' + sec(r.ms) : '') + '</span><pre>' + (good ? esc(clip(norm(r.out))) : diff(norm(clip(r.out)), norm(clip(c[1])))) + '</pre></div></div>';
    }
    if (bad >= 0) one(bad);
    lock(false, all ? '통과' : '');
  }
  $('btn-run').onclick = runClick;
  $('btn-submit').onclick = submitClick;
  addEventListener('keydown', function (e) {   // Ctrl+Enter 실행, Ctrl+Shift+Enter 제출 (어느 칸에 있어도)
    if (e.key !== 'Enter' || !(e.ctrlKey || e.metaKey)) return;
    e.preventDefault(); e.stopPropagation(); if (e.shiftKey) submitClick(); else runClick();
  }, true);
})();
