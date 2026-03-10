## Texas Apartments AI – Simple LLM Application

This is a **simple LLM-powered application** that answers user questions about **apartment options in Texas** using a small, local dataset.

The UI is built with `streamlit`, and the AI responses come from **Google's Gemini API**.

---

### 1. Project Structure

- **`app.py`**: Main Streamlit app. Loads apartment data and calls the LLM.
- **`requirements.txt`**: Python dependencies for the project.
- **`data/apartments_tx.csv`**: Sample dataset of apartments in Texas.
- **`.env.example`**: Example environment file showing required secrets.

---

### 2. Requirements

- **Python**: 3.10 or newer recommended
- **Python packages** (also in `requirements.txt`):
  - `streamlit`
  - `pandas`
  - `python-dotenv`
  - `google-generativeai`
- **LLM API key**:
  - A Google AI Studio API key, set as `GOOGLE_API_KEY`

---

### 3. Setup Instructions

1. **Create and activate a virtual environment (recommended)**:

   ```bash
   cd "c:\Users\revoo\OneDrive\Documents\Desktop\AI Project"
   python -m venv .venv
   .venv\Scripts\activate
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**:

   - Copy `.env.example` to `.env`:

     ```bash
     copy .env.example .env
     ```

   - Edit `.env` and set your actual Google API key:

     ```text
     GOOGLE_API_KEY=your-google-api-key
     ```

---

### 4. Running the Application

From the project root:

```bash
streamlit run app.py
```

Then open the URL shown in the terminal (usually `http://localhost:8501`) in your browser.

---

### 5. How It Works

- The app loads data from `data/apartments_tx.csv` into a pandas DataFrame.
- When the user types a question (for example, _“2-bedroom in Austin under $2,000 with a gym”_), the app:
  - Builds a compact text table of the known apartments in Texas.
  - Sends that table plus the user question to the LLM.
  - The LLM generates a natural-language answer, referencing specific apartments where possible.

You can expand the dataset by **adding more rows** to `data/apartments_tx.csv` or replacing it with your own data export.

