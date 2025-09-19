import re


doc1 ="The QUICK brown fox jumps over the lazy dog!"
doc2 ="Email me at Example123@domain.com before 5 p.m., please."
doc3 ="Prices increased by 10% in 2025—can you believe it?"

# removing punctauation
doc1 =re.sub(r'[^\w\s]', '', doc1)
doc2 =re.sub(r'[^\w\s]', '', doc2)
doc3 =re.sub(r'[^\w\s]', '', doc3)

print("Documents after removing punctuation", "\n")

print("1.", doc1 ,'\n', "2.", doc2, '\n', "3.", doc3)

print("\n", "-"*30, "\n")

#lowercasing and tokenization
doc1_tokens = doc1.lower().split()
doc2_tokens = doc2.lower().split()
doc3_tokens = doc3.lower().split()

print("Documents after lowercasing and Tokenizing", "\n")

print(doc1_tokens, "\n", doc2_tokens, "\n", doc3_tokens)

print("\n", "-"*30, "\n")

# removing stopwords
stopwords =['is', 'are', 'the', 'over','at','before', 'by', 'in', 'it', 'you', 'me']

def remove_stopwords(tokens):
    return [word for word in tokens if word not in stopwords]
    

doc1_nostop = remove_stopwords(doc1_tokens)
doc2_nostop= remove_stopwords(doc2_tokens)
doc3_nostop = remove_stopwords(doc3_tokens)

print("doc1 with no stop words:",doc1_nostop, "\n", "doc2 with no stop words: ",doc2_nostop, "\n", "doc3 with no stop words: ",doc3_nostop)

print("\n", "-"*30, "\n")


#stemming
def stemming(word):
    suffixes =['ing', 'ed','es', 's']
    for suffix in suffixes:
        if word.endswith(suffix):
            return word[:-len(suffix)]
    return word

doc1_stemmed = [stemming(word) for word in doc1_nostop]
doc2_stemmed = [stemming(word) for word in doc2_nostop]
doc3_stemmed = [stemming(word) for word in doc3_nostop]

print("doc1 after stemming:",doc1_stemmed, "\n", "doc2 after stemming: ",doc2_stemmed, "\n", "doc3 after stemming: ",doc3_stemmed)
print("\n", "-"*30, "\n")


combined_tokens = combined_tokens = doc1_stemmed + doc2_stemmed + doc3_stemmed
print("Total Tokens after normalizing =", combined_tokens)
print(" Total no of tokens =", len(combined_tokens))

#vocabulary

vocabulary = set(combined_tokens)
print("vocabulary=", vocabulary)
print("no_of_types=", len(vocabulary))








