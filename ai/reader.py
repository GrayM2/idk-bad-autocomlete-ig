import os
from collections import Counter
import random

root='/home/gray/Desktop/ai/text.txt'

file=open(root,'r')
text=file.read()#USE THIS AS ARGUMENT

def wordCount(text):
    words=text.split()
    return len(words)
    
def chars(text):
    charlist=[]
    for i in text:
        if i!=" " and i!="\n":charlist.append(i)
    print(charlist)
    print(len(charlist))

def words(text):
    words=text.split()
    return words

def lines(text):
    lines=1
    for i in text:
        if i=="\n":lines+=1
    return lines

def word_frequency(words):
    frequencies={}
    for i in words:
        if i not in frequencies:
            frequencies[i]=1
            continue
        frequencies[i]+=1
    sortedF=dict(sorted(frequencies.items(), key=lambda item: item[1]))
    return dict(reversed(list(sortedF.items())))

def autoWord(uncompleted,frequencies,temperature): 
    possibleWords=[]
    for i in frequencies:
        if i.startswith(uncompleted):
            possibleWords.append(i)
    data=word_frequency(words(text))
    posRanked=[]
    probabilities=[]
    for i in data:
        if i in possibleWords:
            posRanked.append(data[i])
    for i in posRanked:
        probabilities.append(i/sum(posRanked))
    chances=[]
    for i in probabilities:
        chances.append(i**(1/temperature))
    normalizedProbs=[]
    for i in chances:
        normalizedProbs.append(i/sum(chances))
    completion=random.choices(possibleWords,normalizedProbs)
    return completion

#print(autoWord("qu",word_frequency(words(text)),1))

def pastWords(words,token,deph):
    history=[]
    for i in range(len(words)):
        goBack=0
        if words[i]==token:
            for j in range(deph):
                goBack+=1
                history.append(words[i-goBack])
    history.reverse()
    return history


def next_word(text):
    

print(pastWords(words(text),"que",2))
 