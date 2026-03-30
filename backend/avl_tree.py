"""Árvore AVL: inserção case-insensitive sem duplicatas; SHA-1 bottom-up em pós-ordem."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass


def _word_bytes(word: str) -> bytes:
    return word.encode("utf-8")


def _word_digest(word: str) -> bytes:
    return hashlib.sha1(_word_bytes(word)).digest()


@dataclass
class AVLNode:
    word: str
    left: AVLNode | None = None
    right: AVLNode | None = None
    height: int = 1
    hash_digest: bytes | None = None


def _height(node: AVLNode | None) -> int:
    return 0 if node is None else node.height


def _balance(node: AVLNode | None) -> int:
    return 0 if node is None else _height(node.left) - _height(node.right)


def _update_height(node: AVLNode) -> None:
    node.height = 1 + max(_height(node.left), _height(node.right))


def _rotate_right(y: AVLNode) -> AVLNode:
    x = y.left
    assert x is not None
    t2 = x.right
    x.right = y
    y.left = t2
    _update_height(y)
    _update_height(x)
    return x


def _rotate_left(x: AVLNode) -> AVLNode:
    y = x.right
    assert y is not None
    t2 = y.left
    y.left = x
    x.right = t2
    _update_height(x)
    _update_height(y)
    return y


class AVLTree:
    def __init__(self) -> None:
        self.root: AVLNode | None = None

    def insert(self, word: str) -> bool:
        """Insere se não existir (comparação case-insensitive). Retorna True se inseriu."""
        self.root, inserted = _insert(self.root, word)
        return inserted

    def compute_hashes(self) -> None:
        """Preenche hash_digest em pós-ordem (filhos antes do pai)."""
        _compute_hashes(self.root)

    def root_hash_hex(self) -> str | None:
        if self.root is None or self.root.hash_digest is None:
            return None
        return self.root.hash_digest.hex()


def _rebalance(node: AVLNode) -> AVLNode:
    _update_height(node)
    bal = _balance(node)
    if bal > 1:
        assert node.left is not None
        if _balance(node.left) < 0:
            node.left = _rotate_left(node.left)
        return _rotate_right(node)
    if bal < -1:
        assert node.right is not None
        if _balance(node.right) > 0:
            node.right = _rotate_right(node.right)
        return _rotate_left(node)
    return node


def _insert(node: AVLNode | None, word: str) -> tuple[AVLNode | None, bool]:
    key = word.lower()
    if node is None:
        return AVLNode(word=word), True
    nk = node.word.lower()
    if key == nk:
        return node, False
    if key < nk:
        node.left, ins = _insert(node.left, word)
    else:
        node.right, ins = _insert(node.right, word)
    if not ins:
        return node, False
    return _rebalance(node), True


def _compute_hashes(node: AVLNode | None) -> None:
    if node is None:
        return
    _compute_hashes(node.left)
    _compute_hashes(node.right)
    w = _word_digest(node.word)
    if node.left is None and node.right is None:
        node.hash_digest = w
    elif node.left is None:
        assert node.right is not None and node.right.hash_digest is not None
        node.hash_digest = hashlib.sha1(node.right.hash_digest + w).digest()
    elif node.right is None:
        assert node.left is not None and node.left.hash_digest is not None
        node.hash_digest = hashlib.sha1(node.left.hash_digest + w).digest()
    else:
        assert node.left.hash_digest is not None and node.right.hash_digest is not None
        node.hash_digest = hashlib.sha1(
            node.left.hash_digest + node.right.hash_digest + w
        ).digest()
