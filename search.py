import math
from indexer import tokenize

def binary_search(sorted_words, target):
    low, high = 0, len(sorted_words) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_words[mid] == target:
            return mid
        elif sorted_words[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
 
class SearchEngine:
    def __init__(self, indexer):
        self.indexer = indexer
        self.sorted_words = sorted(indexer.inverted_index.keys())

    def search(self, query, top_n=5):
        query_words = tokenize(query)
        if not query_words:
            return []
        total_docs = len(self.indexer.doc_word_count)
        score_map = {}
        for word in query_words:
            if binary_search(self.sorted_words, word) == -1:
                continue
            doc_freq = self.indexer.inverted_index[word]
            idf = math.log(total_docs / len(doc_freq))
            for doc_name, count in doc_freq.items():
                total_words = self.indexer.doc_word_count[doc_name]
                tf = count / total_words
                score_map[doc_name] = score_map.get(doc_name, 0) + tf * idf
        ranked = sorted(score_map.items(), key=lambda x: x[1], reverse=True)
        return ranked[:top_n]

    def autocomplete(self, prefix):
        return self.indexer.trie.get_suggestions(prefix.lower())