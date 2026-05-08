import math
from collections import Counter

def calculate_entropy(file_path):

    with open(file_path, 'rb') as f:
        data = f.read()

    if not data:
        return 0

    counter = Counter(data)
    length = len(data)

    entropy = 0

    for count in counter.values():
        probability = count / length
        entropy -= probability * math.log2(probability)

    return round(entropy, 2)


def generate_ai_analysis(entropy, tampered=False):

    analysis = []
    analysis.append(
    f"Entropy Score: {entropy}/8"
    )
    if entropy > 7:
        analysis.append(
            "High entropy detected. Encryption randomness is strong."
        )

    elif entropy > 5:
        analysis.append(
            "Moderate randomness observed."
        )

    else:
        analysis.append(
            "Low randomness detected."
        )

    if tampered:
        analysis.append(
            "Integrity verification failed. Possible tampering detected."
        )
    else:
        analysis.append(
            "Integrity verification successful."
        )

    return analysis