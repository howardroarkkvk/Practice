# stemming is like key word, it tries to remove the common type of prefixes or suffixes from words...
# lemming is like getting the semantic meaning of the word...
from nltk.stem import PorterStemmer
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
import nltk

#this step is used to download the wordnet for lookup for lemming words...
nltk.download('wordnet')

stemmer=PorterStemmer()
words=['running','studying','smiling','communication']
print(words)
stemmed_words=[stemmer.stem(word) for word in words]
print(stemmed_words)

lemmatizer=WordNetLemmatizer()
words=['running','better','studies','was']
print(words)
lemmed_words=[lemmatizer.lemmatize('running',pos=wordnet.VERB), # trying to give the root word for the running word, which is in verb form...
              lemmatizer.lemmatize('better',pos=wordnet.ADJ),
              lemmatizer.lemmatize('studies',pos=wordnet.NOUN),
              lemmatizer.lemmatize('was',pos=wordnet.VERB),]
print(lemmed_words)


