import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.tag import pos_tag 
from nltk.corpus import stopwords
from nltk.sentiment import SentimentIntensityAnalyzer

raidens_feet = "our country sucks and its full of corruption and pedophiles like dxya and cali.onepiece sucks ass and sudan is a legendary country may allah free my sudanese fineshyts"
ayan = "it takes magic to be that smart and it takes a lot of work to be that smart. I have a lot of respect for you and your work. I hope you continue to do great things in the future."
axmad_quruxlow = 'my handsome king axmad nuur hes so fine'

def ensure_nltk_resource(resource, package):
    try:
        nltk.data.find(resource)
    except LookupError:
        if not nltk.download(package, quiet=True):
            raise RuntimeError(f"Unable to download required NLTK resource: {package}")
def main():
    ensure_nltk_resource("tokenizers/punkt_tab", "punkt_tab")
    ensure_nltk_resource(
        "taggers/averaged_perceptron_tagger_eng",
        "averaged_perceptron_tagger_eng",
    )
    # print(sent_tokenize(raidens_feet))
    # print(sent_tokenize(axmad_quruxlow))
    # print(pos_tag(word_tokenize(ayan)))
    # print(pos_tag(word_tokenize(raidens_feet))) 
    # stop words example 
    stop_words = set(stopwords.words('english'))
    # print(stop_words)
    # Filter out stop words from the text
    filtered_words = [word for word in word_tokenize(axmad_quruxlow) if word.lower() not in stop_words]
    # print(filtered_words)
    # now we do sentiment analysis using nltk's vader sentiment intensity analyzer
    # sentiment is opinion in leymans term, we use this function to analyze the sentiment of the text and return a score between -1 and 1, where -1 is negative, 0 is neutral, and 1 is positive
    # theres 3 stances 
        # 1. postive sentence: this is a good day.
        # 2. negative sentence: this is a bad day.
        # 3. neutral sentence: this is a day.
    ayan = ['this is a good day.', 'i love children', "i love them young", "i like icecream", "i admire shinji from neogensis evangelion", "i like to play with my friends", "i like to play with my friends and family", "i like to play with my friends and family and my dog", "i am a good boy", "i love arthur morgan from rdr2"]
    pablo = ['this is a bad day.', 'i hate children', "i hate them young", "i hate icecream", "i hate shinji from neogensis evangelion", "i hate to play with my friends", "i hate to play with my friends and family", "i hate to play with my friends and family and my dog", "i am a bad boy", "i hate arthur morgan from rdr2"]
    cali = [
        "The book is on the table.",
        "A chair is beside the window.",
        "The lamp is on the desk.",
        "The cup is on the shelf.",
        "A cloud is above the house.",
        "The door is open.",
        "The road goes through the town.",
        "The paper is in the folder.",
        "The pencil is next to the notebook.",
        "The clock is on the wall.",
    ]
    milgo = SentimentIntensityAnalyzer() # this function works by taking the text and breaking it down into individual words, then it looks up each word in a lexicon of words that have been assigned a sentiment score, and then it combines the scores of all the words to give an overall sentiment score for the text.
    sentiment_groups = {"positive": [], "negative": [], "neutral": []}
    for text_group in (ayan, pablo, cali):
        for text in text_group:
            hoodo = milgo.polarity_scores(text)
            if hoodo['compound'] >= 0.05:
                sentiment = "positive"
            elif hoodo['compound'] <= -0.05:
                sentiment = "negative"
            else:
                sentiment = "neutral"
            sentiment_groups[sentiment].append((text, hoodo))

    for sentiment in ("positive", "negative", "neutral"):
        print(f"{sentiment.capitalize()} sentences:")
        for text, hoodo in sentiment_groups[sentiment]:
            print(f"Text: {text}\nScores: {hoodo}")
        print()

if __name__ == "__main__":
    main()
