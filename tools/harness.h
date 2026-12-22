// 채점용 앞부분(C · C++ 함께 씀): 제출한 코드 앞에 붙여 한 번만 컴파일하고, 그 프로그램 하나로 모든 테스트를 차례로 돌린다.
// main 이 시작되기 전에 테스트마다 자식 프로세스를 만들고, 자식만 main 으로 들어간다. 이름은 모두 __kj 로 시작해 제출한 코드와 겹치지 않는다.
// 입력: "<테스트 수> <한 테스트 시간(ms)> <한 테스트 출력 한도>\n" 다음에 테스트마다 "<바이트 수>\n<입력>"
// 출력: 테스트마다 "\n@@KJ <번호> <0 정상, 1 시간 초과, 2 출력 초과> <신호> <종료 코드> <걸린 ms>\n<출력>"
/* 여기부터 */
static long __kjs(long n, long a, long b, long c, long d) {
  register long r10 __asm__("r10") = d; long r;
  __asm__ volatile("syscall" : "=a"(r) : "a"(n), "D"(a), "S"(b), "d"(c), "r"(r10) : "rcx", "r11", "memory");
  return r;
}
static char __kji[1 << 22], __kjo[1 << 15];
static long __kjn(char** p) { long v = 0; while (**p < '0') ++*p; while (**p >= '0' && **p <= '9') { v = v * 10 + **p - '0'; ++*p; } return v; }
static void __kjp(long v, const char* e) { char b[24]; int i = 23; b[23] = *e; do b[--i] = (char)('0' + v % 10); while (v /= 10); __kjs(1, 1, (long)(b + i), 24 - i, 0); }
static long __kjt(void) { long t[2]; __kjs(228, 1, (long)t, 0, 0); return t[0] * 1000 + t[1] / 1000000; }
__attribute__((constructor(101))) static void __kjr(void) {
  long n = 0, r, i, j, t, lim, cap, t0, slow = 0; char* p = __kji;
  while ((r = __kjs(0, 0, (long)(__kji + n), sizeof __kji - 1 - n, 0)) > 0) n += r;
  t = __kjn(&p); lim = __kjn(&p); cap = __kjn(&p); t0 = __kjt();
  for (i = 0; i < t; i++) {
    long len = __kjn(&p), w, c, s0, got = 0, dead = 0; int a[2], o[2], st = 0, z; struct { int fd; short ev, re; } q;
    p++;
    if (__kjs(22, (long)a, 0, 0, 0) < 0 || __kjs(22, (long)o, 0, 0, 0) < 0) __kjs(231, 0, 0, 0, 0);
    w = __kjs(57, 0, 0, 0, 0);
    if (!w) { __kjs(3, a[0], 0, 0, 0); __kjs(3, o[0], 0, 0, 0); __kjs(3, o[1], 0, 0, 0); for (j = 0; j < len; j += r) { r = __kjs(1, a[1], (long)(p + j), len - j, 0); if (r <= 0) break; } __kjs(231, 0, 0, 0, 0); }
    c = __kjs(57, 0, 0, 0, 0);
    if (!c) {
      long rl[2] = {lim / 1000 + 1, lim / 1000 + 2};
      __kjs(33, a[0], 0, 0, 0); __kjs(33, o[1], 1, 0, 0); __kjs(3, a[0], 0, 0, 0); __kjs(3, a[1], 0, 0, 0); __kjs(3, o[0], 0, 0, 0); __kjs(3, o[1], 0, 0, 0);
      __kjs(160, 0, (long)rl, 0, 0);
      return;                                        // 자식: 이제 원래 main 이 이 입력으로 시작한다
    }
    if (w < 0 || c < 0) __kjs(231, 0, 0, 0, 0);      // 프로세스를 못 만드는 서버: 답 없이 끝내면 judge.js 가 하나씩 돌린다
    __kjs(3, a[0], 0, 0, 0); __kjs(3, a[1], 0, 0, 0); __kjs(3, o[1], 0, 0, 0);
    s0 = __kjt(); q.fd = o[0]; q.ev = 1; q.re = 0;
    while (1) {
      long left = lim - (__kjt() - s0);
      if (left <= 0 || __kjs(7, (long)&q, 1, left, 0) <= 0) { dead = 1; break; }
      r = __kjs(0, o[0], (long)(__kjo + got), cap - got, 0);
      if (r <= 0) break;
      got += r; if (got == cap) { dead = 2; break; }
    }
    if (dead) __kjs(62, c, 9, 0, 0);
    __kjs(3, o[0], 0, 0, 0); __kjs(61, c, (long)&st, 0, 0); __kjs(62, w, 9, 0, 0); __kjs(61, w, (long)&z, 0, 0);
    __kjs(1, 1, (long)"\n@@KJ ", 6, 0); __kjp(i, " "); __kjp(dead, " "); __kjp(st & 127, " "); __kjp(st >> 8 & 255, " "); __kjp(__kjt() - s0, "\n");
    __kjs(1, 1, (long)__kjo, got, 0);
    p += len;
    slow += dead == 1;
    if (slow > 1 || __kjt() - t0 > 5000) break;      // 시간 초과가 두 번이거나 전체 시간이 길면 멈춘다. 남은 것은 다음 요청에서
  }
  __kjs(231, 0, 0, 0, 0);
}
