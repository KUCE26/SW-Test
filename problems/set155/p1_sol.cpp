#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> box;
    int x;
    while (cin >> x && x != 0) {
        box.push_back(x);          // 뒤에 넣기
    }
    cout << box.size() << "\n";
    while (!box.empty()) {
        cout << box.back() << " "; // 맨 뒤 보기
        box.pop_back();            // 꺼내기
    }
    cout << "\n";
    return 0;
}
