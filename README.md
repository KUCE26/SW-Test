# SW 테스트 준비 (SW-Test)

삼성 SW역량테스트 A형 준비 사이트예요. 기초프로그래밍 실습 사이트의 코딩테스트 트랙을 2026-12-22에 따로 떼어냈어요.

https://kuce26.github.io/SW-Test/

| 단계 | 내용 |
| --- | --- |
| C++ 전환 워밍업 | cin/cout · string · vector · sort · map · stack · queue · 격자 BFS 8문제. 브라우저에서 바로 실행 · 자동 채점 |
| SWEA 1~4단계 | 방학특강 solving club 35문제를 C++ 로 다시 풀기. 문제 본문은 SWEA 에서 풀고, 여기에는 체크만 남겨요 |

## 주소

| 주소 | 화면 |
| --- | --- |
| `index.html` · `index.html?step=0~4` | 대시보드. 0 = 워밍업, 1~4 = SWEA 단계. 값이 없으면 아직 끝나지 않은 첫 단계 |
| `practice.html?set=12&q=1~8` | 실습 화면 (세트 번호는 기초프로그래밍 때 번호 그대로) |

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

## 문제 고치기

원본은 `problems/setN/` 에 있어요 (`meta.json`, `pK.md`, `pK_sol.cpp`, `pK_tests.txt`). `assets/problems.js` 는 생성 파일이라 직접 고치지 않아요.

```bash
python3 tools/verify.py 12   # 모범 답안 · 예시 · 테스트 검사 (g++ 필요)
python3 tools/build.py       # assets/problems.js 다시 만들기 + html 의 ?v= 올리기
```

SWEA 로드맵 목록은 `assets/index.js` 의 `ROADMAP` 에 있어요.

## 디자인

`assets/dash.css` 는 KUCE26 사이트 공통 정본의 사본이라 여기서 고치지 않아요. 이 사이트만의 스타일은 `assets/site.css`(대시보드 · 공통 부품)와 `assets/app.css`(실습 화면)에 있어요.
