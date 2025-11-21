import random
import re
from collections import defaultdict
class TrigramModel:
    def __init__(self):
        self.trigram_counts = defaultdict(lambda: defaultdict(int))
        self.bigram_counts = defaultdict(int)
        self.START = "<s>"
        self.END = "</s>"
    def _clean_and_tokenize(self, text):
        text = text.lower()
        text = re.sub(r'[^a-z\s]', '', text)
        tokens = text.split()
        return tokens   

    def fit(self, text):
        """
        Trains the trigram model on the given text.

        Args:
            text (str): The text to train the model on.
        """
        # TODO: Implement the training logic.
        # This will involve:
        # 1. Cleaning the text (e.g., converting to lowercase, removing punctuation).
        # 2. Tokenizing the text into words.
        # 3. Padding the text with start and end tokens.
        # 4. Counting the trigrams.
        tokens = self._clean_and_tokenize(text)
        padded_tokens = [self.START, self.START] + tokens + [self.END]
        for i in range(len(padded_tokens) - 2):
            w1 = padded_tokens[i]
            w2 = padded_tokens[i+1]
            w3 = padded_tokens[i+2]
            
            context = (w1, w2)
            self.trigram_counts[context][w3] += 1
            self.bigram_counts[context] += 1
    def _get_next_word(self, context):
        if context not in self.trigram_counts:
            return self.END
        next_word_counts = self.trigram_counts[context]
        words = list(next_word_counts.keys())
        counts = list(next_word_counts.values())
        next_word = random.choices(
            population=words,
            weights=counts,
            k=1
        )[0]
        
        return next_word    

    def generate(self, max_length=50):
        """
        Generates new text using the trained trigram model.

        Args:
            max_length (int): The maximum length of the generated text.

        Returns:
            str: The generated text.
        """
        # TODO: Implement the generation logic.
        # This will involve:
        # 1. Starting with the start tokens.
        # 2. Probabilistically choosing the next word based on the current context.
        # 3. Repeating until the end token is generated or the maximum length is reached.
        current_words = [self.START, self.START]
        generated_text = []
        word_count = 0
        while word_count < max_length:
            context = (current_words[-2], current_words[-1])
            next_word = self._get_next_word(context)
            if next_word == self.END:
                break
            generated_text.append(next_word)
            current_words.append(next_word)
            word_count += 1
        return ' '.join(generated_text)



        if __name__ == '__main__':
            corpus = """ The quick brown fox jumps over the lazy dog.
    The lazy dog sleeps under the tree.
    A quick fox is a clever fox.
    The dog is quick and lazy.
    """
            model = TrigramModel()
            model.fit(corpus)
    print("Model Trained Successfully.")
            