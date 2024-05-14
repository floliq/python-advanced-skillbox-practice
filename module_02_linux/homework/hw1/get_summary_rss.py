import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_FILE = os.path.join(BASE_DIR, 'output_file.txt')


def get_size_file(size: int):
    units = ['Б', 'КБ', 'МБ', 'ГБ', 'ТБ']
    for unit in units:
        if size < 1024:
            return f'{size} {unit}'
        size //= 1024


def get_summary_rss(ps_output_file_path: str) -> str:
    sum_size = 0
    with open(ps_output_file_path, 'r') as file:
        lines = file.readlines()[1:]
    for line in lines:
        columns = line.split()
        sum_size += int(columns[5])
    sum_size = get_size_file(sum_size)
    return f'Объем потребляемой памяти {sum_size}'


if __name__ == '__main__':
    path: str = OUTPUT_FILE
    summary_rss: str = get_summary_rss(path)
    print(summary_rss)
