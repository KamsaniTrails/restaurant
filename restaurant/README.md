# 🍽️ AI Restaurant Generator

An AI-powered web application that generates a unique restaurant name and menu items based on the selected cuisine.

## 🚀 Features

- Generate a unique restaurant name
- Generate 10 menu items for the restaurant
- Interactive Streamlit UI
- Powered by Groq LLM and LangChain

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Groq (Llama 3.3 70B)
- python-dotenv

## 📂 Project Structure

```text
.
├── app.py
├── requirements.txt
├── .env
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/restaurant-generator.git
cd restaurant-generator
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file in the project root directory:

```env
API_KEY=your_groq_api_key
```

## ▶️ Run the Application

```bash
streamlit run app.py
```

## 🎯 How It Works

1. Select a cuisine from the dropdown menu.
2. The application sends a prompt to the Groq LLM using LangChain.
3. The LLM generates a unique restaurant name.
4. A second prompt generates 10 menu items based on the restaurant name.
5. Results are displayed in the Streamlit interface.

## 📚 Learning Outcomes

Through this project, I learned:

- Prompt Engineering
- LangChain LCEL Pipelines
- LLM Integration
- Streamlit Application Development
- Environment Variable Management

## 🔮 Future Improvements

- Restaurant logo generation
- Save generated restaurants
- Download menu as PDF
- Cloud deployment

## 👨‍💻 Author

**K. Mohana Sree**

Aspiring Software Engineer | LearningAI, LangChain, and Full-Stack Development