import hashlib
import bitarray

class BloomFilter:
    def __init__(self, size: int, num_hashes: int):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = bitarray.bitarray(size)
        self.bit_array.setall(0)

    def _get_hashes(self, item: str):
        hashes = []
        for i in range(self.num_hashes):
            combined = f"{item}_{i}".encode('utf-8')
            digest = hashlib.sha256(combined).hexdigest()
            hash_int = int(digest, 16)
            hashes.append(hash_int % self.size)
        return hashes

    def add(self, item: str):
        for hash_val in self._get_hashes(item):
            self.bit_array[hash_val] = 1

    def check(self, item: str):
        return all(self.bit_array[hash_val] for hash_val in self._get_hashes(item))

def check_password_uniqueness(bloom: BloomFilter, passwords: list[str]) -> dict[str, str]:
    results = {}
    for password in passwords:
        if not isinstance(password, str) or not password.strip():
            results[str(password)] = "некоректне значення"
            continue

        if bloom.check(password):
            results[password] = "вже використаний"
        else:
            results[password] = "унікальний"
            bloom.add(password)
    return results

if __name__ == "__main__":
    bloom = BloomFilter(size=1000, num_hashes=3)

    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    for password, status in results.items():
        print(f"Пароль '{password}' - {status}.")