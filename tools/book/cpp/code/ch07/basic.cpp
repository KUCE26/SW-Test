#include <iostream>
#include <string>
using namespace std;

//[def
struct Device {
    string name;   // 이름
    int speed = 0; // 기본값
};                 // 세미콜론을 잊지 않는다
//]
//[pass
void boost(Device& c) {           // 원본을 고친다
    c.speed += 10;
}

void show(const Device& c) {      // 복사 없이 읽기만
    cout << c.name << " " << c.speed << "\n";
}
//]

int main() {
//[use
    Device a = {"router", 7};      // 적은 순서대로 들어간다
    Device b;                   // name 은 "", speed 는 0
    b = a;                      // 통째로 복사
    b.name = "server";
    boost(b);
    show(a);                    // router 7
    show(b);                    // server 17
//]
    return 0;
}
