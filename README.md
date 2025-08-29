🚀 AI LinkedIn Profile Coach

An AI-powered multi-agent system that acts as your personal LinkedIn coach.
This app helps you analyze, optimize, and future-proof your LinkedIn profile with intelligent recommendations — from profile critique to job-fit analysis to personalized career guidance.

Built with LangGraph, this system brings the power of multi-agent collaboration, persistent memory, and real-time LinkedIn data into one seamless experience.

✨ Features

Interactive AI Chat → Friendly, career-focused conversations powered by LLMs.

Real-Time Profile Insights → Scrapes and analyzes your LinkedIn profile for accuracy.

Multi-Agent Intelligence → Specialized agents for:

🔍 Profile Analysis

📊 Job Fit & Match Score

✍️ Content Enhancement (summary, headline, etc.)

🎯 Career Counseling & Skill Gap Advice

Persistent Memory → Switch between multiple career paths (Data Scientist, Product Manager, etc.) without losing past context.

🛠️ Getting Started

Clone the Repo

git clone https://github.com/YourUsername/Linkedin_Ai_MultiAgent.git
cd Linkedin_Ai_MultiAgent


Set Up Environment

python -m venv venv
venv\Scripts\activate   # Windows  
source venv/bin/activate   # macOS/Linux  
pip install -r requirements.txt


Configure API Keys in .env:

OPENAI_API_KEY=sk-xxxx
APIFY_API_TOKEN=apify_xxx


Set LinkedIn Cookies (for scraping)

Install Cookie-Editor extension

Export cookies → save as unit_test/cookie.json

Run the App

streamlit run app.py

🧠 System Architecture

Router → Detects intent & assigns task to the right agent.

ProfileAnalyzerAgent → Strengths, weaknesses & profile score.

JobFitAgent → Compares profile vs job description & computes match %.

ContentEnhancerAgent → Rewrites sections for max impact & keyword strength.

CareerCounselorAgent → Finds skill gaps, suggests courses & roadmap.

Memory Manager (SQLite) → Stores chat history & session context across career paths.

🎯 Why I Built This

I wanted to build more than just a “profile checker.”
This project is about empowering professionals — helping them position themselves better, discover blind spots, and prepare for opportunities with AI-driven insights.

It’s not just code — it’s a career companion.