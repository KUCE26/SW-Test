#include <stdio.h>

int main(void) {
    int n, m, q;
    int a[10][10];
    scanf("%d %d %d", &n, &m, &q);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            scanf("%d", &a[i][j]);

    while (q--) {
        char cmd;
        scanf(" %c", &cmd);  // 앞의 공백은 줄바꿈을 건너뛰어요
        int b[10][10];  // 바뀐 배열을 따로 만들어요
        int nn = n, nm = m;
        if (cmd == 'T') {
            nn = m;
            nm = n;
        }
        int x = 0, k = 0;
        if (cmd == 'R' || cmd == 'C') {
            scanf("%d %d", &x, &k);
            x--;
        }
        for (int i = 0; i < nn; i++) {
            for (int j = 0; j < nm; j++) {
                // 새 칸 (i, j)에 올 수를 옛 배열에서 가져오기
                if (cmd == 'H') b[i][j] = a[i][m - 1 - j];
                else if (cmd == 'V') b[i][j] = a[n - 1 - i][j];
                else if (cmd == 'T') b[i][j] = a[j][i];
                else if (cmd == 'R' && i == x) b[i][j] = a[i][(j - k % m + m) % m];
                else if (cmd == 'C' && j == x) b[i][j] = a[(i - k % n + n) % n][j];
                else b[i][j] = a[i][j];
            }
        }
        n = nn;
        m = nm;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                a[i][j] = b[i][j];
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (j > 0) printf(" ");
            printf("%d", a[i][j]);
        }
        printf("\n");
    }
    return 0;
}
