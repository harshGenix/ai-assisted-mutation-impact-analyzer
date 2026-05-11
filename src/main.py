from mutation_engine import *

import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier

from sklearn.metrics import accuracy_score

from sklearn.metrics import classification_report

from sklearn.metrics import confusion_matrix



def run_visualizations(df):
    

    # ========================================
    # Mutation Type Visualization
    # ========================================

    mutation_counts = df["mutation_type"].value_counts()

    plt.figure(figsize=(6, 4))

    mutation_counts.plot(kind="bar")

    plt.title("Mutation Type Distribution")

    plt.xlabel("Mutation Type")

    plt.ylabel("Count")

    plt.xticks(rotation=0)

    plt.tight_layout()

    plt.show()


    # ========================================
    # Codon-wise Mutation Analysis
    # ========================================

    print("\nCodon-wise Mutation Counts:\n")

    codon_counts = df["codon_index"].value_counts().sort_index()

    print(codon_counts)


    # ========================================
    # Position-wise Mutation Analysis
    # ========================================

    print("\nPosition-wise Mutation Counts:\n")

    position_counts = df["position"].value_counts().sort_index()

    print(position_counts)


    # ========================================
    # Position-wise Mutation Visualization
    # ========================================

    plt.figure(figsize=(8, 4))

    position_counts.plot(kind="bar")

    plt.title("Position-wise Mutation Distribution")

    plt.xlabel("Nucleotide Position")

    plt.ylabel("Mutation Count")

    plt.xticks(rotation=0)

    plt.tight_layout()

    plt.show()

###

# ========================================
# Machine Learning Pipeline
#
# Handles:
# - mutation label encoding
# - feature selection
# - train-test splitting
# - Decision Tree model training
# - prediction generation
# - model accuracy evaluation
#
# Predicts mutation impact categories
# using sequence-based mutation features.
# ========================================

def run_ml_pipeline(df):

    # ========================================
    # Mutation Type Encoding
    # ========================================

    mutation_encoding = {
        "Synonymous": 0,
        "Nonsynonymous": 1,
        "Nonsense": 2
    }

    df["mutation_label"] = df["mutation_type"].map(mutation_encoding)

    print("\nEncoded Mutation Dataset:\n")

    print(df.head())


    # ========================================
    # Feature Selection
    # ========================================

    X = df[["position", "codon_index"]]

    y = df["mutation_label"]


    # ========================================
    # Train-Test Split
    # ========================================

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )


    # ========================================
    # Model Creation
    # ========================================

    model = DecisionTreeClassifier()


    # ========================================
    # Model Training
    # ========================================

    # Train Decision Tree model on mutation
    # feature dataset to learn relationships
    # between sequence position and mutation
    # impact category.

    model.fit(X_train, y_train)


    # ========================================
    # Prediction Generation
    # ========================================

    # Generate mutation impact predictions
    # on unseen testing dataset using the
    # trained ML model.

    predictions = model.predict(X_test)


    # ========================================
    # Accuracy Evaluation
    # ========================================

    # Model accuracy measures how correctly
    # the trained ML model predicts mutation
    # impact categories on unseen test data.
    #
    # Current high accuracy may result from:
    # - small dataset size
    # - highly structured mutation patterns
    # - limited biological variability
    #
    # Larger and more diverse genomic datasets
    # would provide more realistic evaluation.

    accuracy = accuracy_score(y_test, predictions)

    print("\nModel Accuracy:\n")

    print(accuracy)

# ========================================
# Classification Report
#
# Displays detailed ML evaluation metrics:
# - precision
# - recall
# - F1-score
#
# Provides deeper insight into model
# prediction performance.
# ========================================

    print("\nClassification Report:\n")

    print(classification_report(y_test, predictions))


