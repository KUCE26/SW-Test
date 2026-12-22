"""학습 계획표 — 책의 표(front.html)와 사이트(assets/plan.js)를 한 자료에서 만든다.  python3 plan.py"""
import datetime as D, json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
OFF={"2/8","2/9"}
R=[]  # (읽기, 문제 글자, SWEA, 사이트 주소)
for a in (1,3,5,7,9): R.append((f"문법 {a} · {a+1}장",f"C{a}-1 ~ C{a+1}-6","",f"cpp={a}"))
R.append(("0장 전체","0-1 ~ 0-8","","unit=0"))
def ch(n,*rows):
    for rd,a,b,sw in rows: R.append((f"{n}장 {rd}",f"{n}-{a} ~ {n}-{b}" if b-a>1 else f"{n}-{a} · {n}-{b}",sw,f"unit={n}"))
C="실수 점검"
ch(1,("1.1–1.3",1,5,"1204"),("1.4–1.5",6,8,"4836"),(C,9,10,"1206 · 1220"))
ch(2,("2.1–2.3",1,5,""),("2.4–2.5",6,8,""),(C,9,10,"틀린 문제 다시"))
ch(3,("3.1–3.3",1,5,""),("3.4–3.5",6,8,"1208"),(C,9,10,"1210"))
ch(4,("4.1–4.3",1,5,"1218"),("4.4–4.5",6,8,"4873"),(C,9,10,"1224"))
ch(5,("5.1–5.3",1,5,""),("5.4–5.5",6,8,"4871"),(C,9,10,"7465 · 1861"))
ch(6,("6.1–6.2",1,5,""),("6.3–6.5",6,8,"1226"),(C,9,10,"5105 · 1238"))
ch(7,("7.1–7.3",1,5,"4881"),("7.4–7.5",6,8,"1865"),(C,9,10,"1244"))
ch(8,("8.1–8.3",1,5,""),("8.4–8.5",6,8,""),(C,9,10,"1247"))
ch(9,("9.1–9.3",1,5,""),("9.4–9.5",6,10,""))
ch(10,("10.1–10.3",1,5,""),("10.4–10.5",6,10,""))
ch(11,("11.1–11.3",1,5,"5174 · 5178"),("11.4–11.5",6,10,"1248 · 1251"))
ch(12,("12.1–12.2",1,5,"1267"),("12.3–12.5",6,10,"1249"))
R.append(("부록 A.2–A.4","시간 재고 풀기","4012 요리사","step=4"))
d=D.date(2027,1,1); days=[]
while len(days)<len(R):
    k=f"{d.month}/{d.day}"
    if d.weekday()<5 and k not in OFF: days.append((d,k+" "+"월화수목금토일"[d.weekday()]))
    d+=D.timedelta(1)
assert len(R)==39 and days[-1][1]=="2/26 금",(len(R),days[-1])
rows=[(k,)+r for (_,k),r in zip(days,R)]; iso=[x.isoformat() for x,_ in days]
rows.append(("2/27–3/1","틀린 장의 코드 틀","시간 재고 풀기","2117 · 1952","step=4")); iso.append("2027-02-27")
# 빠진 것이 없는지
want={(n,q) for n in range(1,13) for q in range(1,11)}; got=set()
for r in rows:
    m=re.fullmatch(r"(\d+)-(\d+) [~·] \d+-(\d+)",r[2])
    if m: got|={(int(m[1]),q) for q in range(int(m[2]),int(m[3])+1)}
assert want<=got,want-got
idx=open("../../../assets/index.js").read(); road=set(re.findall(r"\['(\d{4})', '",idx)); left={"2115","5644","4014","4008","1767","2112","1953"}
used=set(re.findall(r"\b\d{4}\b"," ".join(r[3] for r in rows))); assert used|left==road and not used&left,(road-used-left,used&left)
def table(rs): return '<table class="plan"><thead><tr><th>날</th><th>읽기</th><th>사이트 문제</th><th>SWEA</th></tr></thead><tbody>'+"".join("<tr>"+"".join(f"<td>{c}</td>" for c in r[:4])+"</tr>" for r in rs)+"</tbody></table>"
s=open("ms/front.html").read(); i=s.index('<section class="front"><h1>학습 계획'); j=s.index("</section>",i)
s=s[:i]+'''<section class="front"><h1>학습 계획<span>STUDY PLAN</span></h1><p style="margin-bottom:3mm">2027년 1월 1일부터 평일 하루 두 시간, 2월 26일까지 서른아홉 번이다. 첫 닷새는 짝이 되는 책 「C++ 기초 문법」을 하루 두 장씩 읽고, 그다음 이 책으로 넘어온다. 설 연휴의 평일(2월 8일 · 9일)은 쉰다. 읽기에 30~40분, 문제에 80~90분을 쓴다. 하루가 밀리면 다음 날로 미루지 말고 <b>심화 문제를 건너뛰고</b> 계획을 따라간다. 건너뛴 문제는 주말에 푼다.</p>
<div class="plan2"><div>'''+table(rows[:20])+"</div><div>"+table(rows[20:])+'''</div></div>
<p style="margin-top:3mm;font-size:8.8pt;color:var(--sub)">「문법」은 「C++ 기초 문법」 책의 장이고, C1-1은 사이트 「C++ 문법」 1장의 1번 문제이다. SWEA 칸의 수는 SWEA의 문제 번호이다. 마지막 줄은 개강 앞 연휴이며, 한 문제에 세 시간을 재고 푼다. 남은 모의 문제 일곱 개(2115 벌꿀채취 · 5644 무선 충전 · 4014 활주로 건설 · 4008 숫자 만들기 · 1767 프로세서 연결하기 · 2112 보호 필름 · 1953 탈주범 검거)는 개강 뒤 주말마다 한 문제씩, 시간을 재고 푼다.</p>'''+s[j:]
open("ms/front.html","w").write(s)
I=json.load(open("ms/info.json"))
for n in range(13):
    rs=[r for r in rows if r[4]==f"unit={n}"]; f=I[f"{n:02d}"]["foot"]
    for x in f:
        if x[1]=="공부하는 날": x[0]=str(len(rs))
        if x[1]=="계획표의 SWEA": x[0]=str(sum(len(re.findall(r"\b\d{4}\b",r[3])) for r in rs))
    print(n,[x[0] for x in f],end=" ")
json.dump(I,open("ms/info.json","w"),ensure_ascii=False,indent=1)
open("../../../assets/plan.js","w").write("/* 학습 계획표(개념서와 같은 표): [날짜, 표시, 읽기, 사이트 문제, SWEA, 대시보드 주소] */\nwindow.SW_PLAN = [\n"+",\n".join("  "+json.dumps([a,*r],ensure_ascii=False) for a,r in zip(iso,rows))+"\n];\n")
print("\n",len(rows),"줄")
