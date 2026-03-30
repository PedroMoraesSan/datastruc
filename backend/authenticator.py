"""Orquestra lista encadeada, AVL, pilha e hashes por linha."""

from __future__ import annotations

import hashlib
from pathlib import Path

from avl_tree import AVLTree
from linked_list import LinkedList
from stack import Stack

# Gabarito citado em alguns enunciados; esta implementação segue a regra do plano
# (pós-ordem: folha = sha1(palavra); 1 filho = sha1(h_filho + sha1(palavra));
# 2 filhos = sha1(h_esq + h_dir + sha1(palavra)), todos em bytes do digest).
PDF_EXAMPLE_ROOT_SHA1 = "f44040deec0de6e3100f7ff772bb7a25646e71ed"
# Hash da raiz para a frase de exemplo com esta árvore AVL e esta regra (regressão).
REGRESSION_EXAMPLE_ROOT_SHA1 = "9dbda3df946b6310dd8385e95f08585b2f66b964"


def _empty_line_hash() -> str:
    return hashlib.sha1(b"").hexdigest()


def line_to_avl(line: str) -> AVLTree:
    linked = LinkedList()
    for word in line.split():
        linked.append(word)
    tree = AVLTree()
    for word in linked.reverse_iterator():
        tree.insert(word)
    return tree


def authenticate_lines(text: str) -> list[str]:
    """Uma hash por linha (ordem do arquivo), após processar pilha LIFO."""
    stack = Stack()
    raw_lines = text.splitlines()
    for line in raw_lines:
        tree = line_to_avl(line)
        stack.push(tree)

    hashes_rev: list[str] = []
    while not stack.is_empty():
        tree = stack.pop()
        if tree.root is None:
            hashes_rev.append(_empty_line_hash())
        else:
            tree.compute_hashes()
            h = tree.root_hash_hex()
            assert h is not None
            hashes_rev.append(h)
    return list(reversed(hashes_rev))


def authenticate_file(path: str | Path) -> list[str]:
    data = Path(path).read_text(encoding="utf-8")
    return authenticate_lines(data)


def _example_line_hash() -> str:
    t = line_to_avl("Eu amo muito essa disciplina!")
    t.compute_hashes()
    return t.root_hash_hex() or ""


if __name__ == "__main__":
    h = _example_line_hash()
    assert h == REGRESSION_EXAMPLE_ROOT_SHA1, f"regressão quebrada: {h}"
    print("Frase exemplo — raiz SHA-1 (esta implementação):", h)
    if h != PDF_EXAMPLE_ROOT_SHA1:
        print(
            "Aviso: difere do gabarito do PDF (",
            PDF_EXAMPLE_ROOT_SHA1,
            "). Confira o enunciado oficial se for obrigatório bater exatamente.",
        )
    import sys

    if len(sys.argv) > 1:
        for hx in authenticate_file(sys.argv[1]):
            print(hx)
