import tkinter as tk
from nltk.corpus import brown
from collections import defaultdict, Counter
from autocorrect import Speller

# ---------------- AUTO CORRECT ---------------- #
spell = Speller(lang='en')

# ---------------- DATA ---------------- #

words = brown.words()

clean_words = []

for word in words:
    word = word.lower()
    if word.isalpha():
        clean_words.append(word)

# ---------------- TRIGRAM MODEL ---------------- #

trigram = defaultdict(list)

for i in range(len(clean_words) - 2):
    w1 = clean_words[i]
    w2 = clean_words[i + 1]
    w3 = clean_words[i + 2]

    trigram[(w1, w2)].append(w3)

# ---------------- FUNCTION ---------------- #

def predict():

    text = entry.get().lower()

    result_box.delete("1.0", tk.END)

    # STEP 1: AUTO CORRECT WORD BY WORD
    corrected_words = [spell(w) for w in text.split()]
    corrected_text = " ".join(corrected_words)

    result_box.insert(tk.END, "Corrected Text:\n")
    result_box.insert(tk.END, corrected_text + "\n\n")

    # STEP 2: TRIGRAM PREDICTION
    if len(corrected_words) < 2:
        result_box.insert(tk.END, "Type at least TWO words")
        return

    key = (corrected_words[-2], corrected_words[-1])

    if key in trigram:
        next_words = Counter(trigram[key])
        predictions = next_words.most_common(5)

        result_box.insert(tk.END, "Next Word Predictions:\n\n")

        for word, count in predictions:
            result_box.insert(tk.END, word + "\n")

    else:
        result_box.insert(tk.END, "No prediction found for this phrase")

# ---------------- GUI ---------------- #

window = tk.Tk()
window.title("Smart Keyboard (AutoCorrect + Trigram)")
window.geometry("500x400")

label = tk.Label(window, text="AI Predictive Keyboard", font=("Arial", 16))
label.pack(pady=10)

entry = tk.Entry(window, width=40, font=("Arial", 14))
entry.pack(pady=10)

button = tk.Button(window, text="Predict Next Word", command=predict)
button.pack(pady=10)

result_box = tk.Text(window, height=15, width=45)
result_box.pack(pady=10)

window.mainloop()