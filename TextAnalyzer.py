import pyphen
punctuation = "!@#$%^&*()-_=+[]{};:',.<>/?\"`~"
dic = pyphen.Pyphen(lang='en')

def remove_punctuation(text):
    clean_text = ""
    for char in text:
        if char not in punctuation:
            clean_text += char
    return clean_text

def punctuation_count(text):
    count = 0
    for char in text:
        if char in punctuation:
            count+= 1
    return count

def word_count(text):
    text = remove_punctuation(text)
    return len(text.split())

def top_words(text, n=5):
    text = remove_punctuation(text).lower()
    words = text.split()
    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    freq_list = list(freq.items())
    for i in range(len(freq_list)):
        for j in range(i+1, len(freq_list)):
            if freq_list[i][1] < freq_list[j][1]:
                freq_list[i], freq_list[j] = freq_list[j], freq_list[i]
    return freq_list[:n]

def unique_words(text):
    text = remove_punctuation(text).lower()
    words = text.split()
    unique = []
    for word in words:
        if word not in unique:
            unique.append(word)
    return unique

def sentence_count(text):
    count = 0
    for char in text:
        if char in ".!?":
            count += 1
    return count

def char_count(text):
    return len(text)

def avg_word_length(text):
    text = remove_punctuation(text).lower()
    words = text.split()
    count = 0
    for word in words:
        count += len(word)
    return count/len(words)

def syllable_count(text):
    words = text.split()
    syllables = sum(len(dic.inserted(word).split('-')) for word in words)
    return syllables

#Flesch Reading Ease simplified formula
def reading_difficulty(text):
    text = text.lower()
    score = 206.835 - 1.015 * (word_count(text) / sentence_count(text)) - 84.6 * (syllable_count(text) / word_count(text))
    return round(score, 2)


text = input("Enter a paragraph: ")
print("\n--- Text Analysis ---")
print("Word count:", word_count(text))
print("Punctuation count:", punctuation_count(text))
print(f"Unique words: {unique_words(text)} ({len(unique_words(text))} unique words)")
print("Most frequent words:", top_words(text))
print("Average word length:", round(avg_word_length(text), 2))
print("Syllable count:", syllable_count(text))
print("Reading difficulty score:", reading_difficulty(text))

