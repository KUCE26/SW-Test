#include <stdbool.h>
#include <stdio.h>

// C 에는 우선순위 큐가 없어서 배열로 힙을 직접 만들어요. heap[1] 이 맨 위예요
int heap[100005];
int size = 0;

// a 가 b 보다 먼저 나와야 하면 true
bool before(int a, int b) {
    // ① 여기에 한 줄: 작은 값이 힙의 위로 가도록, a 가 b 보다 먼저인지 돌려주세요
}

void push(int value) {
    int i = ++size;
    while (i > 1 && before(value, heap[i / 2])) {  // 부모보다 먼저면 위로
        heap[i] = heap[i / 2];
        i /= 2;
    }
    heap[i] = value;
}

void pop(void) {
    int value = heap[size--];  // 마지막 값을 맨 위에서부터 다시 내려 보내요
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
    int q;
    scanf("%d", &q);
    for (int i = 0; i < q; i++) {
        int type;
        scanf("%d", &type);
        if (type == 1) {
            int value;
            scanf("%d", &value);
            push(value);
        } else if (size == 0) {
            printf("-1\n");
        } else {
            printf("%d\n", heap[1]);
            pop();
        }
    }
    return 0;
}
