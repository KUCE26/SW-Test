#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> ids(n);
    for (int& x : ids) cin >> x;

    vector<bool> removed(10001, false);   // 번호마다 삭제 여부
    for (int i = 0; i < m; i++) {
        int id;
        cin >> id;
        removed[id] = true;
    }

    vector<int> rest;
    for (int id : ids)
        if (!removed[id]) rest.push_back(id);

    cout << rest.size() << "\n";
    if (rest.empty()) cout << "NONE";
    for (int id : rest) cout << id << " ";
    cout << "\n";
    return 0;
}
