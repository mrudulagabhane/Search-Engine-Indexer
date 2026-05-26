from indexer import Indexer
from search import SearchEngine

def main():
    indexer = Indexer()
    indexer.index_folder("documents")
    engine = SearchEngine(indexer)

    while True:
        print("\n1. Search")
        print("2. Autocomplete")
        print("3. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            query = input("Enter keyword: ")
            results = engine.search(query)
            if not results:
                print("No results found.")
            else:
                for i, (doc, score) in enumerate(results, 1):
                    print(f"{i}. {doc} - Score: {round(score,4)}")

        elif choice == "2":
            prefix = input("Enter prefix: ")
            suggestions = engine.autocomplete(prefix)
            print("Suggestions:", suggestions)

        elif choice == "3":
            print("Bye!")
            break

if __name__ == "__main__":
    main()