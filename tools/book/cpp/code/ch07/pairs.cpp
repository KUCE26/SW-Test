#include <iostream>
#include <string>
#include <tuple>
#include <utility>
using namespace std;

//[func
pair<int, int> divide(int a, int b) {
    return {a / b, a % b};          // 값 두 개를 함께 돌려준다
}
//]

int main() {
//[pair
    pair<string, int> p = {"disk", 3};
    cout << p.first << " " << p.second << "\n";  // disk 3
    p.second++;
    auto [name, cnt] = p;        // 복사해서 두 이름에 담는다
    cnt = 100;                   // p 는 그대로
    cout << name << " " << p.second << "\n";     // disk 4
    auto& [n2, c2] = p;          // 원본의 다른 이름
    c2 = 9;
    cout << p.second << "\n";    // 9
//]
//[ret
    auto [q, r] = divide(17, 5);
    cout << q << " " << r << "\n";   // 3 2
//]
//[tup
    tuple<int, int, char> t = {4, 7, 'N'};
    cout << get<0>(t) << get<2>(t) << "\n";  // 4N
    auto [row, col, dir] = t;
    cout << row + col << dir << "\n";        // 11N
//]
    return 0;
}
