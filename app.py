import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd
import plotly.express as px
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from history_service import (
    load_history,
    calculate_volatility,
    detect_spikes
)
from emotion_engine import get_emotion_profile
from data_sources import get_city_data
from trends_service import get_city_trends
from history_service import save_mood
from gdelt_service import fetch_gdelt_events
from mood_engine import (
    calculate_gdelt_signal,
    calculate_sentiment,
    calculate_trend_signal,
    combine_scores,
    get_mood
)
from explanation_engine import (
    generate_explanation,
    generate_natural_explanation,
    generate_headline_summary
)
from forecast_service import forecast_city_mood  # ✅ Step 34.3: Import


@st.cache_data(ttl=21600, show_spinner=False)
def cached_trends(city):
    return get_city_trends(city)


@st.cache_data(ttl=21600, show_spinner=False)
def cached_gdelt(city):
    return fetch_gdelt_events(city)


# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Internet Mood Index",
    layout="wide"
)

st.title("🌆 Internet Mood Index")
st.write("Live City Mood Analysis Using News Data")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.header("⚙️ Settings")

headline_limit = st.sidebar.slider(
    "Headlines per city",
    min_value=3,
    max_value=20,
    value=10
)

# ✅ Sidebar: Refresh Button
if st.sidebar.button("🔄 Refresh Data"):
    st.session_state.clear()
    st.rerun()

# ✅ Sidebar: Last Updated Timestamp
last_updated = datetime.now().strftime("%d-%b-%Y %H:%M")
st.sidebar.markdown(f"🕐 **Last Updated:** {last_updated}")

# -----------------------------
# CITIES
# -----------------------------
cities = [
    {"name": "Delhi", "lat": 28.6139, "lon": 77.2090},
    {"name": "Mumbai", "lat": 19.0760, "lon": 72.8777},
    {"name": "Bengaluru", "lat": 12.9716, "lon": 77.5946},
]

# -----------------------------
# MAP (always rebuild the map object)
# -----------------------------
m = folium.Map(
    location=[20.5937, 78.9629],
    zoom_start=5
)

# -----------------------------
# PROCESS EACH CITY (parallel)
# -----------------------------
def process_city(city):
    try:
        headlines = get_city_data(city["name"])
        headlines = headlines[:headline_limit]

        combined_text = " ".join(headlines)
        emotion_profile = get_emotion_profile(combined_text)

        # News + RSS sentiment
        news_score = calculate_sentiment(combined_text)

        # Google Trends signal
        try:
            trend_data = cached_trends(city["name"])
            trend_score = calculate_trend_signal(trend_data)
        except Exception as e:
            print("Google Trends Error:", e)
            trend_data = {}
            trend_score = 0

        # GDELT signal
        try:
            gdelt_events = cached_gdelt(city["name"])
            gdelt_score = calculate_gdelt_signal(gdelt_events)
        except Exception as e:
            print("GDELT Error:", e)
            gdelt_events = []
            gdelt_score = 0

        # Combined score
        score = combine_scores(news_score, trend_score, gdelt_score)

        # Mood label needed before explanations
        mood_label, color = get_mood(score)

        # Generate bullet explanation
        explanation = generate_explanation(
            {
                "news_score": news_score,
                "trend_score": trend_score,
                "gdelt_score": gdelt_score,
                "emotions": emotion_profile
            }
        )

        # Generate natural language explanation
        natural_explanation = generate_natural_explanation(
            {
                "mood": mood_label,
                "news_score": news_score,
                "trend_score": trend_score,
                "gdelt_score": gdelt_score,
                "emotions": emotion_profile
            }
        )

        # Generate headline summary
        headline_summary = generate_headline_summary(
            {
                "headlines": headlines
            }
        )

        save_mood(city["name"], score)

        return {
            "city": city["name"],
            "lat": city["lat"],
            "lon": city["lon"],
            "score": round(score, 2),
            "news_score": round(news_score, 2),
            "trend_score": round(trend_score, 2),
            "gdelt_score": round(gdelt_score, 2),
            "event_count": len(gdelt_events),
            "mood": mood_label,
            "color": color,
            "headlines": headlines,
            "trends": trend_data,
            "emotions": emotion_profile,
            "explanation": explanation,
            "natural_explanation": natural_explanation,
            "headline_summary": headline_summary
        }

    except Exception as e:
        print("ERROR:", e)
        return {
            "city": city["name"],
            "lat": city["lat"],
            "lon": city["lon"],
            "score": 0,
            "news_score": 0,
            "trend_score": 0,
            "gdelt_score": 0,
            "event_count": 0,
            "mood": "Error",
            "color": "gray",
            "headlines": [str(e)],
            "trends": {},
            "emotions": {},
            "explanation": ["Could not generate explanation due to an error."],
            "natural_explanation": "Could not generate a summary due to an error.",
            "headline_summary": "Could not generate headline insights due to an error."
        }


