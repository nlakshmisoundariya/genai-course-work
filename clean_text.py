"""clean_text.py: clean and mask a customer message before it goes to a model (Session 3 lab)

Fill in each function body. Do not change the function names: the tests call them.
Check your work from the adv-genai folder:  uv run pytest tests/test_s03.py
"""


def normalise_spaces(text):
    """Remove spaces at both ends and squeeze repeated spaces into one."""
    return " ".join(text.split())   # YOU: replace this line


def mask_pan(word):
    """A PAN looks like ABCDE1234F: 5 letters, 4 digits, 1 letter. Keep only the last 4 characters."""
    if word[-1].isalpha() and word[-5:-1].isdigit() and len(word) == 10:
        last_4 = word[-4:]
        masked_pan = "XXXXXX" + last_4
        return masked_pan
    return word   # YOU: replace this line


def mask_phone(word):
    """A phone number is exactly 10 digits. Keep only the last 4 digits."""
    if len(word) == 10 and word.isdigit():
        last_4 = word[-4:]
        masked_phone = "XXXXXX" + last_4
        return masked_phone
    return word   # YOU: replace this line


def unique_lines(lines):
    """Drop repeated lines, keeping the first of each, in the original order."""
    already_there =set()
    unique = []
    for line in lines:
        if line not in already_there:
            already_there.add(line)
            unique.append(line)
    return unique   # YOU: replace this line


def word_counts(text):
    """Count how many times each word appears, ignoring upper and lower case."""
    text = text.lower()
    words = text.split()
    count_of_each_word ={}
    for word in words:
        count_of_each_word[word] = count_of_each_word.get(word, 0) + 1
    return count_of_each_word   # YOU: replace this line


def mask_message(text):
    """Clean the spaces, then mask every PAN and phone number in the message."""
    text = normalise_spaces(text)
    words = text.split()
    for i, word in enumerate(words):
        if len(word) == 10 and word.isdigit():
            words[i] = mask_phone(word)
        elif len(word) == 10 and word[-1].isalpha() and word[-5:-1].isdigit():
            words[i] = mask_pan(word)
    return " ".join(words)   # YOU: replace this line


MESSAGES = [
    "  Hello,   I applied for a home loan   last week.  ",
    "My PAN is ABCDE1234F and my phone is 9876543210",
    "My PAN is ABCDE1234F and my phone is 9876543210",
    "Please   call me back about the loan  status",
]

if __name__ == "__main__":
    for line in unique_lines(MESSAGES):
        print(mask_message(line))
    print(word_counts("Loan status please. Home loan status"))
