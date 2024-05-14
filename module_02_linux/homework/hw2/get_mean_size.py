import sys


def get_mean_size(ls_output: str) -> float:
    sum_size = 0
    count = 0
    results = ls_output.split('\n')
    results = results[1:-1]
    for line in results:
        count += 1
        values = line.split()
        sum_size += int(values[4])
    return int(sum_size / count)


if __name__ == '__main__':
    data: str = sys.stdin.read()
    if not data:
        print('Не удается получить размер файла или дирикетория пустая')
    else:
        mean_size: float = get_mean_size(data)
        print(mean_size)
