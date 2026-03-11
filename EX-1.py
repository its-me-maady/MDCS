import heapq
from collections import  Counter


class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(text):
    freq_dict = Counter(text)
    priority_queue = [Node(char, freq) for char, freq in freq_dict.items()]
    heapq.heapify(priority_queue)

    while len(priority_queue) > 1:
        left = heapq.heappop(priority_queue)
        right = heapq.heappop(priority_queue)

        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(priority_queue, merged)

    return priority_queue[0]


def build_huffman_codes(node, prefix="", codes={}):
    if node is not None:
        if node.char is not None:
            codes[node.char] = prefix

        build_huffman_codes(node.left, prefix + "0", codes)
        build_huffman_codes(node.right, prefix + "1", codes)

    return codes


def encode(text, codes):
    encoded_text = ""

    for char in text:
        encoded_text += codes[char]

    return encoded_text


def decode(encoded_text, root):
    decoded_text = ""
    current_node = root

    for bit in encoded_text:
        if bit == '0':
            current_node = current_node.left
        else:
            current_node = current_node.right

        if current_node.char is not None:
            decoded_text += current_node.char
            current_node = root

    return decoded_text


def huffman_compress(text):
    root = build_huffman_tree(text)
    codes = build_huffman_codes(root)
    encoded_text = encode(text, codes)
    return encoded_text, root


def huffman_decompress(encoded_text, root):
    return decode(encoded_text, root)


# Example usage:
text = input("Enter a Text to Encode : ")

encoded_text, tree_root = huffman_compress(text)
print("Encoded text:", encoded_text)

decoded_text = huffman_decompress(encoded_text, tree_root)
print("Decoded text:", decoded_text)
