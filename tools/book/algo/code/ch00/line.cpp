#include <iostream>
#include <string>
using namespace std;

//[ref
void addOne(int x) { x++; }        // 값 복사: 원본 그대로
void addRef(int& x) { x++; }       // 참조: 원본이 바뀜
//]

//[struct
struct Point {
    int r, c;                      // 행, 열
};
//]

int main() {
    //[str
    string s;
    getline(cin, s);               // 공백을 포함한 한 줄
    int upper = 0;
    for (char ch : s)
        if (ch >= 'A' && ch <= 'Z') upper++;
    cout << s.size() << " " << upper << "\n";
    cout << s.substr(0, 5) << "|" << s + "!" << "\n";
    //]
    //[use
    int a = 5;
    addOne(a);
    cout << a << " ";
    addRef(a);
    cout << a << "\n";

    Point p = {2, 3};
    Point q = p;                   // 통째로 복사
    q.c = 7;
    auto sum = p.c + q.c;          // auto: 오른쪽을 보고 int
    cout << p.c << " " << q.c << " " << sum << "\n";
    //]
}
