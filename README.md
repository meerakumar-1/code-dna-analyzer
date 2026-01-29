Code DNA Analyzer

Code DNA Analyzer is a static code analysis tool that fingerprints source code based on behavioral, structural, and stylistic features rather than raw text similarity. The system compares programs, infers developer experience level, and detects similarity even when variable names, formatting, or coding style are modified.

Motivation

Most plagiarism detection tools rely on textual similarity and fail when code is reformatted or variables are renamed. This project addresses that limitation by analyzing the structure and style of code using Abstract Syntax Trees (AST), focusing on how the code is written rather than what the code outputs.

Features

AST-based structural analysis

Function count

Loop count

Conditional statements

Return statements

Variable naming fingerprint

Average variable name length

Single-letter variable ratio

snake_case versus camelCase usage

Complexity analysis

Maximum nesting depth

Average nesting depth

Documentation quality analysis

Comment density

Function docstring ratio

Weighted similarity scoring

Custom cosine similarity implementation

No external machine learning dependencies

Experience-level inference

Beginner, Intermediate, Advanced classification

Fully explainable heuristic-based logic

DNA Vector Structure

Each source file is converted into a fixed-length numerical vector representing the coding DNA.

Index	Feature
0	Function count
1	Loop count
2	Condition count
3	Return statements
4	Average variable name length
5	Single-letter variable ratio
6	snake_case usage
7	camelCase usage
8	Maximum nesting depth
9	Average nesting depth
10	Comment density
11	Docstring ratio

code-dna-analyzer/
├── analyzer.py     # AST traversal and feature extraction
├── dna.py          # DNA vector construction
├── compare.py      # Similarity scoring and experience inference
├── samples/
│   ├── a.py        # Sample code 1
│   └── b.py        # Sample code 2
└── README.md

How to Run
Requirements

Python 3.9 or higher

No external libraries are required.

Execute
py compare.py

Sample Output
DNA 1: [1, 1, 1, 1, 4.5, 0.25, 2, 0, 3, 2.0, 0.0, 0.0]
Experience Level 1: Intermediate

DNA 2: [1, 1, 1, 1, 12.3, 0.0, 0, 3, 5, 3.6, 0.12, 1.0]
Experience Level 2: Advanced

Weighted Similarity: 0.38


Experience Inference Methodology

Experience level is inferred using transparent heuristics based on:

Variable naming sophistication

Avoidance of excessive single-letter variables

Controlled nesting depth

Presence of structured documentation via docstrings

This approach ensures interpretability and avoids black-box machine learning models.

Technical Significance

This project demonstrates:

Understanding of abstract syntax trees

Static program analysis techniques

Vector similarity metrics

Explainable software quality evaluation

Research-oriented system design

Unlike traditional plagiarism detectors, this system analyzes coding behavior rather than surface-level syntax.

Future Enhancements

Multi-language support (Java, C++)

Control-flow and data-flow analysis

Authorship clustering

Machine-learning-based feature weighting

Web-based visualization interface

Conclusion

Code DNA Analyzer illustrates that source code similarity is defined not only by logic but by stylistic and structural decisions made by developers. By analyzing these decisions, the system provides deeper insight into authorship, complexity, and code quality.