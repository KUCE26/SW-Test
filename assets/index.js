/* 대시보드: 목차(C++ 문법 · 유형별 단원 · SWEA 로드맵)에서 고른 줄을 가운데에 보여 주고, 내 기록을 세요.
   한 줄 = 문제 세트 하나(문법 1~10장, 0번 워밍업, 유형별 단원 1~12). 주소는 ?cpp=1~10 · ?unit=0~12 · ?step=1~4(SWEA 단계) */
(function () {
  var D = window.BP_PROBLEMS;
  var steps = document.getElementById('steps');
  if (!D || !steps || !window.BP) return;
  var esc = BP.escapeHtml;
  var KINDS = { cpp: [], unit: [] };
  D.sets.forEach(function (s) { KINDS[s.kind].push(s); });
  function theSet() { return KINDS[kind][cur]; }
  var STAGES = ['입문', '기본', '응용', '심화'];
  var SWEA = 'https://swexpertacademy.com/main/code/problem/problemList.do';

  /* SWEA 방학특강 solving club 문제 (단계별) */
  var ROADMAP = [
    ['1단계 · 배열·문자열·구현 (D2~D3)', [['1204', '최빈수 구하기', 'D2'], ['4836', '색칠하기', 'D2'], ['4873', '반복문자 지우기', 'D2'], ['4881', '배열 최소 합', 'D2'], ['5174', 'subtree', 'D2'], ['1208', 'Flatten', 'D3'], ['1206', 'View', 'D3'], ['1220', 'Magnetic', 'D3'], ['1244', '최대 상금', 'D3']]],
    ['2단계 · 스택·큐·BFS (D3~D4)', [['1218', '괄호 짝짓기', 'D4'], ['1224', '계산기3', 'D4'], ['1210', 'Ladder1', 'D4'], ['1226', '미로1', 'D4'], ['5105', '미로의 거리', 'D3'], ['1238', 'Contact', 'D4'], ['4871', '그래프 경로', 'D2'], ['7465', '창용 마을 무리의 개수', 'D4']]],
    ['3단계 · 트리·그래프·백트래킹 (D3~D6)', [['5178', '노드의 합', 'D3'], ['1248', '공통조상', 'D5'], ['1865', '동철이의 일 분배', 'D4'], ['1861', '정사각형 방', 'D4'], ['1247', '최적 경로', 'D5'], ['1267', '작업순서', 'D6'], ['1251', '하나로', 'D4'], ['1249', '보급로', 'D4']]],
    ['4단계 · 모의 SW 역량테스트 (A형 기출 수준)', [['4008', '숫자 만들기', '모의'], ['1952', '수영장', '모의'], ['4012', '요리사', '모의'], ['2115', '벌꿀채취', '모의'], ['5644', '무선 충전', '모의'], ['2117', '홈 방범 서비스', '모의'], ['4014', '활주로 건설', '모의'], ['1767', '프로세서 연결하기', '샘플'], ['2112', '보호 필름', '모의'], ['1953', '탈주범 검거', '모의']]]
  ];

  var ROAD_LEAD = '방학특강 solving club 35문제를 C++ 로 다시 푸는 로드맵이에요. <b>번호로 검색</b>하면 나와요. 풀고 나면 체크해 두세요(이 브라우저에만 저장).';
  var ITEM = {};   // 번호 → [번호, 이름, 난이도]
  ROADMAP.forEach(function (stage) { stage[1].forEach(function (it) { ITEM[it[0]] = it; }); });

  /* ── 목차 한 줄에 쓸 값 ── */
  function setInfo(k, i) {
    var set = KINDS[k][i], st = BP.setStats(set, BP.loadProgress());
    return { no: k === 'cpp' || i ? set.label : '00', title: set.title, sub: set.sub, unit: '통과', done: st.pass, tried: st.tried, total: st.total };
  }
  function roadInfo(i) {
    var stage = ROADMAP[i], done = BP.loadRoad();
    var n = stage[1].filter(function (it) { return done[it[0]]; }).length;
    var name = stage[0].split(' · ');   // '1단계 · 배열·문자열·구현 (D2~D3)'
    return { no: '0' + (i + 1), title: 'SWEA ' + name[0], sub: name.slice(1).join(' · '), unit: '체크', done: n, tried: n, total: stage[1].length };
  }
  var LIST = { cpp: { n: KINDS.cpp.length, info: setInfo.bind(null, 'cpp') }, unit: { n: KINDS.unit.length, info: setInfo.bind(null, 'unit') }, step: { n: ROADMAP.length, info: roadInfo } };
  function firstOpen(kind) {   // 아직 끝나지 않은 첫 줄
    for (var i = 0; i < LIST[kind].n; i++) { var f = LIST[kind].info(i); if (f.done < f.total) return i; }
    return 0;
  }

  /* 처음 고르는 줄: 주소에 있으면 그 줄. 없으면 아직 끝나지 않은 첫 줄(문법을 다 풀었거나 단원 문제를 시작했으면 유형별 단원부터) */
  var qs = new URLSearchParams(location.search), kind = '', cur = 0;
  [['cpp', 1], ['unit', 0], ['step', 1]].forEach(function (k) {
    var v = parseInt(qs.get(k[0]), 10) - k[1];
    if (!kind && v >= 0 && v < LIST[k[0]].n) { kind = k[0]; cur = v; }
  });
  if (!kind) {
    var started = KINDS.unit.some(function (s) { return BP.setStats(s, BP.loadProgress()).tried; });
    kind = LIST.cpp.n && !started && KINDS.cpp.some(function (s) { var st = BP.setStats(s, BP.loadProgress()); return st.pass < st.total; }) ? 'cpp' : 'unit';
    cur = firstOpen(kind);
  }

  function renderSteps() {
    var h = '';
    for (var i = 0; i < LIST[kind].n; i++) {
      var s = LIST[kind].info(i);
      h += '<button class="row setrow" type="button" data-i="' + i + '" aria-pressed="' + (i === cur) + '">' +
        '<span class="tx"><span class="tt">' + esc(s.title) + '</span><span class="st">' + esc(s.sub) + '</span>' +
        '<span class="sc-bar"><i class="ok" style="width:' + (s.done / s.total * 100) + '%"></i><i class="retry" style="width:' + ((s.tried - s.done) / s.total * 100) + '%"></i></span>' +
        '<span class="sc-foot"><span>' + s.unit + ' <b>' + s.done + '</b> / ' + s.total + '</span><span>' + (s.done === s.total ? '완료 ✓' : s.tried ? '이어서 →' : '시작하기 →') + '</span></span></span>' +
        '<span class="no">' + esc(s.no) + '</span></button>';
    }
    steps.innerHTML = h;
    var tabs = document.querySelectorAll('#kinds button');
    for (var t = 0; t < tabs.length; t++) tabs[t].setAttribute('aria-pressed', tabs[t].getAttribute('data-kind') === kind ? 'true' : 'false');
  }

  /* 내 기록: 워밍업 · 단계별(입문~심화) · SWEA. 모두 문제 데이터와 이 브라우저의 기록에서 세요 */
  function renderRecord() {
    var progress = BP.loadProgress(), sum = {}, all = 0;
    D.sets.forEach(function (set) {
      set.problems.forEach(function (q) {
        var k = set.kind === 'cpp' ? 'C++ 문법' : set.n > 100 ? q.lesson : '워밍업', r = progress[q.id];
        if (!sum[k]) sum[k] = [0, 0];
        sum[k][1]++; all++;
        if (r && r.passed === r.total) sum[k][0]++;
      });
    });
    var road = [0, 0];
    for (var i = 0; i < ROADMAP.length; i++) { var s = roadInfo(i); road[0] += s.done; road[1] += s.total; }
    function line(name, v) {
      return '<div class="kv"><div class="kv-line"><span class="k">' + esc(name) + '</span><span class="v">' + v[0] + ' / ' + v[1] + '</span></div>' +
        '<div class="kv-bar"><i style="width:' + (v[0] / v[1] * 100) + '%"></i></div></div>';
    }
    document.getElementById('record').innerHTML = (sum['C++ 문법'] ? line('C++ 문법', sum['C++ 문법']) : '') + line('워밍업', sum['워밍업']) +
      STAGES.filter(function (k) { return sum[k]; }).map(function (k) { return line('단원 ' + k, sum[k]); }).join('') + line('SWEA 로드맵', road);
    document.getElementById('t-units').textContent = KINDS.cpp.length + ' · ' + (KINDS.unit.length - 1) + '개';
    document.getElementById('t-probs').textContent = all + '문제';
    document.getElementById('t-swea').textContent = road[1] + '문제';
  }

  /* ── 가운데 ── */
  function checkRow(it, done) {
    return '<li><label><input type="checkbox" data-id="' + it[0] + '"' + (done[it[0]] ? ' checked' : '') + '><span class="num">' + it[0] + '</span><span class="nm">' + esc(it[1]) + '</span><span class="dl">' + esc(it[2]) + '</span></label></li>';
  }
  function renderUnit() {
    var set = theSet(), progress = BP.loadProgress(), next = 0, group = '', h = '';
    set.problems.forEach(function (q) {
      var r = progress[q.id], ok = r && r.passed === r.total;
      if (!ok && !next) next = q.no;
      if (set.n > 100 && q.lesson !== group) { h += (group ? '</ul>' : '') + '<h3 class="grp">' + esc(q.lesson) + '</h3><ul class="roadlist">'; group = q.lesson; }
      h += '<li><a href="practice.html?set=' + set.n + '&amp;q=' + q.no + '"' + (ok ? ' class="done"' : '') + '><span class="num">' + q.no + '</span><span class="nm">' + esc(q.title) + '</span>' +
        '<span class="dl">' + (ok ? '통과 ✓' : r ? '다시 풀기' : esc(q.slot)) + '</span></a></li>';
    });
    h = (set.n > 100 ? '' : '<ul class="roadlist">') + h + '</ul>';
    if (set.swea.length) {
      var done = BP.loadRoad();
      h += '<h3 class="grp">이어서 풀 SWEA</h3><ul class="roadlist">' + set.swea.map(function (id) { return checkRow(ITEM[id], done); }).join('') + '</ul>';
    }
    document.getElementById('view').innerHTML = h;
    document.getElementById('lead').innerHTML = esc(set.lead);
    document.getElementById('foot-note').textContent = '테스트 ' + set.problems.reduce(function (n, q) { return n + q.tests; }, 0) + '개로 채점';
    link(next > 1 ? next + '번부터 이어서 →' : '실습 열기 →', 'practice.html?set=' + set.n + '&q=' + (next || 1));
  }
  function renderRoad() {
    var done = BP.loadRoad();
    document.getElementById('view').innerHTML = '<ul class="roadlist">' + ROADMAP[cur][1].map(function (it) { return checkRow(it, done); }).join('') + '</ul>';
    document.getElementById('lead').innerHTML = ROAD_LEAD;
    document.getElementById('foot-note').textContent = roadInfo(cur).sub;
    link('SWEA 문제 목록 열기 ↗', SWEA);
  }
  function link(text, href) {
    var go = document.getElementById('go'), out = /^https:/.test(href);
    go.textContent = text; go.href = href;
    if (out) { go.target = '_blank'; go.rel = 'noopener'; } else { go.removeAttribute('target'); go.removeAttribute('rel'); }
  }

  /* 고른 장의 개념서와 설명 영상 */
  function media(no) {
    var B = window.SW_BOOK || {}, cpp = kind === 'cpp';
    return { book: B[cpp ? 'cpp' : 'algo'], video: (B[cpp ? 'cppVideos' : 'videos'] || {})[no] };
  }

  /* ── 아래: 고른 단원의 핵심 정리 ── */
  function renderConcept() {
    var c = kind !== 'step' && theSet().concept, box = document.getElementById('concept');
    box.hidden = !c;
    if (!c) return;
    document.getElementById('concept-name').textContent = theSet().title;
    document.getElementById('c-when').innerHTML = c.when;
    document.getElementById('c-miss').innerHTML = c.miss;
    var tabs = document.getElementById('c-lang'), l = c.c ? codeLang : 'cpp';   // 코드 틀의 언어
    tabs.hidden = !c.c;
    tabs.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-lang') === l); });
    document.getElementById('c-code').textContent = c[l] || c.code;
    var no = kind === 'cpp' ? cur + 1 : cur, book = media(no).book, ch = book && book.chapters[no], link = document.getElementById('concept-book');
    link.hidden = !ch;
    var v = media(no).video, vid = document.getElementById('concept-video');
    vid.hidden = !v; if (v) { vid.href = v.file; vid.textContent = '설명 영상 보기 (' + v.time + ') ▶'; }
    if (ch) { link.href = book.file + '#page=' + ch.page; link.textContent = '개념서 ' + no + '장으로 자세히 읽기 (' + ch.page + '쪽) ↗'; }
  }

  /* 코드 틀의 언어는 실습 화면에서 고른 언어와 같은 자리에 기억해요 */
  function ui() { try { return JSON.parse(localStorage.getItem('sw.ui.v1')) || {}; } catch (e) { return {}; } }
  var codeLang = /^(c|py)$/.test(ui().lang) ? ui().lang : 'cpp';
  document.getElementById('c-lang').onclick = function (e) {
    var b = e.target.closest('button'), u = ui(); if (!b) return;
    u.lang = codeLang = b.getAttribute('data-lang');
    try { localStorage.setItem('sw.ui.v1', JSON.stringify(u)); } catch (x) {}
    renderConcept();
  };

  function render() {
    document.getElementById('h1').textContent = LIST[kind].info(cur).title;
    renderSteps(); renderRecord(); renderConcept();
    if (kind === 'step') renderRoad(); else renderUnit();
  }

  document.getElementById('view').onchange = function (e) {
    var cb = e.target; if (!cb || cb.type !== 'checkbox') return;
    var d = BP.loadRoad(), id = cb.getAttribute('data-id');
    if (cb.checked) d[id] = Date.now(); else delete d[id];
    BP.saveRoad(d); renderSteps(); renderRecord();
  };
  function show() {
    history.replaceState(null, '', 'index.html?' + kind + '=' + (kind === 'unit' ? cur : cur + 1));
    render();
  }
  steps.onclick = function (e) {
    var b = e.target.closest('button[data-i]'); if (!b) return;
    cur = +b.getAttribute('data-i');
    show();
    steps.querySelector('[data-i="' + cur + '"]').focus({ preventScroll: true });   // 다시 그린 뒤 누른 줄로 키보드 위치를 돌려놓아요
    var head = document.getElementById('featured'), y = head.getBoundingClientRect().top;
    if (y < 0 || y > window.innerHeight - 120) {   // 가운데 칸이 화면 밖이면 데려가요
      head.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    }
  };
  document.getElementById('kinds').onclick = function (e) {
    var b = e.target.closest('button[data-kind]'); if (!b || b.getAttribute('data-kind') === kind) return;
    kind = b.getAttribute('data-kind'); cur = firstOpen(kind);
    show();
  };
  render();

  /* ── 학습 계획: 이번 주(시작 전이면 첫 주)와 전체 ── */
  (function () {
    var P = window.SW_PLAN; if (!P) return;
    var t = new Date(), today = new Date(t - t.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
    function week(d) { return Math.floor((Date.parse(d) / 864e5 + 3) / 7); }   // 월요일에 바뀌는 주 번호
    var at = P.findIndex(function (r) { return r[0] >= today; });
    if (at < 0) at = P.length - 1;
    function table(rows) {
      return '<table><thead><tr><th scope="col">날</th><th scope="col">읽기</th><th scope="col">문제</th><th scope="col">SWEA</th></tr></thead><tbody>' + rows.map(function (r) {
        return '<tr' + (r[0] === today ? ' class="today"' : '') + '><th scope="row">' + esc(r[1]) + '</th><td>' + esc(r[2]) + '</td><td><a href="index.html?' + r[5] + '">' + esc(r[3]) + '</a></td><td>' + esc(r[4]) + '</td></tr>';
      }).join('') + '</tbody></table>';
    }
    var days = P.filter(function (r) { return week(r[0]) === week(P[at][0]); });
    if (days.length < 2 && at + 5 < P.length) days = P.slice(at, at + 6);   // 첫 주는 하루뿐이라 다음 주까지
    document.getElementById('plan-now').textContent = today < P[0][0] ? '1월 1일부터 이렇게 시작해요' : days[0][0] > today ? '다음에 할 것' : '이번 주에 할 것';
    document.getElementById('plan-week').innerHTML = table(days);
    document.getElementById('plan-full').innerHTML = table(P);
  })();

  var reset = document.getElementById('reset');
  reset.onclick = function () {
    if (reset.classList.contains('armed')) { BP.resetAll(); render(); reset.classList.remove('armed'); reset.textContent = '기록 초기화'; }
    else { reset.classList.add('armed'); reset.textContent = '정말 지울까요? 한 번 더 누르세요'; setTimeout(function () { reset.classList.remove('armed'); reset.textContent = '기록 초기화'; }, 3000); }
  };
})();
