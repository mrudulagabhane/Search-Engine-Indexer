import os
import re
from trie import Trie

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "to", "of", "in", "for", "on", "with", "at",
    "and", "or", "but", "not", "it", "its", "this"
}

def tokenize(text):
    text = text.lower()
    words = re.findall(r'[a-z]+', text)
    words = [w for w in words if w not in STOP_WORDS and len(w) > 2]
    return words
class Indexer:
    def __init__(self):
        self.inverted_index = {}
        self.trie = Trie()
        self.doc_word_count = {}
        self.doc_contents = {}

    def index_document(self, doc_name, text):
        self.doc_contents[doc_name] = text
        words = tokenize(text)
        self.doc_word_count[doc_name] = len(words)
        for word in words:
            if word not in self.inverted_index:
                self.inverted_index[word] = {}
            if doc_name not in self.inverted_index[word]:
                self.inverted_index[word][doc_name] = 0
            self.inverted_index[word][doc_name] += 1
            if not self.trie.search(word):
                self.trie.insert(word)

    def index_folder(self, folder_path):
        for filename in sorted(os.listdir(folder_path)):
            if filename.endswith(".txt"):
                filepath = os.path.join(folder_path, filename)
                with open(filepath, "r") as f:
                    text = f.read()
                self.index_document(filename, text)
                print("Indexed:", filename)