# -----------------------------
# SESSION STATE GUARD
# Only recompute if headline_limit changes or first run
# -----------------------------
if (
    "city_results" not in st.session_state
    or st.session_state.get("last_headline_limit") != headline_limit
):
    with st.spinner("Analyzing city moods..."):
        with ThreadPoolExecutor(max_workers=len(cities)) as executor:
            futures = {executor.submit(process_city, city): city for city in cities}
            raw_results = {}
            for future in as_completed(futures):
                result = future.result()
                raw_results[result["city"]] = result

        # Preserve original city order
        city_results = []
        for city in cities:
            result = raw_results[city["name"]]
            city_results.append(result)

        # Save to session state
        st.session_state["city_results"] = city_results
        st.session_state["last_headline_limit"] = headline_limit

# Always load from session state
city_results = st.session_state["city_results"]

# Always rebuild map markers from session state
for result in city_results:
    folium.CircleMarker(
        location=[result["lat"], result["lon"]],
        radius=10,
        color=result["color"],
        fill=True,
        fill_color=result["color"],
        fill_opacity=0.8,
        popup=f"{result['city']} | {result['mood']} | Score: {result['score']:.2f}",
        tooltip=result["city"]
    ).add_to(m)

# -----------------------------
# LAYOUT
# -----------------------------
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🗺️ Live Mood Map")
    st_folium(m, width=900, height=550)

with col2:
    st.subheader("📌 City Insights")

    for city in city_results:
        with st.expander(f"{city['city']} — {city['mood']} ({city['score']})"):

            # --------------------
            # Emotion Spectrum
            # --------------------
            if city.get("emotions"):
                st.write("### 😊 Emotion Spectrum")

                emotion_data = []
                for emotion, data in city["emotions"].items():
                    score = data.get("score", 0)
                    emotion_data.append({"Emotion": emotion, "Score": score})

                emotion_df = pd.DataFrame(emotion_data)

                if not emotion_df.empty:
                    emotion_fig = px.line_polar(
                        emotion_df,
                        r="Score",
                        theta="Emotion",
                        line_close=True
                    )
                    st.plotly_chart(
                        emotion_fig,
                        use_container_width=True,
                        key=f"emotion_{city['city']}"
                    )

                st.write("### Why this emotion?")
                for emotion, data in city["emotions"].items():
                    score = data.get("score", 0)
                    if score > 0:
                        st.write(f"**{emotion}** ({score:.0%})")
                        for reason in data.get("reasons", []):
                            st.write(f"• {reason}")

            # --------------------
            # AI Explanation
            # --------------------
            st.write("### 🤖 AI Explanation")
            for item in city.get("explanation", []):
                st.write("•", item)

            # --------------------
            # AI Natural Summary
            # --------------------
            st.write("### 🧠 AI Summary")
            st.info(city["natural_explanation"])

            # --------------------
            # Headline Insights
            # --------------------
            st.write("### 📰 Headline Insights")
            st.success(city["headline_summary"])

            # --------------------
            # Signals
            # --------------------
            st.write("### Signals")
            st.write(f"News Sentiment: {city['news_score']}")
            st.write(f"Trend Signal: {city['trend_score']}")

            # --------------------
            # Google Trends / GDELT
            # --------------------
            st.write("### Google Trends")
            st.write(f"GDELT Signal: {city['gdelt_score']}")
            st.write(f"Events Found: {city['event_count']}")

            for topic, value in city["trends"].items():
                st.write(f"{topic}: {value}")

            # --------------------
            # Headlines
            # --------------------
            st.write("### Recent Headlines")
            for headline in city["headlines"]:
                st.write("•", headline)

