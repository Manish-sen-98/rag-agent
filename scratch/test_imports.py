try:
    from langchain_classic.chains import RetrievalQA

    print("langchain_classic found")
except ImportError as e:
    print(f"Error: {e}")

try:
    # pyrefly: ignore [missing-import]
    import langchain.chains

    print("langchain.chains found")
except ImportError as e:
    print(f"Error: {e}")
