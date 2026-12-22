#include <iostream>
using namespace std;

//[def
struct Node {
    int value;
    Node* next;   // 다음 칸의 주소
};
//]

int main() {
//[walk
    Node c = {30, nullptr};     // 마지막 칸
    Node b = {20, &c};
    Node a = {10, &b};

    Node* cur = &a;             // 첫 칸에서 출발
    while (cur != nullptr) {
        cout << cur->value << " ";
        cur = cur->next;        // 다음 칸으로
    }
    cout << "\n";               // 10 20 30
//]
    return 0;
}
