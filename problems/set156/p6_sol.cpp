#include <iostream>
#include <string>
#include <vector>
using namespace std;

// 문자열 line 에서 word 가 시작하는 자리의 수
int countIn(const string& line, const string& word) {
    int cnt = 0;
    size_t p = line.find(word);
    while (p != string::npos) {
        cnt++;
        p = line.find(word, p + 1);  // 한 칸 뒤부터 다시
    }
    return cnt;
}

int main() {
    int n, m;
    cin >> n >> m;
    vector<string> g(n);
    for (int r = 0; r < n; r++) cin >> g[r];
    string word;
    cin >> word;

    int row = 0, col = 0;
    for (int r = 0; r < n; r++) row += countIn(g[r], word);
    for (int c = 0; c < m; c++) {
        string line;
        for (int r = 0; r < n; r++) line += g[r][c];  // 세로줄
        col += countIn(line, word);
    }
    cout << row << " " << col << "\n";
    return 0;
}
