# Calculate word count
def count_words(text):

    if not text:
        return 0

    return len(text.split())


# Calculate character count
def count_characters(text):

    if not text:
        return 0

    return len(text)


# Process generated content
def process_content(text):

    if not text or not text.strip():
        return None

    word_count = count_words(text)
    character_count = count_characters(text)

    return {
        "content": text,
        "word_count": word_count,
        "character_count": character_count
    }