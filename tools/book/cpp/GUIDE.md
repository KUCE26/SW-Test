# C++ 기초 문법 개념서 + 문법 연습 문제 — 만드는 법

읽는 사람: 대학 1학년. C를 한 학기(변수 · 조건 · 반복 · 함수 · 배열 · 문자열 · 포인터 · 구조체) 배웠고 Python도 조금 안다. C++은 처음이다. 이 책을 1월 첫 주 닷새(하루 2시간, 하루 두 장)에 끝내고 곧바로 「자료구조 · 알고리즘」 개념서로 넘어간다.
그래서 **자료구조와 알고리즘 문제를 풀 때 실제로 쓰는 문법만** 다룬다. 클래스 상속, 템플릿 만들기, 예외, 스마트 포인터, 파일 입출력, 스레드는 다루지 않는다. C와 같은 것은 한두 문장으로 짚고, **C와 달라지는 것**에 힘을 준다.

## 책 (원고 형식 · 말투 · 그림 · 코드 조각은 `tools/book/algo/GUIDE.md`와 같다. 본보기 `tools/book/algo/ms/ch06.md`)
다른 점만 적는다.
- 원고 `tools/book/cpp/ms/chNN.md` (NN = 01~10), 프로그램 `tools/book/cpp/code/chNN/이름.cpp · .in · .out`
- 한 장에 절 3~4개, 그림 3~6개, 예제(@ex) 2~3개, 글 2,800~4,500자, 조판하면 5~8쪽. 코드 하나는 45줄을 넘지 않는다(한 쪽에 들어가야 한다).
- 문법 하나마다: 무엇을 하는 문법인가 → 가장 짧은 코드 → 실행 결과 → C에서는 어떻게 했나(필요할 때) → 틀리기 쉬운 곳. 코드 옆에 결과를 꼭 보여 준다(@io 또는 주석 `// 결과`).
- 오류 메시지가 자주 나는 곳에서는 실제 g++ 메시지의 뜻을 한국어로 풀이한다(직접 컴파일해서 확인한 메시지만).
- 장 끝: `@check 실수 점검`(5~6개) → `@map` 표 6줄: `| 문제 | 이름 | 절 | 첫걸음 |`, 문제 번호는 `C1-1`~`C1-6` 꼴(1장), 이름은 연습 문제 제목과 글자까지 같게.
- 확인: `cd tools/book/cpp && python3 check_ms.py NN` "통과", `python3 build.py --only NN --out wNN` 으로 조판해 훑어본다(브라우저는 한 번에 하나).

## 문법 연습 문제 (사이트에서 직접 쳐 보는 것)
- 장마다 한 세트 6문제: `problems/set1MM/` (MM = 50 + 장 번호. 1장 → set151, 10장 → set160). 파일은 `meta.json`, `pK.md`, `pK_sol.cpp`, `pK_tests.txt` (K = 1~6). `concept.md` 도 `tools/GUIDE.md` 형식으로 하나.
- 단계: 1 · 2 **따라 치기**, 3 **빈칸**, 4 · 5 **직접 쓰기**, 6 **도전**
  - 따라 치기: 「## 따라 쓸 코드」 절에 완성 코드를 ```cpp 블록으로 그대로 보여 주고 「아래 코드를 그대로 쳐 보고, 어떤 줄이 무슨 일을 하는지 확인하세요」라고 한다. 시작 코드는 `#include <iostream>` 과 빈 `main` 정도. 모범 답안은 보여 준 코드와 같다. 책의 예제 코드와 이어지게(같은 문법, 조금 다른 내용) 만든다. 15줄 안팎.
  - 빈칸: 시작 코드의 `// ①` 줄(많아야 ②③까지)만 채운다. 모범 답안은 그 줄만 다르다.
  - 직접 쓰기: 그 장의 문법으로 10~25줄. 도전: 그 장과 앞 장의 문법을 섞어 20~40줄.
- 지문 형식 · 말투 · 테스트 규칙은 `tools/GUIDE.md`와 같다(상황극 없이 SWEA처럼 담백하게, 합니다체). 이미 있는 제목(set12, set101~112)과 겹치지 않게.
- `meta.json`: label "C1"~"C10", title(장 제목), sub, lead(해요체), scored false, lang "cpp", level 0, swea [], slots 6개 `["문법 이름", "따라 치기|빈칸|직접 쓰기|도전"]`
- 확인: `python3 check_cpp.py 151` 이 "모두 통과"

## 장 구성
01 입력과 출력 | Input and Output — 첫 프로그램의 모양(#include, using namespace std, main) / cin · cout과 >> <<, printf와 견주기, 소수점 자릿수(fixed, setprecision) / 여러 줄 · 테스트 여러 개 · 끝까지 읽기, getline과 cin을 섞을 때 / 빠른 입출력 두 줄과 "\n"
02 변수와 연산 | Variables and Operators — int · long long · double · char · bool의 크기와 범위, 넘침 / 몫과 나머지, 형 변환, 정수 나눗셈 / const · auto · 삼항 연산자 / 논리 연산의 단락 평가(격자 밖 검사 순서와 이어 주기)
03 조건과 반복 | Conditions and Loops — if · switch 짧게 / for · while · break · continue, 이중 반복과 빠져나오기 / 범위 기반 for(값 · 참조) / 변수의 범위(for 안에서 선언)
04 함수와 참조 | Functions and References — 함수 만들기, 돌려주기, 선언 순서 / 값으로 넘기기 · 참조로 넘기기(&) · const 참조, C의 포인터 swap과 견주기 / 전역 변수와 지역 변수, 초기값 / 재귀 함수의 모양(짧게), 람다의 모양(정렬에서 쓸 만큼만)
05 배열과 vector | Arrays and Vectors — 배열 복습(초기화, 2차원, 범위 밖) / vector 만들기 · push_back · size · back · resize, 크기와 값으로 만들기 / 2차원 vector와 함수로 넘기기, fill / size_t와 int 비교 경고, 돌면서 지우지 않기
06 string | Strings — char 배열과 다른 점, + · == · < / substr · find · 뒤집기 · 정렬 / 문자와 숫자 바꾸기('0' 빼기, stoi, to_string), 대소문자 / string 배열로 격자 받기
07 구조체와 pair | Structs and Pairs — struct(typedef 없이), 중괄호로 만들기, 멤버 함수 · operator< 짧게 / pair와 tuple 맛보기, 구조화 바인딩 auto [a, b] / 구조체 vector, 견주는 순서(first 다음 second)
08 정렬과 algorithm | Sorting and Algorithms — sort와 범위 [begin, end) / 비교 함수와 람다, 내림차순, 여러 기준, 엄격한 부등호 / max_element · min_element · count · find · reverse · accumulate · unique(정렬 뒤) / next_permutation · lower_bound 쓰는 꼴
09 STL 그릇 | STL Containers — stack · queue · deque / priority_queue(큰 것 먼저, 작은 것 먼저) / set · map(넣기 · 찾기 · 순회 · 없는 키를 []로 읽으면 생기는 일) / 무엇을 고를까 표
10 포인터 · 비트 · 디버깅 | Pointers, Bits, Debugging — 포인터 최소한(&, *, ->, nullptr), 참조와 견주기 / 비트 연산 & | ^ ~ << >>, 켜기 · 끄기 · 확인 / 컴파일 오류 읽기(실제 메시지 5~6개와 뜻) / 실행 오류(배열 밖, 0으로 나누기, 끝없는 재귀)와 중간 출력, assert
