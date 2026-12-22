# SW 테스트 준비 (SW-Test)

삼성 SW역량테스트 A형 준비 사이트예요. 기초프로그래밍 실습 사이트의 코딩테스트 트랙을 2026-12-22에 따로 떼어냈어요.

https://kuce26.github.io/SW-Test/

| 묶음 | 내용 |
| --- | --- |
| 0. C++ 전환 워밍업 | cin/cout · string · vector · sort · map · stack · queue · 격자 BFS 8문제. 브라우저에서 바로 실행 · 자동 채점 |
| 1~12. 유형별 단원 | 배열·격자 · 완전탐색 · 시뮬레이션 · 스택·큐 · DFS · BFS · 백트래킹 · DP · 그리디·정렬 · 이분 탐색·투 포인터 · 트리·서로소 집합 · 우선순위 큐·최단 경로. 단원마다 핵심 정리와 10문제(입문 2 → 기본 3 → 응용 3 → 심화 2), 모두 120문제 |
| SWEA 1~4단계 | 방학특강 solving club 35문제를 C++ 로 다시 풀기. 문제 본문은 SWEA 에서 풀고, 여기에는 체크만 남겨요 |

## 주소

| 주소 | 화면 |
| --- | --- |
| `index.html?unit=0~12` | 대시보드. 0 = 워밍업, 1~12 = 유형별 단원. 값이 없으면 아직 끝나지 않은 첫 단원 |
| `index.html?step=1~4` | 대시보드의 SWEA 로드맵 1~4단계 |
| `practice.html?set=N&q=K` | 실습 화면. 워밍업은 `set=12`(기초프로그래밍 때 번호 그대로), 유형별 단원은 `set=101~112` |

옛 주소(`/Basic-Programming/index.html?track=ct`, `/Basic-Programming/practice.html?set=12&q=K`)로 오면 여기로 넘어와요.

## 기록

이 브라우저의 localStorage 에만 저장하고 어디로도 보내지 않아요. 기초프로그래밍과 주소(kuce26.github.io)가 같아서 저장 이름도 그대로 써요. 예전에 푼 기록이 그대로 이어져요.

| 키 | 내용 |
| --- | --- |
| `bp.progress.v1` | 문제별 통과 수 (기초프로그래밍과 함께 씀) |
| `bp.code.v1` | 작성 중인 코드 (기초프로그래밍과 함께 씀) |
| `bp.swea.v1` | SWEA 로드맵 체크 |

- **기록 초기화**는 이 사이트 문제의 기록만 지워요. 기초프로그래밍 기록은 그대로예요.
- 세트 번호가 기초프로그래밍과 겹치면 기록이 섞여요. 새 세트는 **101번부터** 붙여요.

## 문제 고치기 · 더하기

원본은 `problems/setN/` 에 있어요. `assets/problems.js` 는 생성 파일이라 직접 고치지 않아요.

| 파일 | 내용 |
| --- | --- |
| `meta.json` | `label · title · sub · lead`, 문제마다 `slots`(`["핵심 기술", "입문·기본·응용·심화"]`), 이어서 풀 SWEA 번호 `swea` |
| `concept.md` | 유형별 단원의 핵심 정리. `## 언제 쓰나요` · `## 기본 코드 틀` · `## 자주 하는 실수` 세 절 |
| `pK.md` | 제목, 이야기, `## 지시사항`, `## 시작 코드`, `## 입력 예시 n` / `## 출력 예시 n`, `## Tips` |
| `pK_sol.cpp` | 모범 답안. 입문 문제는 시작 코드의 `// ①` 줄만 채운 것 |
| `pK_tests.txt` | 채점 입력 5~8개, `=====` 한 줄로 구분. 앞 두 개는 입력 예시와 같게. 기대 출력은 빌드할 때 모범 답안을 돌려 만들어요 |

```bash
python3 tools/verify.py 106  # 한 세트 검사: 모범 답안 · 예시 · 테스트 (g++ 필요)
python3 tools/build.py       # 모든 세트로 assets/problems.js 다시 만들기 + html 의 ?v= 올리기 (1분쯤)
```

`tools/verify.py` 가 만드는 `cases.json` 은 확인용이라 유형별 단원에서는 저장소에 넣지 않아요.

SWEA 로드맵 목록은 `assets/index.js` 의 `ROADMAP` 에 있어요.

## 디자인

`assets/dash.css` 는 KUCE26 사이트 공통 정본의 사본이라 여기서 고치지 않아요. 이 사이트만의 스타일은 `assets/site.css`(대시보드 · 공통 부품)와 `assets/app.css`(실습 화면)에 있어요.
