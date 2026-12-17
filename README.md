# AI Travel Booking System

### Multi-Agent AI Travel Planning Platform

An AI-powered travel planning application built with **LangGraph, Groq, PostgreSQL, and external APIs**. It uses specialized AI agents to search flight information, research hotels, generate personalized travel itineraries, and deliver structured travel recommendations.

## Key Features

- **Multi-Agent Architecture:** Four specialized agents orchestrated using LangGraph.
- **Flight Search:** Retrieves flight information using AviationStack API.
- **Hotel Research:** Uses Tavily Search for hotel recommendations.
- **AI Itinerary Generation:** Generates structured travel plans using Groq GPT-OSS-120B.
- **Response Refinement:** Final agent improves response quality and structure.
- **Persistent Memory:** PostgreSQL checkpointing using LangGraph PostgresSaver.
- **Flight Visualization:** Displays flight routes and status information.
- **Preference-Based Booking:** Supports budget and comfort-based booking options.
- **Interactive Dashboard:** Streamlit interface with live agent execution updates.
- **Export Functionality:** Download generated travel plans in Markdown format.

## Architecture

```text
          User Query
              |
              v
         Flight Agent
              |
              v
          Hotel Agent
              |
              v
        Itinerary Agent
              |
              v
          Final Agent
              |
              v
         Travel Plan
```

All agents share a centralized LangGraph state, while PostgreSQL provides persistent workflow checkpointing.

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Agent Framework | LangGraph |
| LLM | Groq GPT-OSS-120B |
| LLM Integration | LangChain |
| Database | PostgreSQL |
| Flight API | AviationStack |
| Web Search | Tavily |
| Frontend | Streamlit |
| Data Processing | Pandas |

## Example User Prompt

```text
Plan a 7-day trip from Islamabad to Dubai
for 2 travelers with a budget of $2,000.

Include:
- Flight information
- Hotel recommendations
- Day-by-day sightseeing itinerary
- Estimated travel expenses
- Budget-friendly travel options
- Practical travel tips
```

**Expected Result:** Four AI agents collaborate to retrieve flight information, research hotels, generate a personalized itinerary, and deliver a structured travel plan.

## Project Structure

```text
AI-Travel-Booking-System/
│
├── main.py
├── app.py
├── tools/
│   ├── flight_tool.py
│   ├── tavily_tool.py
│   └── booking_and_map_tool.py
│
├── travel_plans/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/AI-Travel-Booking-System.git
cd AI-Travel-Booking-System
```

**2. Create and activate virtual environment**

```bash
python -m venv venv
venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
AVIATIONSTACK_API_KEY=your_aviationstack_api_key
DATABASE_URL=postgresql://postgres:password@localhost:5432/travel_booking_db
```

**5. Run the application**

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## Future Improvements

- Real-time flight pricing and availability.
- Live hotel reservation integration.
- Secure online payment processing.
- Persistent booking management.
- Human-in-the-loop approval.
- Docker-based deployment.

## Important Note

This project is currently designed for demonstration and educational purposes. Flight and hotel research use external APIs, while booking options are predefined examples. Actual ticket purchases and hotel reservations are not yet implemented.

## Author

**Muhammad Muzammal Hussain**

Software Engineering Graduate | Aspiring AI Engineer

**Interests:** Generative AI, LLMs, AI Agents, Multi-Agent Systems, RAG, and AI Automation.

GitHub: [MuzammilAIX](https://github.com/MuzammilAIX)

---

*Building intelligent travel experiences through multi-agent AI orchestration.*
