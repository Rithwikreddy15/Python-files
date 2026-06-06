DIGIT_WORDS = {
    '0': 'zero', '1': 'one', '2': 'two',
    '3': 'three', '4': 'four', '5': 'five',
    '6': 'six', '7': 'seven', '8': 'eight',
    '9': 'nine'
}

def reverse_parentheses(s):
    while '(' in s:
        start = s.rfind('(')
        end = s.find(')', start)
        s = s[:start] + s[start+1:end][::-1] + s[end+1:]
    return s



def compress_string(s):
    if not s:
        return ""

    result = []
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            result.append(s[i-1] + (str(count) if count > 1 else ''))
            count = 1

    result.append(s[-1] + (str(count) if count > 1 else ''))
    return ''.join(result)


def digits_to_words(s):
    return ''.join(DIGIT_WORDS[c] if c.isdigit() else c for c in s)


def decode_scroll(s):
    s = reverse_parentheses(s)
    s = compress_string(s)
    s = digits_to_words(s)
    return s


if __name__ == '__main__':
    sample_input = "xy(abc(xy))z111"

    print("Input :", sample_input)
    print("Output:", decode_scroll(sample_input))
    


# DIGIT_WORDS = {
#     '0': 'zero', '1': 'one', '2': 'two',
#     '3': 'three', '4': 'four', '5': 'five',
#     '6': 'six', '7': 'seven', '8': 'eight',
#     '9': 'nine'
# }


# def reverse_parentheses(s):
#     while '(' in s:
#         start = s.rfind('(')
#         end = s.find(')', start)
#         s = s[:start] + s[start+1:end][::-1] + s[end+1:]
#     return s


# def compress_string(s):
#     if not s:
#         return ""

#     result = []
#     count = 1

#     for i in range(1, len(s)):
#         if s[i] == s[i-1]:
#             count += 1
#         else:
#             result.append(s[i-1] + (str(count) if count > 1 else ''))
#             count = 1

#     result.append(s[-1] + (str(count) if count > 1 else ''))
#     return ''.join(result)


# def digits_to_words(s):
#     return ''.join(DIGIT_WORDS[c] if c.isdigit() else c for c in s)


# def decode_scroll(s):
#     s = reverse_parentheses(s)
#     s = compress_string(s)
#     s = digits_to_words(s)
#     return s


# #  Main (exam format)
# if __name__ == '__main__':
#     t = int(input())   # number of test cases
#     for _ in range(t):
#         s = input().strip()
#         print(decode_scroll(s))