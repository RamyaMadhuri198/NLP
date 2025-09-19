import re
from collections import Counter
import random

corpus = "The dog barked and the dog chased the cat and the cat ran."
cleaned = re.sub(r'[^\w\s]', '', corpus)
tokens_list = cleaned.lower().split()


single_freq_dict= Counter(tokens_list)


pairs_freq_dict ={}
for i in range(len(tokens_list)-1):
    if (tokens_list[i], tokens_list[i+1]) in pairs_freq_dict:
        pairs_freq_dict[(tokens_list[i], tokens_list[i+1])] +=1
    else:
        pairs_freq_dict[(tokens_list[i], tokens_list[i+1])]  = 1

#probabilities:
prob_dict ={}
for (prev,nex),value in pairs_freq_dict.items():
    prob_dict[(prev,nex)]= float(value/single_freq_dict[prev])

    
#word Generation

def word_selec(prob_dict):
    nextword =None
    current_word=random.choice(tokens_list)
    list1 =[current_word]
    for i in range(9):
        collect_word =[]
        r =random.random()
        cumilative =0
        for (prev, nex), prob in prob_dict.items():
            if prev == current_word:
                collect_word.append((nex, prob))
                cumilative += prob
                if cumilative>r:
                    nextword= nex
                    break
        if nextword is None:
            break
        list1.append(nextword)
        current_word = nextword
    return " ".join(list1)
    
print(word_selec(prob_dict))



   
        


    




