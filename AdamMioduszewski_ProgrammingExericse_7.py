import re

def get_sentences(paragraph):
    """
    Uses a look-ahead regular expression to split a paragraph
    into individual sentences.
    """
    sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9])', paragraph)
    return sentences


def display_sentences(sentences):
    """
    Displays each sentence and the total sentence count.
    """
    print("\nIndividual Sentences:")
    
    for count, sentence in enumerate(sentences, start=1):
        print(f"{count}. {sentence.strip()}")

    print(f"\nTotal number of sentences: {len(sentences)}")


def main():
    """
    Main function to start the program
    """
    paragraph = input("Enter a paragraph:\n")

    sentences = get_sentences(paragraph)

    display_sentences(sentences)


main()
