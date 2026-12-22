leftChild = [0] * 101
rightChild = [0] * 101


def preorder(node):
    if node == 0:
        return
    print(node, end=" ")  # 자신 먼저
    preorder(leftChild[node])
    preorder(rightChild[node])


def inorder(node):
    if node == 0:
        return
    inorder(leftChild[node])
    print(node, end=" ")
    inorder(rightChild[node])


def postorder(node):
    if node == 0:
        return
    postorder(leftChild[node])
    postorder(rightChild[node])
    print(node, end=" ")  # 자신은 마지막


n = int(input())
for i in range(1, n + 1):
    leftChild[i], rightChild[i] = map(int, input().split())
preorder(1)
print()
inorder(1)
print()
postorder(1)
print()
