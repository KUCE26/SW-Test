# SW 테스트 준비 (SW-Test)

삼성 SW역량테스트 A형 준비 사이트예요. 기초프로그래밍 실습 사이트의 코딩테스트 트랙을 2026-12-22에 따로 떼어냈어요.

https://kuce26.github.io/SW-Test/

| 묶음 | 내용 |
| --- | --- |
| C++ 문법 1~10장 | 자료구조 · 알고리즘에 쓰는 문법만. 장마다 6문제(따라 치기 2 → 빈칸 1 → 직접 쓰기 2 → 도전 1), 모두 60문제 |
| 0. 언어 워밍업 | 입출력 · 문자열 · 정렬 · 맵 · 스택 · 격자 BFS · 2차원 시뮬레이션 8문제. 브라우저에서 바로 실행 · 자동 채점 |
| 1~12. 유형별 단원 | 배열·격자 · 완전탐색 · 시뮬레이션 · 스택·큐 · DFS · BFS · 백트래킹 · DP · 그리디·정렬 · 이분 탐색·투 포인터 · 트리·서로소 집합 · 우선순위 큐·최단 경로. 단원마다 핵심 정리와 10문제(입문 2 → 기본 3 → 응용 3 → 심화 2), 모두 120문제 |
| SWEA 1~4단계 | 방학특강 solving club 35문제를 C++ 로 다시 풀기. 문제 본문은 SWEA 에서 풀고, 여기에는 체크만 남겨요 |

## 개념서 두 권과 영상

| 파일 | 내용 |
| --- | --- |
| `files/cpp-basics.pdf` | 「C++ 기초 문법 (개념서 · 준비편)」. 10장. 장 번호가 「C++ 문법」 문제와 같아요 |
| `files/ds-algo-concept.pdf` | 「자료구조 · 알고리즘 (개념서 · A형)」. 0장(준비)과 유형별 단원과 번호가 같은 12장, 부록. 앞쪽에 1월 1일부터 평일 2시간씩의 학습 계획표 |
| `files/video-00-start.mp4` ~ `video-12-shortest-path.mp4` | 0~12장 설명 영상 13편(편마다 2~3분). 언어와 상관없는 개념만 그림과 우리말 풀이 순서로 설명해요. 음성은 합성 음성(Supertonic 3)이에요 |
| `files/video-cpp-01-io.mp4` ~ `video-cpp-10-pointer-debug.mp4` | C++ 기초 문법 1~10장 설명 영상 10편(편마다 2~3분). 코드와 실행 결과를 함께 보여요 |

원고와 조판 도구는 `tools/book/cpp` 와 `tools/book/algo` 에 있어요. 영상 대본과 만드는 도구는 `tools/video` 에 있어요.

```bash
cd tools/book/algo && npm i                # 글꼴 (저장소에는 안 넣어요). cpp 폴더도 같아요
python3 check_ms.py 00 01 … 12             # 원고 형식 · 코드 실행 · 문제 이름 검사
python3 plan.py                            # 학습 계획표 → 책(ms/front.html) + 사이트(assets/plan.js)
python3 build.py --out book                # out/book.pdf (Chrome · playwright · pypdf 필요)
python3 pages.py                           # 두 책의 PDF 를 files/ 로 옮기고 assets/book.js 의 쪽 번호를 새로 적기
```

## 주소

| 주소 | 화면 |
| --- | --- |
| `index.html?cpp=1~10` | 대시보드의 C++ 문법 1~10장 |
| `index.html?unit=0~12` | 대시보드. 0 = 워밍업, 1~12 = 유형별 단원. 값이 없으면 아직 끝나지 않은 첫 줄 |
| `index.html?step=1~4` | 대시보드의 SWEA 로드맵 1~4단계 |
| `unit.html?cpp=1~10` · `unit.html?unit=0~12` | 단원 쪽. 설명 영상(속도 0.75~2배, 첫 화면 사이트의 강의 영상과 같은 모양) · 핵심 정리 · 개념서 · 문제 목록. 끝에 `#note` 를 붙이면 핵심 정리부터 |
| `practice.html?set=N&q=K` | 실습 화면(문제 · 코드 · 채점만). 워밍업은 `set=12`(기초프로그래밍 때 번호 그대로), 유형별 단원은 `set=101~112`, C++ 문법은 `set=151~160` |

옛 주소(`/Basic-Programming/index.html?track=ct`, `/Basic-Programming/practice.html?set=12&q=K`)로 오면 여기로 넘어와요.

## 기록

이 브라우저의 localStorage 에만 저장하고 어디로도 보내지 않아요. 기초프로그래밍과 주소(kuce26.github.io)가 같아서 저장 이름도 그대로 써요. 예전에 푼 기록이 그대로 이어져요.

