# //Task 1
# Deep inside an ancient library, Mira discovers a mysterious enchanted scroll. The scroll is filled with odd sequences—clusters of repeating letters, numbers scattered throughout, and fragments hidden within magical brackets.
# Legend says the scroll reveals its true meaning only after applying a sequence of transformations:
# Unveil hidden fragments: Any text inside parentheses is magically reversed.
# Condense repeating symbols: Consecutive repeating characters are compressed into a single character followed by their count.
# Translate numeric runes: Digits are converted into their corresponding English words.
# Mira has started building a class called ScrollDecoder to decipher the scroll.

# Sample Input:
# xy(ab)z111

# Expected Output (following the described rules):
# xybazonethree

# Original class-based solution (commented out):
# class ScrollDecoder:
#     DIGIT_WORDS = {
#         '0': 'zero',
#         '1': 'one',
#         '2': 'two',
#         '3': 'three',
#         '4': 'four',
#         '5': 'five',
#         '6': 'six',
#         '7': 'seven',
#         '8': 'eight',
#         '9': 'nine'
#     }
#
#     def reverse_parentheses(self, text: str) -> str:
#         stack = []
#         for ch in text:
#             if ch == ')':
#                 segment = []
#                 while stack and stack[-1] != '(':
#                     segment.append(stack.pop())
#                 if stack and stack[-1] == '(':
#                     stack.pop()
#                 stack.extend(segment)
#             else:
#                 stack.append(ch)
#         return ''.join(stack)
#
#     def compress_repeating_symbols(self, text: str) -> str:
#         if not text:
#             return text
#
#         result = []
#         current_char = text[0]
#         count = 1
#
#         for ch in text[1:]:
#             if ch == current_char:
#                 count += 1
#             else:
#                 result.append(current_char)
#                 if count > 1:
#                     result.append(str(count))
#                 current_char = ch
#                 count = 1
#
#         result.append(current_char)
#         if count > 1:
#             result.append(str(count))
#
#         return ''.join(result)
#
#     def translate_digits(self, text: str) -> str:
#         return ''.join(self.DIGIT_WORDS[ch] if ch.isdigit() else ch for ch in text)
#
#     def decode(self, scroll: str) -> str:
#         step1 = self.reverse_parentheses(scroll)
#         step2 = self.compress_repeating_symbols(step1)
#         return self.translate_digits(step2)
#
#
# if __name__ == '__main__':
#     decoder = ScrollDecoder()
#     sample_input = 'xy(ab)z111'
#     decoded = decoder.decode(sample_input)
#     print('Input:', sample_input)
#     print('Decoded output:', decoded)



# DIGIT_WORDS = {
#     '0': 'zero', '1': 'one', '2': 'two',
#     '3': 'three', '4': 'four', '5': 'five',
#     '6': 'six', '7': 'seven', '8': 'eight',
#     '9': 'nine'
# }


# def decode_scroll(scroll: str) -> str:
#     # Step 1: reverse text inside parentheses
#     while '(' in scroll and ')' in scroll:
#         start = scroll.rfind('(')
#         end = scroll.find(')', start)
#         scroll = scroll[:start] + scroll[start+1:end][::-1] + scroll[end+1:]

#     # Step 2: compress repeated characters
#     compressed = []
#     count = 1
#     for i in range(1, len(scroll)):
#         if scroll[i] == scroll[i - 1]:
#             count += 1
#         else:
#             compressed.append(scroll[i - 1])
#             if count > 1:
#                 compressed.append(str(count))
#             count = 1

#     if scroll:
#         compressed.append(scroll[-1])
#         if count > 1:
#             compressed.append(str(count))

#     compressed_text = ''.join(compressed)

#     # Step 3: translate digits to words
#     return ''.join(DIGIT_WORDS[ch] if ch.isdigit() else ch for ch in compressed_text)


# # 🔥 Exam input handling
# if __name__ == '__main__':
#     t = int(input())   # number of test cases

#     for _ in range(t):
#         s = input().strip()
#         print(decode_scroll(s))

DIGIT_WORDS = {
    '0': 'zero',
    '1': 'one',
    '2': 'two',
    '3': 'three',
    '4': 'four',
    '5': 'five',
    '6': 'six',
    '7': 'seven',
    '8': 'eight',
    '9': 'nine'
}


def decode_scroll(scroll: str) -> str:
    # Step 1: reverse text inside parentheses
    while '(' in scroll and ')' in scroll:
        start = scroll.rfind('(')
        end = scroll.find(')', start)
        scroll = scroll[:start] + scroll[start+1:end][::-1] + scroll[end+1:]

    # Step 2: compress repeated characters
    compressed = []
    count = 1
    for i in range(1, len(scroll)):
        if scroll[i] == scroll[i - 1]:
            count += 1
        else:
            compressed.append(scroll[i - 1])
            if count > 1:
                compressed.append(str(count))
            count = 1
    if scroll:
        compressed.append(scroll[-1])
        if count > 1:
            compressed.append(str(count))

    compressed_text = ''.join(compressed)

    # Step 3: translate digits to words
    return ''.join(DIGIT_WORDS[ch] if ch.isdigit() else ch for ch in compressed_text)


if __name__ == '__main__':
    sample_input = 'xy(abc(rt))z111'
    decoded = decode_scroll(sample_input)
    print('Input:', sample_input)
    print('Decoded output:', decoded)







    
    
       