text = "AAAABBCDEABCDABCAAABCDEEEEEECBBBBBBDDAAE"

keys = []
index = 0

def get_new_substring(text, start):
    n = 1
    while start + n <= len(text):
        sub = text[start:start+n]
        if sub not in keys:
            return sub, start + n
        n += 1
    return None, len(text)

while index < len(text):
    sub, next_index = get_new_substring(text, index)
    if sub:
        keys.append(sub)
        index = next_index
    else:
        break

print(keys)
