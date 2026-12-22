#include <stdbool.h>
#include <stdio.h>

int dx[4] = {1, -1, 0, 0};
int dy[4] = {0, 0, 1, -1};

// C 에는 우선순위 큐가 없어서 배열로 힙을 직접 만들어요. 작은 값이 맨 위 heap[1] 이에요
struct Item {
    int d;
    int cell;
};

struct Item heap[40005];
int size = 0;

// (d, cell) 순서로 x 가 y 보다 작은지
bool before(struct Item x, struct Item y) {
    if (x.d != y.d) return x.d < y.d;
    return x.cell < y.cell;
}

void push(int d, int cell) {
    struct Item value = {d, cell};
    int i = ++size;
    while (i > 1 && before(value, heap[i / 2])) {  // 부모보다 작으면 위로
        heap[i] = heap[i / 2];
        i /= 2;
    }
    heap[i] = value;
}

void pop(void) {
    struct Item value = heap[size--];  // 마지막 값을 맨 위에서부터 다시 내려 보내요
    int i = 1;
    while (i * 2 <= size) {
        int child = i * 2;
        if (child < size && before(heap[child + 1], heap[child])) child++;
        if (!before(heap[child], value)) break;
        heap[i] = heap[child];
        i = child;
    }
    heap[i] = value;
}

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    int height[100][100];
    int cost[100][100];
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &height[i][j]);
            cost[i][j] = -1;
        }
    }
    cost[0][0] = 0;
    push(0, 0); // (비용, 칸 번호)
    while (size > 0) {
        int d = heap[1].d;
        int x = heap[1].cell / m;
        int y = heap[1].cell % m;
        pop();
        if (d > cost[x][y]) continue;
        for (int dir = 0; dir < 4; dir++) {
            int nx = x + dx[dir];
            int ny = y + dy[dir];
            if (nx < 0 || nx >= n || ny < 0 || ny >= m) continue;
            int step = 1;
            if (height[nx][ny] > height[x][y]) step += height[nx][ny] - height[x][y]; // 오르막
            if (cost[nx][ny] == -1 || d + step < cost[nx][ny]) {
                cost[nx][ny] = d + step;
                push(d + step, nx * m + ny);
            }
        }
    }
    printf("%d\n", cost[n - 1][m - 1]);
    return 0;
}