# ========================================
# Confusion Matrix :-
# Confusion matrix compares actual mutation
# classes with predicted mutation classes.
#
# It helps detect where the ML model becomes
# confused while predicting mutation impact.
#
# Example:
#
# Suppose dataset contains:
# - 95 Nonsynonymous mutations
# - 5 Synonymous mutations
#
# If the ML model predicts EVERY mutation
# as "Nonsynonymous":
#
# Then:
# - 95 predictions become correct
# - 5 Synonymous mutations become wrongly
#   classified as Nonsynonymous
#
# Even though overall accuracy may still
# appear very high (~95%), the confusion
# matrix exposes these hidden
# misclassification patterns.
#
# Therefore, confusion matrix provides
# deeper insight into ML prediction
# behavior beyond simple accuracy values.
#
# Displays prediction correctness and
# misclassification patterns between
# actual and predicted mutation classes.
# ========================================

    print("\nConfusion Matrix:\n")

    print(confusion_matrix(y_test, predictions))

###


# ========================================
# pandas Analytics Pipeline
#
# Handles:
# - mutation dataset creation
# - CSV export
# - dataset preview
# - mutation statistics
#
# Converts simulated mutation records
# into structured tabular format for
# downstream analysis and ML workflows.
# ========================================

def run_pandas_analysis(mutations):

    import pandas as pd

    # ========================================
    # DataFrame Creation
    # ========================================

    df = pd.DataFrame(mutations)

    print("\nMutation Dataset Preview:\n")

    print(df.head())


    # ========================================
    # CSV Export
    # ========================================

    df.to_csv("mutations.csv", index=False)

    print("\nDataset exported to mutations.csv\n")


    # ========================================
    # Mutation Statistics
    # ========================================

    print("\nMutation Type Counts:\n")

    print(df["mutation_type"].value_counts())


    return df

##########

# ========================================
# Core Mutation Pipeline
#
# Handles:
# - DNA validation
# - protein translation
# - SNP mutation simulation
# - mutation dataset generation
#
# Executes the primary computational
# biology workflow of the project.
# ========================================

def run_mutation_pipeline(sequence):

    print("=== Mutation Impact Analyzer ===\n")


    # ========================================
    # DNA Validation
    # ========================================

    if validate_sequence(sequence):

        print("Sequence is valid.\n")

    else:

        print("Invalid DNA sequence.")

        return []


    # ========================================
    # Protein Translation
    # ========================================

    protein = translate_sequence(sequence)

    print("Original DNA Sequence:")

    print(sequence)

    print("\nTranslated Protein Sequence:")

    print(protein)


    # ========================================
    # SNP Simulation
    # ========================================

    mutations = simulate_all_snps(sequence)

    print("\nTotal SNP mutations generated:\n")

    print(len(mutations))


    # ========================================
    # Sample Mutation Preview
    # ========================================

    print("\nSample Mutation Records:\n")

    for mutation in mutations[:5]:

        print(mutation)


    return mutations


# Test DNA sequence
sequence = "ATGGCCATT"




###----------------------CORE MUTATION PIPELINE----------------------

mutations = run_mutation_pipeline(sequence)

###----------------------CORE MUTATION PIPELINE----------------------


###----------------------PANDAS ANALYTICS PIPELINE----------------------

df = run_pandas_analysis(mutations)

###----------------------PANDAS ANALYTICS PIPELINE----------------------



###-----------------------MATPLOTLIB VISUALIZATION-----------------------

run_visualizations(df)

###-----------------------MATPLOTLIB VISUALIZATION-----------------------




###-----------------------MACHINE LEARNING PIPELINE-----------------------

run_ml_pipeline(df)

###-----------------------MACHINE LEARNING PIPELINE-----------------------







# Model accuracy measures how correctly the trained ML model predicts mutation impact categories on unseen test data.
# Current high accuracy may result from:
# - small dataset size
# - highly structured mutation patterns
# - limited biological variability
#
# Larger and more diverse genomic datasets
# would provide more realistic evaluation.


