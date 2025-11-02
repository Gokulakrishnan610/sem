def hamming_decode(code7):
    b = [int(bit) for bit in code7]
    p1 = b[0] ^ b[2] ^ b[4] ^ b[6]
    p2 = b[1] ^ b[2] ^ b[5] ^ b[6]
    p4 = b[3] ^ b[4] ^ b[5] ^ b[6]
    error_pos = p1 + (p2 * 2) + (p4 * 4)
    if error_pos != 0:
        print(f"Error detected at position {error_pos}")
        b[error_pos - 1] ^= 1
    d1, d2, d3, d4 = b[2], b[4], b[5], b[6]
    return f"{d1}{d2}{d3}{d4}"

binary_result = ""
with open("channel.txt", "r") as f:
    code = f.read()
    for i in range(0, len(code), 7):
        binary_result += hamming_decode(code[i:i+7])

text = ""
for i in range(0, len(binary_result), 8):
    byte = binary_result[i:i+8]
    text += chr(int(byte, 2))
print("Receiver text after error correction:", text)





# 📚 Algorithm
# 🔹 Sender Side Algorithm

# Start the program.

# Input a text message from the user.

# Convert the text into binary form (8-bit ASCII).

# Divide the binary data into 4-bit blocks.

# Apply Hamming code on each 4-bit block to generate a 7-bit code by adding redundant bits.

# Store the encoded bits into a file named “channel.txt” (simulating data transmission).

# Stop the sender program.

# 🔹 Receiver Side Algorithm

# Start the receiver program.

# Read the encoded bits from “channel.txt”.

# Apply Hamming decoding to detect and correct errors in the binary data.

# If error is found, display the error bit position and correct it.

# If no error, reconstruct the original data bits.

# Convert the corrected binary data back to ASCII characters.

# Display the final output message at the receiver side.

# Stop the receiver program.