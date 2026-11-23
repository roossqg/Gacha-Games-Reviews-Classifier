app:
	streamlit run Gacha_Reviews\app\frontend\main

report:
	strealit run Gacha_Reviews\app\frontend\report

text_analysis:
	streamlit run Gacha_Reviews\app\frontend\graphs


train_sent:
	python -m Gacha_Reviews.app.sentiment_and_topic.vader_sentiment_classification.py

tests:
	pytest Gacha_Reviews.tests