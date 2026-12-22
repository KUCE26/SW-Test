/* 대시보드: 목차(C++ 워밍업 → SWEA 1~4단계)에서 고른 단계를 가운데에 보여 주고, 내 기록을 세요 */
(function () {
  var D = window.BP_PROBLEMS;
  var steps = document.getElementById('steps');
  if (!D || !steps || !window.BP) return;
  var esc = BP.escapeHtml;
  var WARM = D.sets[0];
  var SWEA = 'https://swexpertacademy.com/main/code/problem/problemList.do';

  /* SWEA 방학특강 solving club 문제 (단계별) */
  var ROADMAP = [
    ['1단계 · 배열·문자열·구현 (D2~D3)', [['1204', '최빈수 구하기', 'D2'], ['4836', '색칠하기', 'D2'], ['4873', '반복문자 지우기', 'D2'], ['4881', '배열 최소 합', 'D2'], ['5174', 'subtree', 'D2'], ['1208', 'Flatten', 'D3'], ['1206', 'View', 'D3'], ['1220', 'Magnetic', 'D3'], ['1244', '최대 상금', 'D3']]],
    ['2단계 · 스택·큐·BFS (D3~D4)', [['1218', '괄호 짝짓기', 'D4'], ['1224', '계산기3', 'D4'], ['1210', 'Ladder1', 'D4'], ['1226', '미로1', 'D4'], ['5105', '미로의 거리', 'D3'], ['1238', 'Contact', 'D4'], ['4871', '그래프 경로', 'D2'], ['7465', '창용 마을 무리의 개수', 'D4']]],
    ['3단계 · 트리·그래프·백트래킹 (D3~D6)', [['5178', '노드의 합', 'D3'], ['1248', '공통조상', 'D5'], ['1865', '동철이의 일 분배', 'D4'], ['1861', '정사각형 방', 'D4'], ['1247', '최적 경로', 'D5'], ['1267', '작업순서', 'D6'], ['1251', '하나로', 'D4'], ['1249', '보급로', 'D4']]],
    ['4단계 · 모의 SW 역량테스트 (A형 기출 수준)', [['4008', '숫자 만들기', '모의'], ['1952', '수영장', '모의'], ['4012', '요리사', '모의'], ['2115', '벌꿀채취', '모의'], ['5644', '무선 충전', '모의'], ['2117', '홈 방범 서비스', '모의'], ['4014', '활주로 건설', '모의'], ['1767', '프로세서 연결하기', '샘플'], ['2112', '보호 필름', '모의'], ['1953', '탈주범 검거', '모의']]]
  ];

  var WARM_LEAD = '먼저 <b>C++ 워밍업</b> 세트로 cin/cout·string·vector·sort·map·stack·queue 와 격자 BFS 뼈대를 손에 익혀요. 그다음 방학특강 때 Python 으로 풀었던 <b>SWEA 문제를 C++ 로 다시</b> 풀어요. 문제를 이미 알아서 언어 차이에만 집중할 수 있어요.';
  var ROAD_LEAD = '방학특강 solving club 35문제를 C++ 로 다시 푸는 로드맵이에요. <b>번호로 검색</b>하면 나와요. 풀고 나면 체크해 두세요(이 브라우저에만 저장).';

  /* ── 단계 목록: 0 = 워밍업, 1~4 = SWEA ── */
  function info(i) {
    if (i === 0) {
      var st = BP.setStats(WARM, BP.loadProgress());
      return { no: '00', title: WARM.title, sub: '브라우저에서 바로 풀고 채점', unit: '통과', done: st.pass, tried: st.tried, total: st.total };
    }
    var stage = ROADMAP[i - 1], done = BP.loadRoad();
    var n = stage[1].filter(function (it) { return done[it[0]]; }).length;
    var name = stage[0].split(' · ');   // '1단계 · 배열·문자열·구현 (D2~D3)'
    return { no: '0' + i, title: 'SWEA ' + name[0], sub: name.slice(1).join(' · '), unit: '체크', done: n, tried: n, total: stage[1].length };
  }
  var N = ROADMAP.length + 1;

  /* 처음 고르는 단계: 주소의 ?step=(0~4), 없으면 아직 끝나지 않은 첫 단계 */
  var cur = parseInt(new URLSearchParams(location.search).get('step'), 10);
  if (!(cur >= 0 && cur < N)) {
    cur = 0;
    for (var i = 0; i < N; i++) { var f = info(i); if (f.done < f.total) { cur = i; break; } }
  }

  function renderSteps() {
    var h = '';
    for (var i = 0; i < N; i++) {
      var s = info(i);
      h += '<button class="row setrow" type="button" data-step="' + i + '" aria-pressed="' + (i === cur) + '">' +
        '<span class="tx"><span class="tt">' + esc(s.title) + '</span><span class="st">' + esc(s.sub) + '</span>' +
        '<span class="sc-bar"><i class="ok" style="width:' + (s.done / s.total * 100) + '%"></i><i class="retry" style="width:' + ((s.tried - s.done) / s.total * 100) + '%"></i></span>' +
        '<span class="sc-foot"><span>' + s.unit + ' <b>' + s.done + '</b> / ' + s.total + '</span><span>' + (s.done === s.total ? '완료 ✓' : s.tried ? '이어서 →' : '시작하기 →') + '</span></span></span>' +
        '<span class="no">' + s.no + '</span></button>';
    }
    steps.innerHTML = h;
  }

  function renderRecord() {
    var h = '', swea = 0;
    for (var i = 0; i < N; i++) {
      var s = info(i);
      if (i) swea += s.total;
      h += '<div class="kv"><div class="kv-line"><span class="k">' + esc(s.title) + '</span><span class="v">' + s.done + ' / ' + s.total + '</span></div>' +
        '<div class="kv-bar"><i style="width:' + (s.done / s.total * 100) + '%"></i></div></div>';
    }
    document.getElementById('record').innerHTML = h;
    document.getElementById('t-warm').textContent = WARM.problems.length + '문제';
    document.getElementById('t-swea').textContent = swea + '문제';
  }

  /* 가운데: 워밍업이면 문제 여덟 줄, SWEA 면 체크 목록 */
  function renderView() {
    var s = info(cur), view = document.getElementById('view'), go = document.getElementById('go');
    document.getElementById('h1').textContent = s.title;
    document.getElementById('lead').innerHTML = cur ? ROAD_LEAD : WARM_LEAD;
    if (!cur) {
      var progress = BP.loadProgress(), next = 0;
      view.innerHTML = '<ul class="roadlist">' + WARM.problems.map(function (q) {
        var r = progress[q.id], ok = r && r.passed === r.total;
        if (!ok && !next) next = q.no;
        return '<li><a href="practice.html?set=' + WARM.n + '&amp;q=' + q.no + '"' + (ok ? ' class="done"' : '') + '><span class="num">' + q.no + '</span><span class="nm">' + esc(q.title) + '</span>' +
          '<span class="dl">' + (ok ? '통과 ✓' : r ? '다시 풀기' : esc(q.slot)) + '</span></a></li>';
      }).join('') + '</ul>';
      document.getElementById('foot-note').textContent = '지시사항 • 코드 작성 • 실행 · 제출 • 테스트케이스 채점';
      go.textContent = next > 1 ? next + '번부터 이어서 →' : '실습 열기 →';
      go.href = 'practice.html?set=' + WARM.n + '&q=' + (next || 1);
      go.removeAttribute('target'); go.removeAttribute('rel');
      return;
    }
    var done = BP.loadRoad();
    view.innerHTML = '<ul class="roadlist">' + ROADMAP[cur - 1][1].map(function (it) {
      return '<li><label><input type="checkbox" data-id="' + it[0] + '"' + (done[it[0]] ? ' checked' : '') + '><span class="num">' + it[0] + '</span><span class="nm">' + esc(it[1]) + '</span><span class="dl">' + esc(it[2]) + '</span></label></li>';
    }).join('') + '</ul>';
    document.getElementById('foot-note').textContent = s.sub;
    go.textContent = 'SWEA 문제 목록 열기 ↗';
    go.href = SWEA; go.target = '_blank'; go.rel = 'noopener';
  }

  function render() { renderSteps(); renderRecord(); renderView(); }

  document.getElementById('view').onchange = function (e) {
    var cb = e.target; if (!cb || cb.type !== 'checkbox') return;
    var d = BP.loadRoad(), id = cb.getAttribute('data-id');
    if (cb.checked) d[id] = Date.now(); else delete d[id];
    BP.saveRoad(d); renderSteps(); renderRecord();
  };
  steps.onclick = function (e) {
    var b = e.target.closest('button[data-step]'); if (!b) return;
    cur = +b.getAttribute('data-step');
    history.replaceState(null, '', 'index.html?step=' + cur);
    render();
    steps.querySelector('[data-step="' + cur + '"]').focus({ preventScroll: true });   // 다시 그린 뒤 누른 줄로 키보드 위치를 돌려놓아요
    var head = document.getElementById('featured'), y = head.getBoundingClientRect().top;
    if (y < 0 || y > window.innerHeight - 120) {   // 좁은 화면에서는 가운데 칸이 화면 밖에 있어요
      head.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    }
  };
  render();

  var reset = document.getElementById('reset');
  reset.onclick = function () {
    if (reset.classList.contains('armed')) { BP.resetAll(); render(); reset.classList.remove('armed'); reset.textContent = '기록 초기화'; }
    else { reset.classList.add('armed'); reset.textContent = '정말 지울까요? 한 번 더 누르세요'; setTimeout(function () { reset.classList.remove('armed'); reset.textContent = '기록 초기화'; }, 3000); }
  };
})();
