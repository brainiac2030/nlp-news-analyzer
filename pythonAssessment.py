import re

def count_specific_word(text: str, search_word: str) -> int:
    """
    Counts the number of occurrences of a specified word in the text.
    Case-insensitive and matches whole words only.
    Edge Case: Returns 0 if no matches are found.
    """
    if not text or not search_word:
        return 0
    
    
    pattern = r'\b' + re.escape(search_word) + r'\b'
    matches = re.findall(pattern, text.lower())
    return len(matches)


def identify_most_common_word(text: str) -> str:
    """
    Identifies the most common word in the text.
    Ignores punctuation and is case-insensitive.
    Edge Case: Returns None for an empty string.
    """
    if not text or not text.strip():
        return None
    
    
    words = re.findall(r'\b\w+\b', text.lower())
    if not words:
        return None
    
    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
        
    most_common_word = None
    max_count = 0
    
    for word, count in word_counts.items():
        if count > max_count:
            max_count = count
            most_common_word = word
            
    return most_common_word


def calculate_average_word_length(text: str) -> float:
    """
    Calculates the average length of words in the text, excluding punctuation.
    Edge Case: Returns 0.0 for an empty string.
    """
    if not text or not text.strip():
        return 0.0
        
    words = re.findall(r'\b\w+\b', text.lower())
    if not words:
        return 0.0
        
    total_length = sum(len(word) for word in words)
    return total_length / len(words)


def count_paragraphs(text: str) -> int:
    """
    Counts the number of paragraphs based on empty lines between blocks of text.
    Edge Case: Returns 1 for an empty string.
    """
    if not text or not text.strip():
        return 1
        
    
    normalized_text = text.replace('\r\n', '\n').replace('\r', '\n')
    
    paragraphs = re.split(r'\n\s*\n', normalized_text)
    
    valid_paragraphs = [p for p in paragraphs if p.strip()]
    
    return len(valid_paragraphs) if valid_paragraphs else 1


def count_sentences(text: str) -> int:
    """
    Counts the number of sentences based on punctuation marks (. ! ?).
    Edge Case: Returns 1 for an empty string.
    """
    if not text or not text.strip():
        return 1
        
    sentence_endings = re.findall(r'[.!?]', text)
    return len(sentence_endings)


def main():
    
    file_name = 'news_article.txt'
    try:
        with open(file_name, 'r', encoding='utf-8') as file:
            article_text = file.read()
        print(f"Successfully loaded '{file_name}'.")
    except FileNotFoundError:
        print(f"Warning: '{file_name}' not found. Please place the article in this directory.")
        print("Running analysis with an empty string for demonstration.")
        article_text = ""

    
    running = True
    while running:
        print("\n=== News Article Analysis Menu ===")
        print("1. Count Specific Word")
        print("2. Identify Most Common Word")
        print("3. Calculate Average Word Length")
        print("4. Count Paragraphs")
        print("5. Count Sentences")
        print("6. Run Complete Analysis")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            target_word = input("Enter the word to search for: ").strip()
            count = count_specific_word(article_text, target_word)
            print(f"Result: The word '{target_word}' appears {count} time(s).")
            
        elif choice == '2':
            common = identify_most_common_word(article_text)
            if common is not None:
                print(f"Result: The most common word is '{common}'.")
            else:
                print("Result: No common word found (text is empty or contains only punctuation).")
                
        elif choice == '3':
            avg_len = calculate_average_word_length(article_text)
            print(f"Result: The average word length is {avg_len:.2f} characters.")
            
        elif choice == '4':
            para_count = count_paragraphs(article_text)
            print(f"Result: The article contains {para_count} paragraph(s).")
            
        elif choice == '5':
            sent_count = count_sentences(article_text)
            print(f"Result: The article contains {sent_count} sentence(s).")
            
        elif choice == '6':
            print("\n--- Complete Analysis Results ---")
            analysis_tasks = [
                ("Word count for 'pie'", lambda: count_specific_word(article_text, "pie")),
                ("Most common word", lambda: identify_most_common_word(article_text)),
                ("Average word length", lambda: calculate_average_word_length(article_text)),
                ("Paragraph count", lambda: count_paragraphs(article_text)),
                ("Sentence count", lambda: count_sentences(article_text))
            ]
            
        
            for task_name, task_func in analysis_tasks:
                result = task_func()
                
                if isinstance(result, str):
                    print(f"{task_name}: '{result}'")
                else:
                    print(f"{task_name}: {result}")
                    
        elif choice == '7':
            print("Exiting the program. Goodbye!")
            running = False
            
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()