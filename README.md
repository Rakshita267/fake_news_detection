# Fake News Detection System Using Machine Learning

## Project Overview

The Fake News Detection System is a machine learning-based web application developed using Python and Flask. It helps users analyse news text and predict whether the given news is likely to be **FAKE** or **REAL**.

The system uses Natural Language Processing (NLP) techniques and a machine learning classification model to analyse the input text.

## Objectives

- To develop a web-based fake news detection system.
- To apply machine learning techniques for news classification.
- To identify potentially misleading news content.
- To provide a simple and user-friendly interface.
- To create awareness about fake news.

## Technologies Used

- Python
- Flask
- Machine Learning
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Logistic Regression
- HTML and CSS

## Project Structure

```text
fake-news-detection/
│
├── dataset/
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── app.py
├── train_model.py
├── fake_news_model.pkl
├── requirements.txt
└── README.md
```

## How It Works

1. The user enters a news statement or article.
2. The system processes the entered text.
3. TF-IDF converts the text into numerical features.
4. The trained machine learning model analyses the features.
5. The system displays the prediction as FAKE or REAL.

## Live Project

**Live Website:** https://fake-news-detection-eulg.onrender.com

## GitHub Repository

https://github.com/Rakshita267/fake_news_detection

## How to Run the Project Locally

1. Clone the repository:

```bash
git clone https://github.com/Rakshita267/fake_news_detection.git
```

2. Open the project folder:

```bash
cd fake_news_detection
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the Flask application:

```bash
python app.py
```

5. Open the local address displayed in the terminal.

## Conclusion

The Fake News Detection System demonstrates how machine learning and natural language processing can be used to analyse news content. It provides a simple platform for predicting whether a news statement is likely to be fake or real. The prediction is not a guarantee of factual accuracy and should be independently verified.

## Future Scope

- Train the model using a larger and more diverse dataset.
- Improve prediction accuracy through further testing.
- Support multiple languages.
- Develop a browser extension for checking news content.
