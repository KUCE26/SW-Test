#include <iostream>
#include <vector>
using namespace std;

int main() {
    //[basic
    vector<int> v;               // 빈 vector
    v.push_back(10);             // 뒤에 붙인다
    v.push_back(20);
    v.push_back(30);
    cout << v.size() << " " << v[0] << " " << v.back() << "\n";
    v.pop_back();                // 뒤에서 하나 뺀다
    cout << v.size() << " " << v.back() << "\n";
    //]
    //[make
    vector<int> a(4);            // 0 이 네 칸
    vector<int> b(3, 7);         // 7 이 세 칸
    vector<int> c = {5, 2, 8};   // 값을 적어 만든다
    a.resize(6);                 // 늘어난 칸은 0
    for (int x : a) cout << x << " ";
    cout << "/ ";
    for (int x : b) cout << x << " ";
    cout << "/ " << c.size() << " " << c.empty() << "\n";
    //]
    return 0;
}
