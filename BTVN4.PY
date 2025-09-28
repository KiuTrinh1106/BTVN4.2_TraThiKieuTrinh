def btvn(plaintext, k):
    result = ""
    k = k % 26 

    for ch in plaintext:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            p = ord(ch) - base
            c = (p + k) % 26
            result += chr(c + base)
        else:
            result += ch 
    return result

plaintext = "Tra Thi Kieu Trinh"
k = 51
kqua = btvn(plaintext, k)
print("Plaintext :", plaintext)
print("kqua:", kqua)
