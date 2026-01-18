import re


def extract_yt_term(command):
    pattern = r"play\s+(.+?)\s*(?:on\s+youtube|youtube|on\s+yt|yt)$"
    match = re.search(pattern, command, re.IGNORECASE)
    return match.group(1) if match else None

    # if match:
    #     result = match.group(1).strip()
    #     print(f"[DEBUG] Matched pattern1: {result}")
    #     return result

def remove_words(input_string, words_to_remove):
    # Split the input string into words
    words = input_string.split()

    # Remove unwanted words
    filtered_words = [word for word in words if word.lower() not in words_to_remove]

    # Join the remaining words back into a string
    result_string = ' '.join(filtered_words)

    return result_string

