"""
Помимо того чтобы логи писать, нужно их ещё и уметь читать,
иначе мы будем как в известном анекдоте, писателями, а не читателями.

Для вас мы написали простую функцию обхода binary tree по уровням.
Также в репозитории есть файл с логами, написанными этой программой.

Напишите функцию restore_tree, которая принимает на вход путь до файла с логами
    и восстанавливать исходное BinaryTree.

Функция должна возвращать корень восстановленного дерева

def restore_tree(path_to_log_file: str) -> BinaryTreeNode:
    pass

Примечание: гарантируется, что все значения, хранящиеся в бинарном дереве уникальны
"""
import itertools
import logging
import random
import re
from collections import deque
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger("tree_walk")


@dataclass
class BinaryTreeNode:
    val: int
    left: Optional["BinaryTreeNode"] = None
    right: Optional["BinaryTreeNode"] = None

    def __repr__(self):
        return f"<BinaryTreeNode[{self.val}]>"


def walk(root: BinaryTreeNode):
    queue = deque([root])

    while queue:
        node = queue.popleft()

        logger.info(f"Visiting {node!r}")

        if node.left:
            logger.debug(
                f"{node!r} left is not empty. Adding {node.left!r} to the queue"
            )
            queue.append(node.left)

        if node.right:
            logger.debug(
                f"{node!r} right is not empty. Adding {node.right!r} to the queue"
            )
            queue.append(node.right)


counter = itertools.count(random.randint(1, 10 ** 6))


def get_tree(max_depth: int, level: int = 1) -> Optional[BinaryTreeNode]:
    if max_depth == 0:
        return None

    node_left = get_tree(max_depth - 1, level=level + 1)
    node_right = get_tree(max_depth - 1, level=level + 1)
    node = BinaryTreeNode(val=next(counter), left=node_left, right=node_right)

    return node


def restore_tree(path_to_log_file: str) -> BinaryTreeNode:
    tree = {}
    node_num = None
    node_left = None
    node_right = None
    with open(path_to_log_file, 'r') as file:
        for (index, line) in enumerate(file.readlines()):
            if index == 0:
                root_num = int(re.findall(r'\d+', line)[0])
                node_num = root_num
                root = BinaryTreeNode(val=root_num, left=None, right=None)
            elif line.startswith("INFO"):
                node_num = int(re.findall(r'\d+', line)[0])
                node_left = None
                node_right = None
                tree[node_num] = BinaryTreeNode(node_num, left=None, right=None)
            elif line.startswith("DEBUG") and "left" in line:
                node_left = int(re.findall(r'\d+', line)[1])
                tree[node_num] = BinaryTreeNode(
                    val=node_num,
                    left=BinaryTreeNode(node_left),
                    right=None
                )
            elif line.startswith("DEBUG") and "right" in line:
                node_right = int(re.findall(r'\d+', line)[1])
                if tree[node_num].left:
                    tree[node_num] = BinaryTreeNode(
                        val=node_num,
                        left=BinaryTreeNode(node_left),
                        right=BinaryTreeNode(node_right)
                    )
                else:
                    tree[node_num] = BinaryTreeNode(
                        val=node_num,
                        left=None,
                        right=BinaryTreeNode(node_right)
                    )
    for num, node in tree.items():
        print(f"узел {tree[num]}, левый потомок {tree[num].left}, правый потомок {tree[num].right}")
    return root
# TODO Решение ошибочное и немного переусложнённое, перед созданием каждой новой "ноды" надо проверять - возможно ранее
#  её уже создавали, и в последнем случае именно её надо использовать, а не создавать новую.
#  Надо последовательно читая строки лога воссоздавать бинарное дерево в памяти компьютера (то есть создать нужное
#  количество узлов - объектов класса BinaryTreeNode, связанных друг с другом соответствующим образом). Возможно
#  понадобится освежить в памяти или ознакомиться с теорией бинарных деревьев - очень много материала на эту тему есть
#  в сети. Также для решения удобно использовать тот факт что все ноды имею уникальные значения (атрибут val) -
#  создайте словарь с ключом val и значением - самим объектом ноды  - это значительно упростит решение.
# TODO Подсказка: достаточно цикла и одного условного оператора из трех веток: if..elif..elif. В теле цикла первым делом
#  парсим строку и находим все числа, далее, условным оператором проверяем:
#  - если текущая строка содержит INFO и нода с первым числом из строки ранее ещё не создавалась, то добавляем в tree
#  новую ноду
#  - иначе если в строке есть подстрока left, то создаем новую ноду для второго числа из строки, добавляем её в tree
#  и  атрибуту left объекта ноды со значением первого числа из текущей строки присваиваем созданную ноду
#  - иначе если в строке находится подстрока right, то всё аналогично предыдущему пункту


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(levelname)s:%(message)s",
        filename="walk_log_4.txt",
    )

    # root = get_tree(7)
    # walk(root)
    print(restore_tree('walk_log_3.txt'))
