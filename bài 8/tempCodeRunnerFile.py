def valid_chars(code):
    # True nếu mọi ký tự của code là chữ in hoa hoặc chữ số. Chuỗi rỗng: True.
    if code == "":
        return True
    return code[0] in LETTERS + DIGITS or valid_chars(code[1:])