# 설명 영상 만들기

`files/video-NN-*.mp4` 의 원본이에요. 언어와 상관없는 개념만 다뤄요. 코드와 언어별 함수 이름은 넣지 않고, 그림과 우리말로 적은 풀이 순서로 설명해요.

| 파일 | 내용 |
| --- | --- |
| `v00.py` ~ `v12.py` | 장마다 대본. `scene`(장면) → `cap`(자막 한 줄 + 화면 몇 개) |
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
