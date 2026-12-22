#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int n, k;
vector<int> chosen;

void print(const vector<int>& v) {
    for (int x : v) cout << x;
    cout << " ";
}

//[bits
void byBits() {
    for (int mask = 0; mask < (1 << n); mask++) {
        if (__builtin_popcount(mask) != k) continue;   // 비트 수
        vector<int> v;
        for (int i = 0; i < n; i++)
            if (mask & (1 << i)) v.push_back(i);
        print(v);
    }
}
//]

//[flag
void byFlags() {
    vector<int> use(n, 0);
    for (int i = n - k; i < n; i++) use[i] = 1;    // 0…0 1…1
    do {
        vector<int> v;
        for (int i = 0; i < n; i++)
            if (use[i]) v.push_back(i);
        print(v);
    } while (next_permutation(use.begin(), use.end()));
}
//]

//[rec
void byRec(int start) {
    if ((int)chosen.size() == k) {      // k개를 다 골랐다
        print(chosen);
        return;
    }
    for (int i = start; i < n; i++) {
        chosen.push_back(i);            // 고르고
        byRec(i + 1);                   // i 뒤에서 마저 고르고
        chosen.pop_back();              // 되돌린다
    }
}
//]

int main() {
    cin >> n >> k;
    byBits(); cout << "\n";
    byFlags(); cout << "\n";
    byRec(0); cout << "\n";
}
