import nltk
sent = "정글 숲을 지나. 엉금엉금. 잘 가"
nltk.download(["punkt", "punkt_tab"])
nltk.tokenize.sent_tokenize(sent)