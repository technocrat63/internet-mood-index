# 🌆 Internet Mood Index

A real-time city mood analytics platform that combines news sentiment, Google Trends, GDELT event data, emotion analysis, historical tracking, and AI-generated explanations to understand the public mood of major Indian cities.


## 📌 Overview

Internet Mood Index analyzes live information from multiple online sources and converts it into a city-level mood score.

The system collects news headlines, trend signals, and global event data, then applies sentiment analysis and emotion detection to estimate the overall mood of a city.

The platform also tracks mood changes over time, detects unusual spikes, measures volatility, and generates AI-powered explanations for mood changes.


## 🚀 Features

### 📰 Multi-Source Data Collection

* NewsAPI integration
* RSS Feed aggregation
* Google Trends integration
* GDELT event monitoring

### 😊 Sentiment & Emotion Analysis

* News sentiment scoring
* Emotion spectrum detection
* Emotion reason extraction
* Positive / Neutral / Negative mood classification

### 🧠 AI Explanation Engine

* Human-readable mood explanations
* Headline-based insights
* Emotion-driven summaries

### 🗺️ Interactive Dashboard

* Live mood map of Indian cities
* City-wise insights panel
* Interactive visualizations

### 📈 Historical Analytics

* Mood history tracking
* Timeline visualization
* Mood volatility index
* Spike detection system

### ⚡ Performance Optimizations

* Streamlit caching
* Parallel API execution
* Session state optimization


## 🏗️ System Architecture

Data Sources
↓
NewsAPI + RSS + Google Trends + GDELT
↓
Sentiment Analysis Engine
↓
Emotion Detection Engine
↓
Mood Calculation Engine
↓
AI Explanation Engine
↓
Streamlit Dashboard


## 🛠️ Tech Stack

### Languages

* Python

### Frontend

* Streamlit

### Visualization

* Plotly
* Folium

### Data Processing

* Pandas

### APIs

* NewsAPI
* Google Trends
* GDELT

### Utilities

* Concurrent Futures
* Streamlit Cache
* Session State


## 📂 Project Structure

internet_mood_index/

├── app.py

├── news_service.py

├── rss_service.py

├── trends_service.py

├── gdelt_service.py

├── mood_engine.py

├── emotion_engine.py

├── explanation_engine.py

├── history_service.py

├── data_sources.py

├── history/

│   └── mood_history.csv

├── requirements.txt

└── README.md

---

## 📊 Key Features Demonstrated

* Real-time data ingestion
* Sentiment analysis
* Emotion analytics
* Historical trend tracking
* Event-driven mood detection
* AI-generated explanations
* Interactive dashboards
* Data visualization
* Performance optimization


## ▶️ Installation

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py


## 📸 Dashboard Components

* Live Mood Map
* City Insights
* Emotion Spectrum
* AI Explanation Engine
* Mood Rankings
* Mood Timeline
* Volatility Index
* Spike Alerts


## 🎯 Future Enhancements

* Global city coverage
* Advanced transformer-based emotion models
* Predictive mood forecasting
* User-configurable cities
* Exportable reports
* Real-time alert system


## ⭐ Project Goal

To build a real-time public sentiment intelligence platform capable of understanding and visualizing the collective mood of cities using live internet signals.
