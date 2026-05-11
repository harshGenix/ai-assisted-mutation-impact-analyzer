# AI-Assisted Mutation Impact Analyzer

## Project Overview

The AI-Assisted Mutation Impact Analyzer is a modular computational genomics project that simulates DNA point mutations (SNPs), analyzes their biological impact on protein sequences, visualizes mutation distributions, and integrates machine learning to predict mutation categories.

This project combines:

- Computational Biology
- Bioinformatics
- Data Analytics
- Machine Learning
- Software Engineering

into a complete end-to-end mutation analysis workflow.
---

# Project Objective

The project aims to:

- Simulate SNP mutations in coding DNA sequences.
- Analyze mutation effects on codons and proteins.
- Categorize biological mutation impacts.
- Visualize mutation distributions.
- Apply machine learning for mutation prediction.

---

# Biological Concepts Implemented

DNA sequences are composed of nucleotides:

```text
A → Adenine
T → Thymine
G → Guanine
C → Cytosine
```
Every 3 nucleotides form a codon, which translates into an amino acid.
Example:
```text
ATG → Methionine (M)
```
---

# Mutation Types

## Synonymous Mutation
Codon changes but amino acid remains unchanged.

Example:

```text
GAA → GAG
```
---

## Nonsynonymous Mutation
Codon change alters amino acid sequence.

Example:

```text
GAA → GTA
```

---

## Nonsense Mutation
Mutation creates a STOP codon.

Example:

```text
TGG → TGA
```

---

# Tech Stack

## Programming Language
- Python 3.x

## Libraries Used

### pandas
Used for:
- DataFrame creation
- Mutation dataset analysis
- CSV export

### matplotlib
Used for:
- Mutation distribution visualization
- Position-wise mutation graphs
- Codon-wise mutation analysis

### scikit-learn (sklearn)
Used for:
- Machine learning integration
- Decision Tree classifier
- Train-test splitting
- Prediction evaluation

---

# Development Environment

- VS Code
- Git
- GitHub

---

# Project Architecture

## Directory Structure

```text
mutation-impact-analyzer/
│
├── src/
│   ├── main.py
│   ├── mutation_engine.py
│   └── codon_table.py
│
├── README.md
├── mutations.csv
└── requirements.txt
```
---

# File Descriptions

## mutation_engine.py

Contains core biological logic:

- DNA validation
- Codon splitting
- Protein translation
- SNP simulation
- Mutation classification

---

## codon_table.py

Stores codon-to-amino-acid mappings.

Example:

```python
"ATG": "M"
```

---

## main.py

Controls complete workflow execution using modular pipelines.
---

# Modular Workflow Architecture

## 1. Core Mutation Pipeline

```python
run_mutation_pipeline(sequence)
```

Handles:
- DNA validation
- Protein translation
- SNP generation
- Mutation simulation

---

## 2. pandas Analytics Pipeline

```python
run_pandas_analysis(mutations)
```

Handles:
- DataFrame creation
- CSV export
- Mutation statistics
- Dataset preview

---

## 3. Visualization Pipeline

```python
run_visualizations(df)
```

Handles:
- Mutation type distribution graphs
- Codon-wise analysis
- Position-wise analysis

---

## 4. Machine Learning Pipeline

```python
run_ml_pipeline(df)
```

Handles:
- Mutation encoding
- Feature selection
- Train-test splitting
- Decision Tree training
- Predictions
- Accuracy evaluation
- Classification report
- Confusion matrix

---

# Workflow Execution

```python
sequence = "ATGGCCATT"

mutations = run_mutation_pipeline(sequence)

df = run_pandas_analysis(mutations)

run_visualizations(df)

run_ml_pipeline(df)
```

---

# SNP Simulation Logic

The system generates all possible single-base mutations.
Example:
Original Codon:
```text
ATG
```
Possible SNPs:

```text
TTG
GTG
CTG
```

Each mutation is analyzed biologically.
---

# Machine Learning Integration

## Features Used

Current ML features:
- nucleotide position
- codon index
---

## Target Labels

```text
Synonymous      → 0
Nonsynonymous   → 1
Nonsense        → 2
```
---

## ML Model Used

### Decision Tree Classifier

Chosen because:
- interpretable
- beginner-friendly
- suitable for structured mutation data

---

# ML Evaluation Metrics

## Accuracy
Measures overall prediction correctness.

---

## Precision
Measures how often predicted mutation class is actually correct.
---

## Recall
Measures how effectively actual mutation classes are detected.

---

## F1-score
Balanced combination of precision and recall.

---

## Confusion Matrix

Shows:
- correct predictions
- incorrect predictions
- class misclassification patterns

Example:
Suppose dataset contains:


95 Nonsynonymous mutations
5 Synonymous mutations

If the model predicts every mutation as:
Nonsynonymous
then overall accuracy may still appear very high, while the confusion matrix exposes incorrect classification of Synonymous mutations.

---

# Sequence Scalability

The project is fully scalable.

Current example:

```python
sequence = "ATGGCCATT"
```
can easily be replaced with larger coding sequences.

Example:

```python
sequence = "ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG"
```

The same workflow automatically:
- generates more mutations
- creates larger datasets
- increases ML complexity

without changing core architecture.

---

# Applications of AI & ML in Genomics

This project demonstrates concepts used in:

- Disease mutation prediction
- Cancer genomics
- Harmful SNP detection
- Protein impact analysis
- Precision medicine
- Genome classification
- Pathogen mutation tracking

---

# Future Enhancements

Possible future upgrades:

- FASTA file input
- Multiple gene analysis
- Random Forest models
- Logistic Regression
- Cross-validation
- Heatmap visualization
- Web dashboard / GUI

---

# Setup Instructions

## Install Dependencies

```bash
pip install pandas matplotlib scikit-learn
```
---

# Run Project

```bash
python src/main.py
```

---

# Final Summary

The AI-Assisted Mutation Impact Analyzer integrates:

- Biology
- Bioinformatics
- Analytics
- Visualization
- Machine Learning
- Modular Software Architecture

into a complete computational genomics workflow capable of simulating, analyzing, visualizing, and predicting mutation impact categories.