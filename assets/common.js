/* 공통: 풀이 기록·작성 중인 코드 저장 (이 브라우저의 localStorage 에만 저장, 어디로도 보내지 않아요)
   저장 이름은 기초프로그래밍에서 쓰던 것(bp.progress.v1 · bp.code.v1 · bp.swea.v1)을 그대로 써요.
   두 사이트의 주소가 같은 kuce26.github.io 라서, 예전에 푼 기록이 여기서도 이어져요.
   그래서 초기화할 때는 이 사이트 문제의 기록만 지우고 기초프로그래밍 기록은 그대로 둬요. */
(function () {
  var PKEY = 'bp.progress.v1';   // { s12q1: {passed, total, at} }
  var CKEY = 'bp.code.v1';       // { s12q1: "코드" }  C++ 은 문제 id 그대로, C 는 s12q1@c, Python 은 s12q1@py
  var RKEY = 'bp.swea.v1';       // { 1204: 체크한 시각 }
  var mem = {};

  function read(key) {
    try {
      var raw = window.localStorage.getItem(key);
      return raw ? JSON.parse(raw) || {} : mem[key] || {};
    } catch (e) { return mem[key] || {}; }
  }
  function write(key, obj) {
    mem[key] = obj;
    try { window.localStorage.setItem(key, JSON.stringify(obj)); } catch (e) { /* 저장 못 해도 화면은 그대로 */ }
  }
  function dropMine(key) {
    var obj = read(key);
    window.BP_PROBLEMS.sets.forEach(function (set) { set.problems.forEach(function (q) { delete obj[q.id]; delete obj[q.id + '@c']; delete obj[q.id + '@py']; }); });
    write(key, obj);
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  window.BP = {
    loadProgress: function () { return read(PKEY); },
    saveProgress: function (p) { write(PKEY, p); },
    loadCode: function () { return read(CKEY); },
    saveCode: function (c) { write(CKEY, c); },
    loadRoad: function () { return read(RKEY); },
    saveRoad: function (o) { write(RKEY, o); },
    resetAll: function () { dropMine(PKEY); dropMine(CKEY); write(RKEY, {}); },
    escapeHtml: escapeHtml,
    /* 세트별 통과 문제 수 */
    setStats: function (set, progress) {
      var pass = 0, tried = 0;
      set.problems.forEach(function (q) {
        var r = progress[q.id];
        if (!r) return;
        tried++;
        if (r.passed === r.total) pass++;
      });
      return { pass: pass, tried: tried, total: set.problems.length };
    }
  };
})();
