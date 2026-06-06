class CipherSentenceStyler:
    def transform(self, sentence: str) -> str:
        words = sentence.split()

        # Step 1: Rearrange using single sort
        def has_digit(word):
            return any(c.isdigit() for c in word)

        words = sorted(
            words,
            key=lambda w: (has_digit(w), len(w) if has_digit(w) else 0)
        )

        # Step 2: Remove middle if odd
        if len(words) % 2 == 1:
            words.pop(len(words) // 2)

        # Step 3: Shift digits (inline)
        shifted_words = []
        for word in words:
            new_word = ''.join(
                str((int(c) + 1) % 10) if c.isdigit() else c
                for c in word
            )
            shifted_words.append(new_word)

        # Step 4: Alternate casing (single pass)
        result = []
        upper = True

        for word in shifted_words:
            new_word = ""
            for c in word:
                if c.isalpha():
                    new_word += c.upper() if upper else c.lower()
                    upper = not upper
                else:
                    new_word += c
            result.append(new_word)

        return ' '.join(result)



styler = CipherSentenceStyler()
print(styler.transform("ab12 xyz hello9 test"))