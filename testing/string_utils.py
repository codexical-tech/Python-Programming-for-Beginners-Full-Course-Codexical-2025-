def to_upper(text):
    return text.upper()

def to_lower(text):
    return text.lower()

def get_length(text):
    return len(text)

def reverse_string(text):
    return text[::-1]

def check_is_upper(text):
    return text.isupper()

def capitalize_words(text):
    return " ".join(word.capitalize() for word in text.split())
