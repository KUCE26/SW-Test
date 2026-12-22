#include <stdbool.h>
#include <stdio.h>

int h, w, k;
int board[5][5];  // 1이면 기둥 또는 이미 타일이 놓인 칸
long long answer = 0;

// 첫 칸(읽는 순서로 가장 앞) 말고 더 덮는 칸들: 막대 2가지, ㄱ자 4가지
int cnt[6] = {1, 1, 2, 2, 2, 2};
int dr[6][2] = {{0, 0}, {1, 0}, {0, 1}, {0, 1}, {1, 1}, {1, 1}};
int dc[6][2] = {{1, 0}, {0, 0}, {1, 0}, {1, 1}, {0, 1}, {0, -1}};

bool isEmpty(int r, int c) {
    return r >= 0 && r < h && c >= 0 && c < w && board[r][c] == 0;
}

void solve(int pos, int single) {
    while (pos < h * w && board[pos / w][pos % w] == 1) pos++;
    if (pos == h * w) {
        answer++;
        return;
    }
    int r = pos / w;
    int c = pos % w;
    board[r][c] = 1;
    if (single < k) solve(pos + 1, single + 1);  // 한 칸 타일
    for (int s = 0; s < 6; s++) {
        bool ok = true;
        for (int i = 0; i < cnt[s]; i++) {
            if (!isEmpty(r + dr[s][i], c + dc[s][i])) ok = false;
        }
        if (!ok) continue;
        for (int i = 0; i < cnt[s]; i++) board[r + dr[s][i]][c + dc[s][i]] = 1;
        solve(pos + 1, single);
        for (int i = 0; i < cnt[s]; i++) board[r + dr[s][i]][c + dc[s][i]] = 0;
    }
    board[r][c] = 0;
}

int main(void) {
    scanf("%d %d %d", &h, &w, &k);
    for (int i = 0; i < h; i++) {
        for (int j = 0; j < w; j++) scanf("%d", &board[i][j]);
    }
    solve(0, 0);
    printf("%lld\n", answer);
    return 0;
}
