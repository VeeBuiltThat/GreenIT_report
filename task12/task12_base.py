# Selected excerpts from GreenIT Baseline Program

# normalize(): 5 chained .replace() calls
def normalize(text):
    result = text.lower()
    result = result.replace(',', '')
    result = result.replace('.', '')
    result = result.replace('!', '')
    result = result.replace('?', '')
    return result.strip()


# count_duplicates_slow(): O(N^2), normalize called twice per pair 
def count_duplicates_slow(records):
    duplicates = 0
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            a = normalize(records[i])  # redundant: same record re-normalized
            b = normalize(records[j])
            if a == b:
                duplicates += 1
    return duplicates


# build_word_frequency_slow(): list-based stop word check
def build_word_frequency_slow(records, stop_words):  # stop_words is a list
    freq = {}
    for record in records:
        for part in record.split():
            cleaned1 = normalize(part)   # normalized twice for same token
            cleaned2 = normalize(part)

            is_stop = False
            for stop in stop_words:      # O(k) list scan per token
                if cleaned2 == stop:
                    is_stop = True
                    break

            if not is_stop:
                freq[cleaned1] = freq.get(cleaned1, 0) + 1

    return freq


# build_report_slow(): repeated O(N) max scan 
def build_report_slow(freq):
    report = ''
    temp = dict(freq)

    for i in range(min(20, len(temp))):
        best_key, best_val = None, -1

        for k, v in temp.items():   # full scan each round
            if v > best_val:
                best_val = v
                best_key = k

        report += f'{i+1}. {best_key} -> {best_val}\n'  # string concat
        del temp[best_key]

    return report


# search_queries_slow(): normalize called inside innermost loop
def search_queries_slow(records, queries):
    results = []

    for query in queries:
        count = 0
        for record in records:
            normalized_record = normalize(record)  # re-normalized every query
            normalized_query = normalize(query)

            if normalized_query in normalized_record:
                count += 1

        results.append(count)

    return results