| 키 | 내용 |
| --- | --- |
| `bp.progress.v1` | 문제별 통과 수 (기초프로그래밍과 함께 씀) |
| `bp.code.v1` | 작성 중인 코드 (기초프로그래밍과 함께 씀). C++ 은 문제 id 그대로, C 는 `id@c`, Python 은 `id@py` |
| `bp.swea.v1` | SWEA 로드맵 체크 |
| `sw.ui.v1` | 실습 화면의 언어 · 칸 크기 · 글자 크기 · 결과 창 자리 |

- **기록 초기화**는 이 사이트 문제의 기록만 지워요. 기초프로그래밍 기록은 그대로예요.
- 세트 번호가 기초프로그래밍과 겹치면 기록이 섞여요. 새 세트는 **101번부터** 붙여요(유형별 단원 101~, C++ 문법 151~).

## 문제 고치기 · 더하기

원본은 `problems/setN/` 에 있어요. `assets/problems.js` · `assets/langs.js` · `assets/cases/` · `assets/harness.js` 는 생성 파일이라 직접 고치지 않아요. 지문의 형식과 문체는 `tools/GUIDE.md` 에 있어요. 상황극 없이 SWEA 처럼 조건을 바로 적고, 워밍업과 유형별 단원의 지문에는 한 언어에만 맞는 말을 쓰지 않아요.

| 파일 | 내용 |
| --- | --- |
| `meta.json` | `label · title · sub · lead`, 문제마다 `slots`(`["핵심 기술", "입문·기본·응용·심화"]`), 이어서 풀 SWEA 번호 `swea` |
| `concept.md` | 핵심 정리. `## 언제 쓰나요` · `## 기본 코드 틀` · `## 자주 하는 실수` 세 절. 코드 틀의 C · Python 판은 `concept.c` · `concept.py` |
| `pK.md` | 제목, 설명, `## 제약 사항`, `## 입력`, `## 출력`, (따라 치기만 `## 따라 쓸 코드`), `## 시작 코드`, `## 입력 예시 n` / `## 출력 예시 n`, `## Tips` |
| `pK_sol.cpp` | 모범 답안. 입문 · 빈칸 문제는 시작 코드의 `// ①` 줄만 채운 것 |
| `pK_sol.c` · `pK_sol.py` | C · Python 모범 답안 (워밍업과 유형별 단원). 빈칸 문제는 시작 코드 `pK_start.c` · `pK_start.py` 도 |
| `pK_tests.txt` | 손으로 만든 채점 입력 5~8개, `=====` 한 줄로 구분. 앞 두 개는 입력 예시와 같게 |
| `more/pK.json` | 무작위로 늘린 채점 입력과 정답. 문제마다 모두 30~50개, 큰 입력이 있는 문제는 하나 더 |

```bash
python3 tools/check.py 106       # 유형별 단원 검사: 형식 · 답안 · 예시 · 빈칸 규칙 (문법은 check_cpp.py 156)
python3 tools/check_lang.py 106  # C · Python 답안을 모든 테스트로 실행 · 빈칸 시작 코드 검사
python3 tools/grow.py 106        # more/ 다시 만들기 (문법은 tools/gen/grow_cpp_a.py 151~155, grow_cpp_b.py 156~160)
python3 tools/build.py           # 사이트 파일 다시 만들기 + html 의 ?v= 올리기 (3분쯤)
```

## 채점

언어는 C++ · C · Python 가운데 고를 수 있어요(C++ 문법 문제는 C++ 만). 코드는 godbolt.org 의 공개 API 로 보내 컴파일하고 실행해요(`assets/judge.js`, C++17 · C11 은 g++/gcc `-O2`, Python 은 PyPy 3.11). 제출할 때는 코드 앞에 `tools/harness.h`(C · C++) 또는 `tools/harness.py`(Python)를 붙여 한 번만 보내고, 그 프로그램 하나가 테스트를 차례로 모두 돌려요. 테스트마다 2초(Python 은 3초)를 넘으면 시간 초과이고, 시간 초과가 두 번 나오면 멈춰요. 줄 끝 공백과 맨 끝 빈 줄은 무시해요.

실습 화면의 「입출력 예제」는 `assets/ioref.js` 에 있어요. 고친 뒤 `python3 tools/check_io.py` 로 세 언어를 모두 실행해 확인해요.

SWEA 로드맵 목록은 `assets/index.js` 의 `ROADMAP` 에 있어요.

## 디자인

`assets/dash.css` 는 KUCE26 사이트 공통 정본의 사본이라 여기서 고치지 않아요. 대시보드와 단원 쪽만의 스타일은 `assets/site.css` 에 있어요. 실습 화면은 화면을 꽉 채우는 유리 창 모양이라 공통 양식을 쓰지 않고 `assets/ide.css` 하나만 써요.
