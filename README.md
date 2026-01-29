Code DNA Analyzer

Code DNA Analyzer is a static code analysis tool that fingerprints source code based on behavioral, structural, and stylistic features rather than raw text similarity.

It helps to:
- Compare programs beyond surface-level syntax
- Infer developer experience level
- Detect similarity even when variable names, formatting, or coding style are modified

Motivation:
Most plagiarism detection tools rely on textual similarity and fail when code is reformatted or variables are renamed. This project analyzes how code is written using Abstract Syntax Trees (ASTs), focusing on structure and style.

Features:
- AST-based structural analysis (functions, loops, conditionals, returns)
- Variable naming fingerprint (length, single-letter usage, snake_case vs camelCase)
- Complexity analysis (nesting depth)
- Documentation quality analysis (comments, docstrings)
- Weighted similarity scoring using cosine similarity
- Experience-level inference (Beginner, Intermediate, Advanced)

DNA Vector Structure:
Each source file is converted into a fixed-length numerical vector capturing coding behavior.

Project Structure:
- analyzer.py (AST traversal and feature extraction)
- dna.py (DNA vector construction)
- compare.py (Similarity scoring and inference)
- samples folder with example programs

Requirements:
- Python 3.9 or higher
- No external libraries

Execution:
python compare.py

Sample Output:
DNA vectors with inferred experience levels and a weighted similarity score.

Conclusion:
Code DNA Analyzer shows that code similarity is defined by structural and stylistic decisions, not just logic or output.
Code DNA Analyzer shows that code similarity is defined by structural and stylistic decisions, not just logic or output.

