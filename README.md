
# 🚀 Market Analysis API with Google Gemini & FastAPI  

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)  
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-green?logo=fastapi)  
![Google Gemini](https://img.shields.io/badge/Google-Gemini%20AI-orange?logo=google)  
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)  

> ⚡ A powerful **FastAPI backend service** that provides **sector-wise market analysis reports** for India by leveraging **Google Gemini AI**.  

---

## 📖 Table of Contents  
- [✨ Features](#-features)  
- [📦 Prerequisites](#-prerequisites)  
- [⚙️ Setup Instructions](#️-setup-instructions)  
- [▶️ Running the API](#️-running-the-api)  
- [📡 Usage](#-usage)  
- [📊 Sample Output](#-sample-output)  
- [🛠 Troubleshooting](#-troubleshooting)  
- [📜 License](#-license)  

---

## ✨ Features  

- 🚀 **FastAPI-based** asynchronous API service  
- 🤖 **Google Gemini AI** integration for insights & trends  
- 🔗 **Single endpoint** → `/analyze/{sector_name}`  
- 📝 **Markdown formatted reports** for easy readability  
- 🔑 **Secure API key management** via headers  

---

## 📦 Prerequisites  

- 🐍 Python **3.8+**  
- ☁️ Google Cloud account with **Gemini API enabled**  
- 🔑 A valid **Gemini API key** → [Get it here](https://ai.google.dev/gemini-api/docs/api-key)  

---

## ⚙️ Setup Instructions  

```bash
# 1️⃣ Clone the Repository
git clone https://github.com/your-username/market-analysis-api.git
cd market-analysis-api

# 2️⃣ Create & Activate Virtual Environment
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# 3️⃣ Install Dependencies
pip install -r requirements.txt
````

---

## ▶️ Running the API

```bash
uvicorn main:app --reload
```

Server will start at 👉 [http://localhost:8000](http://localhost:8000)

---

## 📡 Usage

**Endpoint:**

```
GET /analyze/{sector_name}
```

**Required Header:**

```
X-Gemini-Api-Key: YOUR_GEMINI_API_KEY
```


✅ Returns a structured markdown report analyzing Indian market opportunities for the given sector.

---

## 📊 Sample Output

```markdown
# 📊 Market Analysis Report: Technology Sector (India)  

## 🔥 Current Trends  
- Surge in **AI & Machine Learning adoption** across industries  
- Growth in **cloud computing services** led by AWS, Azure, and GCP  
- Increasing demand for **cybersecurity solutions**  

## 📈 Market Opportunities  
- Startups focusing on **AI-driven SaaS solutions**  
- Expansion in **edtech & healthtech platforms**  
- Investment in **5G infrastructure & IoT**  

## ⚠️ Risks & Challenges  
- Regulatory concerns around **data privacy & AI ethics**  
- Competition from global tech giants  
- Talent gap in advanced tech skills  

## ✅ Conclusion  
The **technology sector in India** offers strong growth potential, especially in **AI, cloud, and cybersecurity**, with increasing opportunities for both startups and enterprises.  
```

---

## 🛠 Troubleshooting

| Issue              | Solution                                                           |
| ------------------ | ------------------------------------------------------------------ |
| 🔑 Invalid API key | Ensure the correct key is passed in the `X-Gemini-Api-Key` header. |
| 📦 Model not found | Use the correct model name → `gemini-2.5-pro`.                     |
| 🌐 Request timeout | Check your internet connection & Google API quota.                 |

---

## 📜 License

This project is licensed under the **MIT License**.
You are free to **use, modify, and distribute** this project.



