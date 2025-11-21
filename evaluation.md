# Evaluation

Please provide a 1-page summary of your design choices for the Trigram Language Model.

This should include:

- How you chose to store the n-gram counts.
- How you handled text cleaning, padding, and unknown words.
- How you implemented the `generate` function and the probabilistic sampling.
- Any other design decisions you made and why you made them.


Design Choices and Implementation Summary

This document summarizes the key design decisions for the TrigramModel class, focusing on data structure selection, data preparation (fitting), and text generation logic.

1. Data Structure Rationale

The primary design goal was to efficiently store and retrieve the counts necessary to calculate the conditional probability: $P(w_3 | w_1, w_2)$.

Component

Data Structure

Rationale

Trigram Counts (trigram_counts)

defaultdict(lambda: defaultdict(int))

This nested structure effectively maps the context (the bigram $(w_1, w_2)$) to the set of possible next words ($w_3$) and their frequencies. The defaultdict prevents KeyError exceptions when encountering new contexts or new subsequent words.

Bigram Counts (bigram_counts)

defaultdict(int)

This structure stores $C(w_1, w_2)$, the denominator for the probability calculation. While not strictly necessary for the simplified generation using weighted random choice, it is standard for language models and would be essential for calculating explicit probabilities $P(w_3

The bigram context is stored as a tuple (w1, w2) because tuples are immutable and can therefore be used as dictionary keys, ensuring efficient lookup.

2. Text Preprocessing and Padding

The fit method was designed to perform robust tokenization and crucial padding.

Cleaning and Tokenization

Lowercasing: The entire input text is converted to lowercase to ensure that words like "The" and "the" are treated as the same token, thus increasing the model's effective training data and avoiding sparsity.

Punctuation Removal: A simple regular expression (re.sub(r'[^a-z\s]', '', text)) is used to strip most punctuation, reducing the vocabulary size and focusing the model purely on word sequences.

Padding Tokens

Tokens: <s> (START) and </s> (END) were chosen.

Trigram Padding: For a trigram model, the sequence must begin with two start tokens: [<s>, <s>, word1, word2, ...] This setup ensures the very first word (word1) can be predicted based on a valid context: $(w_1, w_2) = (<s>, <s>)$. The end token </s> is added once to signal the sentence boundary.

3. Text Generation Logic

The generate method employs a probabilistic approach to create coherent sentences.

Context and Prediction

Initial State: Generation starts with the context (<s>, <s>).

Context Extraction: In each step, the last two words generated (current_words[-2:]) form the bigram context.

Probabilistic Selection: The core function _get_next_word uses Python's random.choices. It extracts all possible next words ($w_3$) from the trigram_counts dictionary along with their raw counts. These counts are used directly as weights, meaning words that appeared more frequently in the training data are much more likely to be selected as the next word.

Termination and Error Handling

Termination: Generation stops if either:

The maximum length (max_length) is reached.

The model probabilistically selects the </s> (END) token.

Unknown Context: If the current bigram context has zero training data (i.e., it was never seen in the corpus), the _get_next_word function returns </s> immediately, terminating the sentence instead of crashing or generating nonsensical output. This is a form of simple smoothing/error handling.Design Choices and Implementation Summary

This document summarizes the key design decisions for the TrigramModel class, focusing on data structure selection, data preparation (fitting), and text generation logic.

1. Data Structure Rationale

The primary design goal was to efficiently store and retrieve the counts necessary to calculate the conditional probability: $P(w_3 | w_1, w_2)$.

Component

Data Structure

Rationale

Trigram Counts (trigram_counts)

defaultdict(lambda: defaultdict(int))

This nested structure effectively maps the context (the bigram $(w_1, w_2)$) to the set of possible next words ($w_3$) and their frequencies. The defaultdict prevents KeyError exceptions when encountering new contexts or new subsequent words.

Bigram Counts (bigram_counts)

defaultdict(int)

This structure stores $C(w_1, w_2)$, the denominator for the probability calculation. While not strictly necessary for the simplified generation using weighted random choice, it is standard for language models and would be essential for calculating explicit probabilities $P(w_3

The bigram context is stored as a tuple (w1, w2) because tuples are immutable and can therefore be used as dictionary keys, ensuring efficient lookup.

2. Text Preprocessing and Padding

The fit method was designed to perform robust tokenization and crucial padding.

Cleaning and Tokenization

Lowercasing: The entire input text is converted to lowercase to ensure that words like "The" and "the" are treated as the same token, thus increasing the model's effective training data and avoiding sparsity.

Punctuation Removal: A simple regular expression (re.sub(r'[^a-z\s]', '', text)) is used to strip most punctuation, reducing the vocabulary size and focusing the model purely on word sequences.

Padding Tokens

Tokens: <s> (START) and </s> (END) were chosen.

Trigram Padding: For a trigram model, the sequence must begin with two start tokens: [<s>, <s>, word1, word2, ...] This setup ensures the very first word (word1) can be predicted based on a valid context: $(w_1, w_2) = (<s>, <s>)$. The end token </s> is added once to signal the sentence boundary.

3. Text Generation Logic

The generate method employs a probabilistic approach to create coherent sentences.

Context and Prediction

Initial State: Generation starts with the context (<s>, <s>).

Context Extraction: In each step, the last two words generated (current_words[-2:]) form the bigram context.

Probabilistic Selection: The core function _get_next_word uses Python's random.choices. It extracts all possible next words ($w_3$) from the trigram_counts dictionary along with their raw counts. These counts are used directly as weights, meaning words that appeared more frequently in the training data are much more likely to be selected as the next word.

Termination and Error Handling

Termination: Generation stops if either:

The maximum length (max_length) is reached.

The model probabilistically selects the </s> (END) token.

Unknown Context: If the current bigram context has zero training data (i.e., it was never seen in the corpus), the _get_next_word function returns </s> immediately, terminating the sentence instead of crashing or generating nonsensical output. This is a form of simple smoothing/error handling.
