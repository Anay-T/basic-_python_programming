# Variables
a = 5  # Binary: 0101
b = 3  # Binary: 0011

print("--- BITWISE OPERATORS ---")

# 1. AND (&) -> 1 only if BOTH bits are 1
print("a & b  =", a & b)   # 0101 & 0011 = 0001 -> 1

# 2. OR (|) -> 1 if AT LEAST ONE bit is 1
print("a | b  =", a | b)   # 0101 | 0011 = 0111 -> 7

# 3. XOR (^) -> 1 if bits are DIFFERENT
print("a ^ b  =", a ^ b)   # 0101 ^ 0011 = 0110 -> 6

# 4. NOT (~) -> Inverts all bits (Formula: -(x + 1))
print("~a     =", ~a)      # -(5 + 1)           -> -6

# 5. Left Shift (<<) -> Shifts bits left (multiplies by 2^n)
print("a << 1 =", a << 2)  # 0101 shifts to 1010 -> 10

# 6. Right Shift (>>) -> Shifts bits right (divides by 2^n)
print("a >> 1 =", a >> 2)  # 0101 shifts to 0010 -> 2