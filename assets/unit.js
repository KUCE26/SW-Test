/* 단원 쪽: unit.html?cpp=1~10(C++ 문법) · ?unit=0~12(유형별 단원). 주소 끝에 #note 를 붙이면 핵심 정리부터 열려요.
   설명 영상 판은 첫 화면 사이트(KUCE26.github.io)의 「강의 영상」과 같은 모양 · 같은 속도 단계예요.
   단원을 바꿔도 쪽을 새로 열지 않아서 고른 속도가 이어지고, 다음에 열 때도 이 브라우저가 기억해요. */
(function () {
  var D = window.BP_PROBLEMS, B = window.SW_BOOK;
  if (!D || !B || !window.BP) return;
  var $ = function (id) { return document.getElementById(id); }, esc = BP.escapeHtml, vid = $('vid-el');
  var KINDS = {
    cpp: { name: 'C++ 문법', book: B.cpp, videos: B.cppVideos, first: 1, file: 'CPP 기초 문법' },
    unit: { name: '유형별 단원', book: B.algo, videos: B.videos, first: 0, file: '자료구조 알고리즘' }
  };
  Object.keys(KINDS).forEach(function (k) { KINDS[k].sets = D.sets.filter(function (s) { return s.kind === k; }); });
  var RATES = [0.75, 1, 1.25, 1.5, 2];

  /* 화면 취향(언어 · 영상 속도)은 실습 화면과 같은 자리에 기억해요 */
  function ui() { try { return JSON.parse(localStorage.getItem('sw.ui.v1')) || {}; } catch (e) { return {}; } }
  function keep(k, v) { var u = ui(); u[k] = v; try { localStorage.setItem('sw.ui.v1', JSON.stringify(u)); } catch (e) {} }
  var codeLang, rate;
  function taste() { var u = ui(); codeLang = /^(c|py)$/.test(u.lang) ? u.lang : 'cpp'; rate = RATES.indexOf(u.rate) < 0 ? 1 : u.rate; }
  taste();

  var kind, K, no, S, V, mat;
  function url(n, m) { return 'unit.html?' + kind + '=' + n + (m === 'note' ? '#note' : ''); }
  function setOf(n) { return K.sets[n - K.first]; }
  function read() {   // 주소 → 단원
    var qs = new URLSearchParams(location.search);
    kind = !qs.has('cpp') && qs.has('unit') ? 'unit' : 'cpp'; K = KINDS[kind];
    no = parseInt(qs.get(kind), 10);
    if (!setOf(no)) no = K.first;
    mat = location.hash === '#note' ? 'note' : 'video';
  }
  function tab(attr, v, on, text, label) { return '<button class="tab" type="button" data-' + attr + '="' + v + '" aria-pressed="' + on + '"' + (label ? ' aria-label="' + esc(label) + '"' : '') + '>' + text + '</button>'; }
  function press(box, attr, v) { [].forEach.call($(box).querySelectorAll('[data-' + attr + ']'), function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-' + attr) === String(v)); }); }

  function render() {
    S = setOf(no); V = K.videos[no];
    var st = BP.setStats(S, BP.loadProgress()), ch = K.book.chapters[no], next = 0, name = K.file + ' ' + ('0' + no).slice(-2) + '장 ' + S.title.replace(/[^0-9A-Za-z가-힣]+/g, ' ');
    document.title = S.title + ' · ' + K.name + ' · SW 테스트 준비';
    $('cr-kind').textContent = K.name; $('cr-kind').href = 'index.html?' + kind + '=' + no;
    $('cr-unit').textContent = $('title').textContent = S.title;
    $('sub').textContent = S.sub;
    $('stats').innerHTML = [no + '장', '문제 ' + st.total + '개', '통과 ' + st.pass + '개', '영상 ' + V.time].map(function (t) { return '<span class="pill">' + t + '</span>'; }).join('');
    $('book').href = K.book.file + '#page=' + ch.page; $('book').textContent = '개념서 ' + no + '장 (' + ch.page + '쪽) ↗';

    /* 영상 */
    vid.poster = 'assets/img/poster-' + V.file.slice(6, -4) + '.jpg';
    if (vid.getAttribute('src') !== V.file) vid.src = V.file;
    vid.setAttribute('aria-label', no + '장 ' + S.title + ' 설명 영상');
    speed();
    $('nos').innerHTML = '<span class="lbl">' + K.name + '</span>' + K.sets.map(function (s, i) {
      var n = i + K.first; return tab('no', n, n === no, n, n + '장 ' + s.title + ' · ' + K.videos[n].time);
    }).join('');
    $('vid-cap').textContent = no + '장 ' + S.title + ' · ' + V.time;
    $('vid-dl').href = V.file; $('vid-dl').download = name.trim() + '.mp4'; $('vid-dl-t').textContent = '이 영상 받기 · ' + V.size;

    /* 문제 */
    var progress = BP.loadProgress(), group = '', h = '';
    S.problems.forEach(function (q) {
      var r = progress[q.id], ok = r && r.passed === r.total;
      if (!ok && !next) next = q.no;
      if (S.n > 100 && q.lesson !== group) { h += (group ? '</ul>' : '') + '<h4 class="grp">' + esc(q.lesson) + '</h4><ul class="roadlist">'; group = q.lesson; }
      h += '<li><a href="practice.html?set=' + S.n + '&amp;q=' + q.no + '"' + (ok ? ' class="done"' : '') + '><span class="num">' + q.no + '</span><span class="nm">' + esc(q.title) + '</span>' + (ok ? '<span class="dl">통과 ✓</span>' : r ? '<span class="dl">다시 풀기</span>' : '') + '</a></li>';
    });
    $('probs').innerHTML = (S.n > 100 ? '' : '<ul class="roadlist">') + h + '</ul>';
    $('probs-h').textContent = 'PROBLEMS (문제 ' + st.total + '개)';
    $('go').href = $('nav-prac').href = 'practice.html?set=' + S.n + '&q=' + (next || 1);
    $('go').textContent = next > 1 ? next + '번부터 이어서 →' : '실습 열기 →';

    /* 핵심 정리 */
    $('c-when').innerHTML = S.concept.when; $('c-miss').innerHTML = S.concept.miss;
    code();
    side('prev', no - 1, '← '); side('next', no + 1, '');
    show();
  }
  function side(id, n, mark) {   // 앞뒤 단원
    var s = setOf(n), a = $(id);
    a.hidden = !s;
    if (s) { a.href = url(n, mat); a.setAttribute('data-no', n); a.textContent = mark + n + '장 ' + s.title + (mark ? '' : ' →'); }
  }
  function code() {   // 코드 틀의 언어(C++ 문법은 C++ 만)
    var l = S.concept.c ? codeLang : 'cpp';
    $('c-lang').hidden = !S.concept.c;
    press('c-lang', 'lang', l);
    $('c-code').textContent = S.concept[l] || S.concept.code;
  }
  function show() {   // 자료 탭
    press('mats', 'mat', mat);
    $('v-video').hidden = $('vid-dl').hidden = mat !== 'video';
    $('v-note').hidden = mat !== 'note';
    $('feat-title').textContent = S.title + (mat === 'video' ? ' 설명 영상' : ' 핵심 정리');
    $('foot-note').textContent = mat === 'video' ? '자막 · 합성 음성 · 속도 0.75~2배' : '언제 쓰나요 · 코드 틀 · 자주 하는 실수';
    if (mat !== 'video') vid.pause();
  }
  function speed() { vid.defaultPlaybackRate = vid.playbackRate = rate; press('rates', 'rate', rate); }

  function go(n) {
    if (n === no) return;
    no = n; history.pushState(null, '', url(no, mat)); render();
  }
  $('rates').innerHTML = '<span class="lbl">속도</span>' + RATES.map(function (r) { return tab('rate', r, r === rate, r + '×'); }).join('');
  $('rates').onclick = function (e) { var b = e.target.closest('[data-rate]'); if (b) { rate = +b.getAttribute('data-rate'); keep('rate', rate); speed(); } };
  vid.addEventListener('loadedmetadata', speed);
  $('nos').onclick = function (e) {
    var b = e.target.closest('[data-no]'); if (!b) return;
    go(+b.getAttribute('data-no'));
    $('nos').querySelector('[data-no="' + no + '"]').focus({ preventScroll: true });   // 다시 그린 뒤 누른 번호로 키보드 위치를 돌려놓아요
  };
  $('mats').onclick = function (e) {
    var b = e.target.closest('[data-mat]'); if (!b) return;
    mat = b.getAttribute('data-mat'); history.replaceState(null, '', url(no, mat)); render();
  };
  $('c-lang').onclick = function (e) { var b = e.target.closest('[data-lang]'); if (b) { codeLang = b.getAttribute('data-lang'); keep('lang', codeLang); code(); } };
  ['prev', 'next'].forEach(function (id) {
    $(id).onclick = function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button) return;   // 새 탭으로 열기는 그대로
      e.preventDefault(); go(+this.getAttribute('data-no')); window.scrollTo(0, 0); $('title').focus({ preventScroll: true });
    };
  });
  window.addEventListener('popstate', function () { read(); render(); });
  window.addEventListener('pageshow', function (e) { if (e.persisted) { taste(); render(); } });   // 실습에서 돌아왔을 때 통과 표시 · 고른 언어
  read(); render();
})();
