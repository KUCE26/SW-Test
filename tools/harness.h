// 채점용 앞부분: 제출한 코드 앞에 붙여 한 번만 컴파일하고, 그 프로그램 하나로 모든 테스트를 차례로 돌린다.
// main 이 시작되기 전에 테스트마다 자식 프로세스를 만들고, 자식만 main 으로 들어간다. 변수 이름은 모두 __judge 안에 있어 제출한 코드와 겹치지 않는다.
// 입력: "<테스트 수> <한 테스트 시간(ms)> <한 테스트 출력 한도>\n" 다음에 테스트마다 "<바이트 수>\n<입력>"
// 출력: 테스트마다 "\n@@KJ <번호> <0 정상, 1 시간 초과, 2 출력 초과> <신호> <종료 코드> <걸린 ms>\n<출력>"
namespace __judge {
typedef long L;
static inline L sc(L n, L a = 0, L b = 0, L c = 0, L d = 0) {
  register L r10 asm("r10") = d; L r;
  asm volatile("syscall" : "=a"(r) : "a"(n), "D"(a), "S"(b), "d"(c), "r"(r10) : "rcx", "r11", "memory");
  return r;
}
static char in[1 << 22], out[1 << 15];
static L num(char*& p) { L v = 0; while (*p < '0') p++; while (*p >= '0' && *p <= '9') v = v * 10 + *p++ - '0'; return v; }
static void put(L v) { char b[24]; int i = 24; do b[--i] = '0' + v % 10; while (v /= 10); sc(1, 1, (L)(b + i), 24 - i); }
static L ms() { L t[2]; sc(228, 1, (L)t); return t[0] * 1000 + t[1] / 1000000; }
__attribute__((constructor(101))) static void run() {
  L n = 0, r;
  while ((r = sc(0, 0, (L)(in + n), sizeof in - 1 - n)) > 0) n += r;
  char* p = in; L t = num(p), lim = num(p), cap = num(p), t0 = ms(), slow = 0;
  for (L i = 0; i < t; i++) {
    L len = num(p); p++;
    int a[2], o[2], st = 0; if (sc(22, (L)a) < 0 || sc(22, (L)o) < 0) sc(231, 0);
    L w = sc(57);
    if (!w) { sc(3, a[0]); sc(3, o[0]); sc(3, o[1]); for (L j = 0; j < len;) { r = sc(1, a[1], (L)(p + j), len - j); if (r <= 0) break; j += r; } sc(231, 0); }
    L c = sc(57);
    if (!c) {
      sc(33, a[0], 0); sc(33, o[1], 1); sc(3, a[0]); sc(3, a[1]); sc(3, o[0]); sc(3, o[1]);
      L rl[2] = {2, 3}; sc(160, 0, (L)rl);
      return;                                   // 자식: 이제 원래 main 이 이 입력으로 시작한다
    }
    if (w < 0 || c < 0) sc(231, 0);             // 프로세스를 못 만드는 서버: 답 없이 끝내면 judge.js 가 하나씩 돌린다
    sc(3, a[0]); sc(3, a[1]); sc(3, o[1]);
    L s0 = ms(), got = 0, dead = 0; struct { int fd; short ev, re; } q = {o[0], 1, 0};
    while (1) {
      L left = lim - (ms() - s0);
      if (left <= 0 || sc(7, (L)&q, 1, left) <= 0) { dead = 1; break; }
      r = sc(0, o[0], (L)(out + got), cap - got);
      if (r <= 0) break;
      got += r; if (got == cap) { dead = 2; break; }
    }
    if (dead) sc(62, c, 9);
    sc(3, o[0]); sc(61, c, (L)&st); sc(62, w, 9); int z; sc(61, w, (L)&z);
    sc(1, 1, (L)"\n@@KJ ", 6); put(i); sc(1, 1, (L)" ", 1); put(dead); sc(1, 1, (L)" ", 1); put(st & 127); sc(1, 1, (L)" ", 1); put(st >> 8 & 255); sc(1, 1, (L)" ", 1); put(ms() - s0); sc(1, 1, (L)"\n", 1);
    sc(1, 1, (L)out, got);
    p += len;
    slow += dead == 1;
    if (slow > 1 || ms() - t0 > 6000) break;    // 시간 초과가 두 번이거나 전체 시간이 길면 멈춘다. 남은 것은 다음 요청에서
  }
  sc(231, 0);
}
}
