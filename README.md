# 🌍 AI Travel Itinerary Planner

An intelligent **AI-powered travel planning assistant** built with **Google Gemini**, **Serper (for live search)**, and **Streamlit** for a sleek frontend. It helps users generate **personalized, day-by-day itineraries** including **tourist attractions, events, and local highlights** - all based on real-time data and your travel preferences.

## ✨ Features

- 🧠 **Agentic Architecture (4 Cognitive Layers)**
  - **Perception Layer:** Handles natural language understanding using Gemini.
  - **Memory Layer:** Stores user preferences (destination, vibe, budget, interests).
  - **Decision-Making Layer:** Chooses best tools (Serper search, Gemini reasoning, itinerary generation).
  - **Action Layer:** Executes web searches and returns structured itineraries.
- 🔍 **Real-Time Data Fetching** via Serper for attractions, events, and local insights.
- 🗓️ **Day-by-Day Itinerary Generation** customized for:
  - **Budget** (cheap / mid / luxury)
  - **Type of vacation** (romantic / adventure / relax / culture)
  - **Duration** and preferences
- 🎨 **Modern Streamlit Frontend** with gradient backgrounds, emojis, and clean typography.
- 🔒 **Environment variable support** via .env for API keys.
- 🚀 **Runs locally** with the uv package manager.

## 🧩 Architecture Overview

main.py  
│  
├── perception.py # Interprets user input & prepares LLM prompt  
├── memory.py # Stores user preferences & state  
├── decision_making.py # Decides which tools or APIs to use  
├── action.py # Calls Serper and Gemini APIs to perform actions  
│  
└── app.py # Streamlit frontend  

## 🧰 Tech Stack

**Component** | **Technology** |

🧠 LLM | Google Gemini 1.5 Pro 

🌐 Search | Serper API |

💻 Frontend | Streamlit |

⚙️ Package Manager | uv  |

🧾 Environment | Python 3.10+ |


## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

git clone  
cd ai-travel-itinerary-planner  



### 🧑‍💻 Run the App

py -m streamlit run app.py  


Then open your browser at: <http://localhost:8501/>

## 🖥️ User Flow

Fill in your preferences:

- **Destination**
- **Dates**
- **Type of vacation**
- **Budget level**
- **Interests** (comma separated)

Click **"Generate Itinerary"**

The system:

- Understands your intent (**Perception**)
- Saves your preferences (**Memory**)
- Decides best actions (**Decision-Making**)
- Executes Serper & Gemini calls to produce a structured plan (**Action**)

Result: A structured JSON itinerary displayed on the screen.

## 🧠 Example Output

{  
"destination": "Tokyo, Japan",  
"days": \[  
{  
"day": 1,  
"summary": "Cultural immersion in Asakusa",  
"activities": \[  
"Visit Senso-ji Temple",  
"Try street food at Nakamise Market",  
"Evening cruise on Sumida River"  
\],  
"events": \[  
"Tokyo Jazz Night - Blue Note Tokyo"  
\]  
}  
\]  
}  


## 🔍 Tools Used in Agent Flow

 **Tool** | **Purpose** 

 **Serper Search** | Fetches top tourist attractions, real-time events, and local insights. 

 **Gemini Model** | Generates, structures, and reasons through the itinerary plan. 

 **Custom Logic** | Balances budget, vibe, and schedule constraints. 

## 🧪 Prompt Design

The prompt includes:

- Step-by-step reasoning instructions
- Structured JSON output schema
- Separation of reasoning & tool steps
-  Self-checks for consistency
-  Conversational context support
-  Fallback handling if search results are missing

## 📦 Requirements

streamlit  
google-generativeai  
python-dotenv  
requests  
uv  


## 🤝 Contributing

Pull requests are welcome! Open a feature branch and submit a PR for any improvements.

## 🧾 License

MIT License © 2025 Vaibhav Agrawal