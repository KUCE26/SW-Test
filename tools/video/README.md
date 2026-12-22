# 설명 영상 만들기

`files/video-NN-*.mp4`(자료구조 · 알고리즘)와 `files/video-cpp-NN-*.mp4`(C++ 기초 문법)의 원본이에요.

- 자료구조 · 알고리즘은 언어와 상관없는 개념만 다뤄요. 코드와 언어별 함수 이름은 넣지 않고, 그림과 우리말로 적은 풀이 순서로 설명해요.
- C++ 기초 문법은 화면에 코드와 출력을 함께 보여요. 코드는 대본을 돌릴 때 모두 컴파일 · 실행하고, 출력 상자에는 그 결과를 그대로 넣어요.

| 파일 | 내용 |
| --- | --- |
| `v00.py` ~ `v12.py` | 자료구조 · 알고리즘 장마다 대본. `scene`(장면) → `cap`(자막 한 줄 + 화면 몇 개) |
| `c01.py` ~ `c10.py` · `cx.py` | C++ 기초 문법 장마다 대본과 그 도구(코드 상자 · 실행한 출력 · 기호 읽기 · 조사 검사) |
| `vk.py` | 대본에서 쓰는 그림(격자 · 배열 · 스택 · 큐 · 그래프 · 표)과 자막 읽기(숫자 · 영문 → 한글 발음) |
| `vlib.py` · `stage.html` | 음성 + 화면 → mp4 (1920×1080, 30fps) |
| `say.py` · `hear.py` | 음성 합성, 음성 인식으로 되받아 적어 발음 점검 |

```bash
cd tools/book/algo && npm i          # 글꼴
cd ../../video
python3 v04.py read                  # 자막과 읽는 말 확인
python3 v04.py sheet                 # 화면만 모아 보기(음성 없이). 넘침 0 이어야 해요
python3 v04.py                       # out/ 에 mp4 (한 편에 2~3분). 한 번에 하나씩만 돌려요
python3 hear.py v04                  # 발음 점검 (sherpa-onnx SenseVoice 를 asr/ 에 풀어 두기)
```

음성은 Supertonic 3(`k2-fsa/sherpa-onnx` 릴리스 `tts-models` 의 `sherpa-onnx-supertonic-3-tts-int8-2026-05-11`)를 이 폴더에 풀어 두고 써요. 화면에 합성 음성이라고 표시해요. 정점이나 칸의 번호는 「2의 부모」가 아니라 「2번의 부모」처럼 적어야 귀로 들어도 헷갈리지 않아요.

내용 검수는 `read` 와 `sheet` 단계에서 끝내고 영상을 만들어요. 영상을 `files/` 에 넣은 뒤 `python3 tools/book/algo/pages.py videos` 로 사이트의 목록(`assets/book.js`)과 없는 표지 그림(`assets/img/poster-video-….jpg`)을 새로 만들고, 세 쪽(`index` · `unit` · `practice`)의 `?v=` 를 올려요. 첫 장면이 바뀐 영상은 옛 표지 그림을 지우고 돌려요.
