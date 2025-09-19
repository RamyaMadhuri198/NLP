import re
import random

corpus = "Since then, I’ve written hundreds of interesting articles for this website and for numerous newspapers and magazines. The best articles have made it onto this page. Scroll down to view them in reverse chronological order."
cleaned=re.sub(r'[^\w\s]', '', corpus)
tokens_list = cleaned.lower().split()

#tokens and their frequiencies
freq_dict ={}

for token in tokens_list:
    if token in freq_dict:
        freq_dict[token] +=1
    else:
        freq_dict[token]=1

#tokens and probabilities
prob_dict ={}

no_of_words=len(tokens_list)
for key, value in freq_dict.items():
    prob_dict[key]=float(value/no_of_words)
print(prob_dict)

#selecting random words based on probabilities
def word_selec(prob_dict):
    r =random.random()
    cumulative =0
    for key,value in prob_dict.items():
        cumulative +=value
        if cumulative >= r:
            return key
sentence =[]
for i in range(10):
    word=(word_selec(prob_dict))
    sentence.append(word)
print(" ".join(sentence))