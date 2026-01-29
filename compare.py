from dna import extract_dna
import math

def infer_experience(dna):
    (
        functions,
        loops,
        conditions,
        returns,
        avg_var_len,
        single_letter_ratio,
        snake_case,
        camel_case,
        max_depth,
        avg_depth,
        comment_density,
        docstring_ratio
    ) = dna

    score = 0

    # ---- Variable naming sophistication ----
    if avg_var_len >= 8:
        score += 2
    elif avg_var_len >= 5:
        score += 1

    if single_letter_ratio < 0.2:
        score += 2
    elif single_letter_ratio < 0.4:
        score += 1

    # ---- Naming consistency / awareness ----
    if snake_case > 0 and camel_case > 0:
        score += 1
    elif snake_case > 0 or camel_case > 0:
        score += 1

    # ---- Structural maturity ----
    if 3 <= max_depth <= 6:
        score += 2
    elif max_depth == 2:
        score += 1

    if avg_depth >= 2.5:
        score += 1

    # ---- Documentation maturity (NEW) ----
    if docstring_ratio >= 0.5:
        score += 2
    elif docstring_ratio > 0:
        score += 1

    if comment_density >= 0.1:
        score += 1

    # ---- Final classification ----
    if score >= 9:
        return "Advanced"
    elif score >= 5:
        return "Intermediate"
    else:
        return "Beginner"



def read_code(path):
    with open(path, "r") as f:
        return f.read()

def weighted_cosine_similarity(v1, v2, weights):
    # apply weights
    wv1 = [a * w for a, w in zip(v1, weights)]
    wv2 = [b * w for b, w in zip(v2, weights)]

    dot = sum(a * b for a, b in zip(wv1, wv2))
    mag1 = math.sqrt(sum(a * a for a in wv1))
    mag2 = math.sqrt(sum(b * b for b in wv2))

    return dot / (mag1 * mag2) if mag1 and mag2 else 0.0


code1 = read_code("samples/a.py")
code2 = read_code("samples/b.py")

dna1 = extract_dna(code1)
dna2 = extract_dna(code2)

# Feature weights (VERY IMPORTANT)
weights = [
    0.5,  # functions
    0.5,  # loops
    0.7,  # conditions
    0.3,  # returns
    1.2,  # avg variable name length
    1.5,  # single-letter variable ratio
    1.0,  # snake_case usage
    1.0,  # camelCase usage
    2.0,  # max nesting depth
    1.8   # avg nesting depth
]

score = weighted_cosine_similarity(dna1, dna2, weights)

level1 = infer_experience(dna1)
level2 = infer_experience(dna2)

print("DNA 1:", dna1)
print("Experience Level 1:", level1)
print()
print("DNA 2:", dna2)
print("Experience Level 2:", level2)
print()
print("Weighted Similarity:", round(score, 3))

