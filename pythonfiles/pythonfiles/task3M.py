class Analyzer:
    def analyze(self, test_ids):
        freq = {}

        #1
        for cid in test_ids:
            freq[cid] = freq.get(cid, 0) + 1

        #2
        unique_count = len(freq)

        #3
        avg_freq = sum(freq.values()) / unique_count

        return freq, unique_count, avg_freq



test_ids = [501, 502, 501, 503, 502, 501, 504]

analyzer = Analyzer()
freq, unique_count, avg_freq = analyzer.analyze(test_ids)

print(freq)
print("Total Unique IDs:", unique_count)
print("Average Cargo Frequency:", format(avg_freq, ".2f"))