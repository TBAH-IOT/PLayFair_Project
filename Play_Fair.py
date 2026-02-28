import re

class PlayfairCipher:
    def __init__(self, keyword):
        self.matrix = self._create_matrix(keyword)

    def _create_matrix(self, keyword):
        # Chuẩn hóa keyword: viết hoa, thay J bằng I, loại bỏ ký tự không phải chữ cái
        keyword = keyword.upper().replace('J', 'I')
        keyword = re.sub(r'[^A-Z]', '', keyword)
        
        # Tạo danh sách các chữ cái duy nhất từ keyword và bảng chữ cái
        alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ" # Không có J
        seen = set()
        matrix_chars = []
        
        for char in keyword + alphabet:
            if char not in seen:
                seen.add(char)
                matrix_chars.append(char)
        
        # Chuyển thành ma trận 5x5
        return [matrix_chars[i:i+5] for i in range(0, 25, 5)]

    def _find_position(self, char):
        for r in range(5):
            for c in range(5):
                if self.matrix[r][c] == char:
                    return r, c
        return None

    def _prepare_text(self, text):
        text = text.upper().replace('J', 'I')
        text = re.sub(r'[^A-Z]', '', text)
        
        prepared = ""
        i = 0
        while i < len(text):
            char1 = text[i]
            prepared += char1
            if i + 1 < len(text):
                char2 = text[i+1]
                if char1 == char2:
                    prepared += 'X' # Thêm ký tự đệm nếu 2 chữ cái giống nhau trong 1 cặp
                else:
                    prepared += char2
                    i += 1
            else:
                prepared += 'X' # Thêm X nếu lẻ ký tự
            i += 1
        return prepared

    def encrypt(self, plaintext):
        prepared_text = self._prepare_text(plaintext)
        ciphertext = ""
        
        for i in range(0, len(prepared_text), 2):
            char1, char2 = prepared_text[i], prepared_text[i+1]
            r1, c1 = self._find_position(char1)
            r2, c2 = self._find_position(char2)
            
            if r1 == r2: # Cùng hàng
                ciphertext += self.matrix[r1][(c1 + 1) % 5]
                ciphertext += self.matrix[r2][(c2 + 1) % 5]
            elif c1 == c2: # Cùng cột
                ciphertext += self.matrix[(r1 + 1) % 5][c1]
                ciphertext += self.matrix[(r2 + 1) % 5][c2]
            else: # Hình chữ nhật
                ciphertext += self.matrix[r1][c2]
                ciphertext += self.matrix[r2][c1]
        
        return ciphertext

    def display_matrix(self):
        print("Ma trận khóa 5x5:")
        for row in self.matrix:
            print(" ".join(row))
        print("-" * 20)

# --- Thực thi Testcases ---

print("=== TESTCASE 1 (Slide 18) ===")
kw1 = "dtvtdhbkhn"
plain1 = "Mon ly thuyet mat ma ky mua thu"
cipher1 = PlayfairCipher(kw1)
cipher1.display_matrix()
result1 = cipher1.encrypt(plain1)
print(f"Bản rõ: {plain1}")
print(f"Bản mã: {result1}\n")

print("=== TESTCASE 2 (Slide 19) ===")
# Keyword dài hơn nhưng logic vẫn vậy: lấy ký tự duy nhất
kw2 = "NHUNGIOTDHBKHN"
# Bản rõ lấy từ chuỗi bạn cần mã hóa (ví dụ này tôi sẽ giả định bạn muốn 
# kiểm tra lại chuỗi kết quả trên slide hoặc mã hóa một câu tương tự)
plain2 = "MON LY THUYET MAT MA KY MUA THU" 
cipher2 = PlayfairCipher(kw2)
cipher2.display_matrix()
result2 = cipher2.encrypt(plain2)
print(f"Bản mã tạo ra: {result2}")