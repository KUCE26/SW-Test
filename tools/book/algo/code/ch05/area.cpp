#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

int n, m;
string grid[50];
bool seen[50][50];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

//[dfs
int dfs(int r, int c) {        // (r, c)에서 새로 본 칸 수
    seen[r][c] = true;
    int size = 1;              // 자기 칸
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (grid[nr][nc] != '#' || seen[nr][nc]) continue;
        size += dfs(nr, nc);
    }
    return size;
}
//]

int main() {
    cin >> n >> m;
    for (int r = 0; r < n; r++) cin >> grid[r];
    //[all
    vector<int> sizes;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++)
            if (grid[r][c] == '#' && !seen[r][c])
                sizes.push_back(dfs(r, c));
    sort(sizes.begin(), sizes.end());
    cout << sizes.size() << "\n";
    for (int s : sizes) cout << s << " ";
    cout << "\n";
    //]
}
