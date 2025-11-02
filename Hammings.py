def char_to_binary(ch):
    return format(ord(ch), '08b')

def hamming_encode(data4):
    d1, d2, d3, d4 = [int(b) for b in data4]
    p1 = d1 ^ d2 ^ d4
    p2 = d1 ^ d3 ^ d4
    p4 = d2 ^ d3 ^ d4
    return f"{p1}{p2}{d1}{p4}{d2}{d3}{d4}"

text = input("Enter text: ")
with open("channel.txt", "w") as f:
    for ch in text:
        bin_ch = char_to_binary(ch)
        for i in range(0, 8, 4):
            code = hamming_encode(bin_ch[i:i+4])
            f.write(code)
print("Data written to channel.txt with Hamming code.")