# -----------------------------
# CITY RANKING
# -----------------------------
st.subheader("🏆 City Mood Rankings")

ranking_df = pd.DataFrame(
    [{"City": c["city"], "Mood Score": c["score"]} for c in city_results]
)

fig = px.bar(ranking_df, x="City", y="Mood Score", title="Mood Score by City")
st.plotly_chart(fig, use_container_width=True)

# -----------------------------
# MOOD TIMELINE
# -----------------------------
history_df = load_history()

if not history_df.empty:
    history_df["timestamp"] = pd.to_datetime(history_df["timestamp"])

    st.subheader("📈 Mood Timeline")
    timeline_fig = px.line(
        history_df,
        x="timestamp",
        y="mood_score",
        color="city",
        title="City Mood Over Time"
    )
    st.plotly_chart(timeline_fig, use_container_width=True)
else:
    st.info("No historical data available yet.")

# -----------------------------
# VOLATILITY INDEX
# -----------------------------
st.subheader("⚡ Mood Volatility Index")

volatility_scores = calculate_volatility(history_df)
spike_alerts = detect_spikes(history_df)

vol_df = pd.DataFrame(
    [{"City": city, "Volatility": score} for city, score in volatility_scores.items()]
)

if not vol_df.empty:
    vol_fig = px.bar(vol_df, x="City", y="Volatility", title="City Mood Volatility")
    st.plotly_chart(vol_fig, use_container_width=True)

    for city, score in volatility_scores.items():
        if score < 0.1:
            st.success(f"{city}: Stable 🟢")
        elif score < 0.3:
            st.warning(f"{city}: Moderate ⚠️")
        else:
            st.error(f"{city}: Highly Volatile ⚡")

# -----------------------------
# SPIKE ALERTS
# -----------------------------
st.subheader("🚨 Mood Spike Alerts")

if len(spike_alerts) == 0:
    st.success("No significant mood spikes detected.")
else:
    for alert in spike_alerts:
        city_name = alert["city"]
        previous = alert["previous"]
        latest = alert["latest"]
        change = alert["change"]

        if change > 0:
            st.success(f"📈 {city_name}: {previous} → {latest} (+{change})")
        else:
            st.error(f"📉 {city_name}: {previous} → {latest} ({change})")

# -----------------------------
# ✅ Step 34.4: Forecast
# -----------------------------
forecasts = forecast_city_mood(history_df)

# -----------------------------
# ✅ Step 34.5: Mood Forecast Section
# -----------------------------
st.subheader("🔮 Mood Forecast")

if not forecasts:
    st.info("Not enough historical data to generate forecasts yet.")
else:
    for city_name, forecast in forecasts.items():
        current = forecast["current"]
        predicted = forecast["predicted"]
        change = forecast["change"]

        if change > 0:
            st.success(
                f"{city_name}: "
                f"{current} → {predicted} "
                f"(Improving 📈)"
            )
        else:
            st.error(
                f"{city_name}: "
                f"{current} → {predicted} "
                f"(Declining 📉)"
            )

# -----------------------------
# ✅ Export Report
# -----------------------------
st.subheader("📥 Export Report")

# Build report text
report_lines = []
report_lines.append("INTERNET MOOD INDEX — REPORT")
report_lines.append(f"Generated: {last_updated}")
report_lines.append("=" * 40)

for city in city_results:
    report_lines.append(f"\nCity: {city['city']}")
    report_lines.append(f"Mood: {city['mood']}")
    report_lines.append(f"Score: {city['score']}")
    report_lines.append(f"News Sentiment: {city['news_score']}")
    report_lines.append(f"Trend Signal: {city['trend_score']}")
    report_lines.append(f"GDELT Signal: {city['gdelt_score']}")
    report_lines.append(f"Events Found: {city['event_count']}")
    report_lines.append(f"\nAI Summary:\n{city['natural_explanation']}")
    report_lines.append(f"\nHeadline Insights:\n{city['headline_summary']}")
    report_lines.append("\nRecent Headlines:")
    for headline in city["headlines"]:
        report_lines.append(f"  • {headline}")
    report_lines.append("-" * 40)

report_text = "\n".join(report_lines)

st.download_button(
    label="⬇️ Download Report as .txt",
    data=report_text,
    file_name=f"mood_report_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
    mime="text/plain"
)