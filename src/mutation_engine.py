"""
Mutation Impact Analyzer - Core Mutation Engine
"""
# This is Core Computational Biology Engine
#This file converts biological concepts into algorithms.


# =====================================================
# 1️⃣ Standard Genetic Code (All 64 Codons)
# =====================================================

from codon_table import CODON_TABLE 



def validate_sequence(seq):

    seq = seq.upper()

    valid_bases = {'A', 'T', 'G', 'C'}

    for base in seq:
        if base not in valid_bases:
            return False

    if len(seq) % 3 != 0:
        return False

    return True

# rejects the invalid sequences if eg: ATGX so its invalid because of X and also if the length is not a multiple of 3 because codons are triplets.
# similarly lenseq%3 ensures sequece length deivisible by 3 because codons are triplets. if not then its invalid sequence.

def split_into_codons(seq):

    seq = seq.upper()

    codons = []

    for i in range(0, len(seq), 3):
        codons.append(seq[i:i+3])

    return codons

# logic: range 0 to length of sequence with step of 3, so it takes 3 bases at a time and appends to codons list.
# converts raw DNA sequence into list of codons (triplets of bases) for further processing.

def translate_codon(codon):

    codon = codon.upper()

    return CODON_TABLE.get(codon, None)

# logic: looks up the codon in the CODON_TABLE dictionary and returns the corresponding amino acid. if codon not found, returns None.
# translates a codon into its corresponding amino acid using the standard genetic code.
# eg: ATG -> M (Methionine), TAA -> * (Stop codon)



# Function 4 - transalte_sequence: translates entire DNA sequence into amino acid sequence by splitting into codons and translating each codon.

def translate_sequence(seq):

    codons = split_into_codons(seq)

    amino_acids = []

    for codon in codons:

        aa = translate_codon(codon)

        amino_acids.append(aa)

    return "".join(amino_acids)

# split - translate - store - join into protein string 
# eg : ATGGCC -> ['ATG', 'GCC'] -> ['M', 'A'] -> "MA"

# basically what we did is called functional abstraction - we broke down the complex problem of translating a DNA sequence into smaller, manageable functions that each handle a specific task.


# FUNCTION 5 - introduce_mutation: takes a DNA sequence, position, and new base, and returns the mutated sequence.

def introduce_mutation(seq, position, new_base):

    seq = seq.upper()
    new_base = new_base.upper()

    if position < 0 or position >= len(seq):
        raise ValueError("Position out of range.")

    if new_base not in {'A', 'T', 'G', 'C'}:
        raise ValueError("Invalid nucleotide.")

    mutated_seq = seq[:position] + new_base + seq[position+1:]

    return mutated_seq

# seq.upper - ensures that the input sequence is in uppercase, which is important for consistency when processing DNA sequences.
# position check - ensures that the specified position for mutation is within the bounds of the sequence.
# new_base check - ensures that the new base being introduced is a valid nucleotide (A, T, G, or C).
# mutation logic - constructs the mutated sequence by slicing the original sequence up to the mutation position,

# In One Sentence
# This module provides core functions for validating DNA sequences, splitting them into codons, translating codons to amino acids, and introducing point mutations, forming the computational backbone of the Mutation Impact Analyzer.

# mutated_seq = seq[:position] + new_base + seq[position+1:]

# Creates a mutated DNA sequence by:
# 1. Taking sequence before mutation position
# 2. Inserting new nucleotide
# 3. Adding remaining sequence after mutation position
#
# Preserves sequence length and reading frame integrity.
# Example:
# seq = "ATGGCC"
# position = 2
# new_base = "A"
#
# Original:  A T G G C C
# Indexes :  0 1 2 3 4 5
#
# Mutation: G → A
#
# Result:
# "AT" + "A" + "GCC"
# = "ATAGCC"



# function 6 - get codon index 

def get_codon_index(position):

    return position // 3

# logic: divides the position by 3 using integer division to determine which codon the mutation affects.
# def get_codon_index(position):
#     return position // 3
#
# Maps nucleotide position to its corresponding codon index.
#
# Since 1 codon = 3 nucleotides:
#
# Positions:
# 0,1,2 → Codon 0
# 3,4,5 → Codon 1
# 6,7,8 → Codon 2
#
# Integer division (// 3) automatically groups
# nucleotide positions into codons.
#
# Example:
#
# DNA Sequence:
# A T G | G C C | A T T
# 0 1 2   3 4 5   6 7 8
#
# position = 4
# 4 // 3 = 1
#
# So mutation at position 4 affects codon index 1 (GCC).
#
# This helps identify which codon and amino acid
# are affected by the mutation.


# function 7 - classify_mutation: compares original and mutated codons to determine if mutation is synonymous, nonsynonymous, or nonsense.
def classify_mutation(original_codon, mutated_codon):

    original_aa = translate_codon(original_codon)
    mutated_aa = translate_codon(mutated_codon)

    if mutated_aa == "*":
        return "Nonsense"

    if original_aa == mutated_aa:
        return "Synonymous"

    return "Nonsynonymous"

# def classify_mutation(original_codon, mutated_codon):

# Compares amino acids translated from:
# 1. Original codon
# 2. Mutated codon
#
# Mutation Types:
# 1. Nonsense Mutation
#    - Mutated codon becomes STOP codon ("*")
#    - Translation stops early
# 2. Synonymous Mutation
#    - Codon changes
#    - Amino acid remains same
#    - Due to genetic code degeneracy
#
# 3. Nonsynonymous Mutation
#    - Amino acid changes
#    - Protein sequence altered
#
# Example:
# Original:
# ATG → M
# Mutated:
# TTG → L
#
# Since M ≠ L:
# Mutation is Nonsynonymous.
# This function determines the biological impact of the mutation on protein translation.

# function 8 - simulate_all_snps()

def simulate_all_snps(seq):

    bases = ['A', 'T', 'G', 'C']

    results = []

    for position in range(len(seq)):

        original_base = seq[position]

        for base in bases:

            if base == original_base:
                continue

            mutated_seq = introduce_mutation(seq, position, base)

            codon_index = get_codon_index(position)

            codon_start = codon_index * 3

            original_codon = seq[codon_start:codon_start+3]

            mutated_codon = mutated_seq[codon_start:codon_start+3]

            mutation_type = classify_mutation(
                original_codon,
                mutated_codon
            )

            results.append({

                "position": position,

                "codon_index": codon_index,

                "original_base": original_base,

                "mutated_base": base,

                "original_codon": original_codon,

                "mutated_codon": mutated_codon,

                "mutation_type": mutation_type
            })

    return results



# def simulate_all_snps(seq):
# Simulates all possible Single Nucleotide Polymorphisms (SNPs)
# across the DNA sequence.
#
# For each nucleotide position:
# 1. Try all 3 alternative bases
# 2. Generate mutated sequence
# 3. Identify affected codon
# 4. Translate original and mutated codons
# 5. Classify mutation type
# 6. Store structured mutation record
#
# Total mutations generated:
# sequence_length × 3
#
# Example:
# 9 bp sequence → 27 possible SNPs
#
# Output stored as list of dictionaries:
#
# {
#   "position": ...,
#   "codon_index": ...,
#   "original_base": ...,
#   "mutated_base": ...,
#   "original_codon": ...,
#   "mutated_codon": ...,
#   "mutation_type": ...
# }
#
# This function forms the core mutation-analysis pipeline of the project.

