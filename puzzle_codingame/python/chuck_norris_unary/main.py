import sys
import math

def convert_ascii_to_binary(asci_chain : str):
    return ''.join(bin(ord(char))[2:].zfill(7) for char in asci_chain)

def split_binary(binary_value : str):
    actual = binary_value[0]
    chain = ""
    split_binary = []
    for i in binary_value:
        if i != actual:
            split_binary.append(chain)
            chain = ""
            actual = i
        chain += i
    split_binary.append(chain)
    return split_binary

def encode_ascii_binary(binary_value : str, callback):
    split_binary = callback(binary_value)
    final_chain = ""
    for i in split_binary:
        if i[0] == '0':
            first_block = "00"
            second_block = len(i)*"0"
            final_chain += first_block + " " + second_block + " "
            print(f"first_block ->{first_block}", file=sys.stderr, flush=True)
            print(f"second_block -> {second_block}", file=sys.stderr, flush=True)
        else:
            first_block = "0"
            second_block = len(i)*"0"
            final_chain += first_block + " " + second_block + " "
            print(f"first_block 1 ->{first_block}", file=sys.stderr, flush=True)
            print(f"second_block 1 -> {second_block}", file=sys.stderr, flush=True)
    return final_chain




message = input()
binary_value = convert_ascii_to_binary(message)
list_split = split_binary(binary_value)
encod_message = encode_ascii_binary(binary_value, split_binary)
print(f"message {message}", file=sys.stderr, flush=True)
print(f"valeur convert to binay {binary_value}", file=sys.stderr, flush=True)
print(f"list split {list_split}", file=sys.stderr, flush=True)
print(f"encode message {encod_message}", file=sys.stderr, flush=True)


# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)

print(encod_message[:-1])

