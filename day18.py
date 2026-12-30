# regex
import re
#ex 1
paragraph = "I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love." 
def most_frequent_words(paragraph):
    words=re.findall(   r'\w+', paragraph.lower())
    word_count={}
    for word in words:
        if word not in word_count:
            word_count[word]=1
        else:
            word_count[word]+=1
    sorted_words=sorted(word_count.items(), key=lambda x:x[1], reverse=True)
    return sorted_words[:10]    

print(f"Most frequent words: {most_frequent_words(paragraph)}")


# ex 2
# no


# ex 1 lvl 2
# not doing this either,


# ex 1 lvl 3
sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''
def clean_text(sentence):
    clean_text = re.sub(r'[^A-Za-z0-9 ]', '', sentence)
    return clean_text

print(clean_text(sentence))
print(most_frequent_words(clean_text(sentence)))
