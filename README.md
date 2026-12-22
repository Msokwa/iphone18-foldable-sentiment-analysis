
# iPhone 18 Foldable — YouTube Comment Sentiment Analysis

An end-to-end sentiment analysis pipeline analyzing **171 YouTube comments** (Sept–Nov 2026) about the rumored iPhone 18 foldable, stored in Supabase (PostgreSQL), scored locally with VADER Sentiment, and visualized in Tableau Public.

## Live Dashboard
- **Tableau Public:** [View Interactive Dashboard](https://public.tableau.com/views/Book2_17979355966870/iPhone18FoldableYouTubeCommentSentiment_?:language=en-US&publish=yes&:sid=&:display_count=n&:origin=viz_share_link)

![Dashboard Preview](outputs/dashboard.png)

## Tech Stack
- **Data Cleaning & Scoring:** Python (standard library), VADER Sentiment
- **Database:** Supabase (PostgreSQL) — `public.youtube_comments`
- **Visualization:** Tableau Public

## Key Findings
- **Total Comments Analyzed:** 171
- **Sentiment Breakdown:** Neutral: 76 (44.4%) | Positive: 64 (37.4%) | Negative: 31 (18.1%)
- **Mean Compound Score:** 0.1364 (slightly positive overall)
- **Engagement (Avg Likes):** Positive (0.39) > Neutral (0.37) > Negative (0.35)

## Project Structure
- `data/sample/` — Cleaned and VADER-scored CSV datasets (`youtube_scored.csv`)
- `sql/` — SQL updates to sync sentiment scores back to Supabase (`update_sentiments.sql`)
- `outputs/` — Dashboard screenshots and exported visuals
