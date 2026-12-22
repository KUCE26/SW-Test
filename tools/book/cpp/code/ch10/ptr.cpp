#include <iostream>
#include <string>
using namespace std;

struct Item {
    string name;
    int count;
};

int main() {
//[basic
    int x = 5;
    int* p = &x;                 // p 는 x 의 주소를 담는다
    *p = 9;                      // p 가 가리키는 칸에 쓴다
    cout << x << " " << *p << "\n";   // 9 9
    int y = 1;
    p = &y;                      // 가리키는 대상을 바꿀 수 있다
    *p += 10;
    cout << x << " " << y << "\n";    // 9 11
//]
//[arrow
    Item a = {"gear", 3};
    Item* q = &a;
    q->count++;                  // (*q).count++ 와 같다
    cout << q->name << " " << a.count << "\n";  // gear 4
//]
//[null
    int* none = nullptr;         // 아무것도 가리키지 않는다
    if (none == nullptr) cout << "empty\n";
//]
    return 0;
}
