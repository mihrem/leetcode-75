class Solution:
    def compress(self, chars: list[str]) -> int:
        length = len(chars)
        i = 0
        count = 0
        write_index = 0
        current_char = chars[0]

        while i < length:

            if chars[i] == current_char:
                count += 1
                i += 1

            else:
                chars[write_index] = current_char
                write_index += 1

                if count > 1:
                    for digit in str(count):
                        chars[write_index] = digit
                        write_index += 1

                current_char = chars[i]
                count = 0
        chars[write_index] = current_char
        write_index += 1

        if count > 1:
            for digit in str(count):
                chars[write_index] = digit
                write_index += 1

        return write_index