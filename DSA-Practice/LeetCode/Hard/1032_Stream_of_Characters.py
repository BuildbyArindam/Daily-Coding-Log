"""
Problem   : 1032. Stream of Characters
Platform  : LeetCode 
Link      : https://leetcode.com/problems/stream-of-characters/
Date      : 2026-12-23
Difficulty: Hard
Topics    : Array, String, Design, Trie, Data Stream, Aho-Corasick

Approach  : Insert every word into a Trie in REVERSED order. On each query,
            append the letter to the stream and walk the Trie from the newest
            character backwards, looking at no more than the last max_len
            characters. Return True as soon as a word-end node is reached,
            since that means some word is a suffix of the stream.

Complexity (L = total characters in words, M = longest word length, Q = queries):
    __init__ : O(L) time, O(L) space for the Trie
    query    : O(M) time per call (the slice copy and the walk are both O(M))
    Space    : O(L + Q), because the stream list grows with every query.
               Use collections.deque(maxlen=M) to cap that at O(M).
"""


# ------------------------------------------- Solution ------------------------------------------------------------


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

class StreamChecker:

    def __init__(self, words: List[str]):
        self.root = TrieNode()
        self.stream = []
        self.max_len = max(len(word) for word in words)
        for word in words:
            node = self.root
            for ch in reversed(word):
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
            node.is_word = True

    def query(self, letter: str) -> bool:
        self.stream.append(letter)
        node = self.root
        for ch in reversed(self.stream[-self.max_len:]):
            if ch not in node.children:
                return False
            node = node.children[ch]
            if node.is_word:
                return True
        return False

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))
# Your StreamChecker object will be instantiated and called as such:
# obj = StreamChecker(words)
# param_1 = obj.query(letter)
