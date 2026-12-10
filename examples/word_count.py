"""Count words read from standard input."""
import sys
from collections import Counter


def main():
    counts = Counter(sys.stdin.read().lower().split())
    for word, count in counts.most_common():
        print(f'{word}: {count}')


if __name__ == '__main__':
    main()
