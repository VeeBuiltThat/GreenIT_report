# Selected excerpts from GreenIT Optimised Program

# normalize(): single-pass translate table, built once
_PUNCT_TABLE = str.maketrans('', '', ',.!?')

def normalize(text):
    return text.lower().translate(_PUNCT_TABLE).strip()


# count_duplicates_fast(): O(N) with set, normalize once per record 
def count_duplicates_fast(records):
    seen = set()
    duplicates = 0

    for record in records:
        norm = normalize(record)   # normalized ONCE
        if norm in seen:
            duplicates += 1
        else:
            seen.add(norm)

    return duplicates


# build_word_frequency_fast(): set lookup O(1), normalize once 
stop_words_set = {
    'the', 'a', 'an', 'and', 'or', 'of', 'to', 'in',
    'on', 'for', 'is', 'are', 'with', 'by'
}

def build_word_frequency_fast(records, stop_words):
    freq = {}

    for record in records:
        for part in record.split():
            cleaned = normalize(part)   # normalized ONCE

            if cleaned and cleaned not in stop_words:  # O(1) set lookup
                freq[cleaned] = freq.get(cleaned, 0) + 1

    return freq


# build_report_fast(): sorted() single pass 
def build_report_fast(freq):
    lines = ['Word Frequency Report', '=====================']

    for i, (k, v) in enumerate(
        sorted(freq.items(), key=lambda x: -x[1])[:20],
        1
    ):
        lines.append(f'{i}. {k} -> {v}')

    return '\n'.join(lines)   # single join, no string concat


# search_queries_fast(): pre-normalize all records and queries once
def search_queries_fast(records, queries):
    norm_records = [normalize(r) for r in records]   # once per record
    norm_queries = [normalize(q) for q in queries]   # once per query

    results = []

    for nq in norm_queries:
        results.append(sum(1 for nr in norm_records if nq in nr))

    return results