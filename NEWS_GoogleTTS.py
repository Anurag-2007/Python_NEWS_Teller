import feedparser
from gtts import gTTS
from playsound import playsound
from bs4 import BeautifulSoup
import os


def clean_html(raw_html):
    return BeautifulSoup(raw_html, "html.parser").get_text()

# Speak text using gTTS
def speak(text):
    temp_file = "news.mp3"  # temporary mp3 file
    tts = gTTS(text=text, lang='en')
    tts.save(temp_file)
    playsound(temp_file)
    os.remove(temp_file)  # delete after playing

# Fetch top 5 news from Google News RSS
def get_news():
    feed = feedparser.parse("https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en")
    return feed.entries[:5]

def main():
    speak("Here are the top headlines for today.")
    news_list = get_news()

    for i, article in enumerate(news_list, 1):
        title = clean_html(article.title)
        print(f"{i}. {title}")
        speak(f"News {i}: {title}")

if __name__ == "__main__":
    main()
