import re


# --------------------------------
# Text Normalization
# --------------------------------
def normalize_text(raw_text):
    """Lowercase + collapse whitespace"""
    lowered = raw_text.lower().strip()
    cleaned = re.sub(r"\s+", " ", lowered)
    return cleaned


# --------------------------------
# Section Detection
# --------------------------------
def detect_pitch_sections(document):

    keywords_map = {
        "hook": ['introduce', 'introducing', 'we built', 'imagine', 'pitch', 'our product'],
        "problem": ['problem', 'pain', 'challenge', 'struggle'],
        "solution": ['solution', 'we solve', 'our platform', 'we provide', 'our product'],
        "ask": ['ask', 'raise', 'funding', 'investment', 'i am asking', 'seeking']
    }

    section_hits = {section: False for section in keywords_map}

    for section, keywords in keywords_map.items():
        for term in keywords:
            if term in document:
                section_hits[section] = True
                break

    return section_hits


# --------------------------------
# Token Scoring Helper
# --------------------------------
def count_occurrences(text_blob, vocabulary):
    total_hits = 0
    for word in vocabulary:
        total_hits += text_blob.count(word)
    return total_hits


# --------------------------------
# Business Content Evaluation
# --------------------------------
def score_business(text):

    prepared_text = normalize_text(text)

    detected_sections = detect_pitch_sections(prepared_text)

    score = 50.0

    # award pitch structure completeness
    complete_sections = sum(flag for flag in detected_sections.values())
    score += complete_sections * 10

    # revenue signal scoring
    revenue_vocab = [
        "revenue", "price", "subscription",
        "fee", "margin", "monetize", "sell"
    ]
    revenue_hits = count_occurrences(prepared_text, revenue_vocab)
    score += min(20, revenue_hits * 5)

    # market signal scoring
    market_vocab = [
        "market", "customers", "users",
        "addressable", "tpm", "tpmg"
    ]
    market_hits = count_occurrences(prepared_text, market_vocab)
    score += min(15, market_hits * 3)

    # short transcript penalty
    token_count = len(prepared_text.split())
    if token_count < 30:
        score -= 15

    bounded_score = max(0.0, min(100.0, score))

    return {
        "structure": detected_sections,
        "revenue_signals": revenue_hits,
        "market_signals": market_hits,
        "business_score": round(bounded_score, 2)
    }


# --------------------------------
# CLI runner
# --------------------------------
if __name__ == "__main__":

    import argparse

    cli = argparse.ArgumentParser(description="Pitch Business Text Scorer")
    cli.add_argument("--text", required=True, help="Transcript input text")

    args = cli.parse_args()

    print(score_business(args.text))
