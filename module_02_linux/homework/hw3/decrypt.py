import sys


def decrypt(encryption: str) -> str:
    result = []
    for letter in encryption:
        result.append(letter)
        if len(result) > 2 and (result[-1], result[-2]) == ('.', '.'):
            result.pop()
            result.pop()
            if result:
                result.pop()
    word = ''.join(letter for letter in result if letter != '.')
    if not word:
        return '<пустая строка>'
    return word


if __name__ == '__main__':
    data: str = sys.stdin.read()
    decryption: str = decrypt(data)
    print(decryption)
