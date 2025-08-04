import timeit
import matplotlib.pyplot as plt
from functools import lru_cache

class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.left = None
        self.right = None


class SplayTree:
    def __init__(self):
        self.root = None

    def _splay(self, root, key):
        if not root or root.key == key:
            return root

        if key < root.key:
            if not root.left:
                return root
            if key < root.left.key:
                root.left.left = self._splay(root.left.left, key)
                root = self._rotate_right(root)
            elif key > root.left.key:
                root.left.right = self._splay(root.left.right, key)
                if root.left.right:
                    root.left = self._rotate_left(root.left)
            return self._rotate_right(root) if root.left else root
        else:
            if not root.right:
                return root
            if key > root.right.key:
                root.right.right = self._splay(root.right.right, key)
                root = self._rotate_left(root)
            elif key < root.right.key:
                root.right.left = self._splay(root.right.left, key)
                if root.right.left:
                    root.right = self._rotate_right(root.right)
            return self._rotate_left(root) if root.right else root

    def _rotate_right(self, x):
        y = x.left
        x.left = y.right
        y.right = x
        return y

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        return y

    def insert(self, key, val):
        if not self.root:
            self.root = Node(key, val)
            return
        self.root = self._splay(self.root, key)
        if self.root.key == key:
            return
        node = Node(key, val)
        if key < self.root.key:
            node.right = self.root
            node.left = self.root.left
            self.root.left = None
        else:
            node.left = self.root
            node.right = self.root.right
            self.root.right = None
        self.root = node

    def get(self, key):
        self.root = self._splay(self.root, key)
        if self.root and self.root.key == key:
            return self.root.val
        return None

@lru_cache(maxsize=None)
def fibonacci_lru(n):
    if n < 2:
        return n
    return fibonacci_lru(n - 1) + fibonacci_lru(n - 2)

def fibonacci_splay(n, tree):
    cached = tree.get(n)
    if cached is not None:
        return cached
    if n < 2:
        tree.insert(n, n)
        return n
    result = fibonacci_splay(n - 1, tree) + fibonacci_splay(n - 2, tree)
    tree.insert(n, result)
    return result

def measure_time(func, *args, repeat=3):
    return timeit.timeit(lambda: func(*args), number=repeat) / repeat


def main():
    values_n = list(range(0, 1000, 50))
    lru_times = []
    splay_times = []

    for n in values_n:
        fibonacci_lru.cache_clear()
        tree = SplayTree()

        time_lru = measure_time(fibonacci_lru, n)
        time_splay = measure_time(lambda: fibonacci_splay(n, tree))

        lru_times.append(time_lru)
        splay_times.append(time_splay)
    
    plt.figure(figsize=(10, 6))
    plt.plot(values_n, lru_times, marker='o', label="LRU Cache")
    plt.plot(values_n, splay_times, marker='x', label="Splay Tree")
    plt.xlabel("Число Фібоначчі (n)")
    plt.ylabel("Середній час виконання (секунди)")
    plt.title("Порівняння часу виконання для LRU Cache та Splay Tree")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    print(f"{'n':<10}{'LRU Cache Time (s)':<25}{'Splay Tree Time (s)':<25}")
    print("-" * 60)
    for n, t1, t2 in zip(values_n, lru_times, splay_times):
        print(f"{n:<10}{t1:<25.8f}{t2:<25.8f}")


if __name__ == "__main__":
    main()
