#include <iostream>
#include <vector>
using namespace std;

struct Node {
    int value;
    Node* next;
    bool seen;
};

int main() {
    int n, s;
    cin >> n >> s;
    vector<Node> nodes(n + 1);  // 0번 칸은 쓰지 않아요
    for (int i = 1; i <= n; i++) {
        int to;
        cin >> nodes[i].value >> to;
        nodes[i].next = (to == 0) ? nullptr : &nodes[to];
        nodes[i].seen = false;
    }

    int cnt = 0, sum = 0;
    Node* cur = &nodes[s];
    while (cur != nullptr && !cur->seen) {  // 순서: nullptr 먼저
        cur->seen = true;
        cnt++;
        sum += cur->value;
        cur = cur->next;
    }
    cout << cnt << " " << sum << "\n";
    cout << (cur == nullptr ? "END" : "LOOP") << "\n";
    return 0;
}
