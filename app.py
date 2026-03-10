import os
from pathlib import Path
from textwrap import shorten

import google.generativeai as genai
import pandas as pd
import streamlit as st
from dotenv import load_dotenv


@st.cache_resource
def get_llm_model():
    # Always load the .env that sits next to this file,
    # regardless of where Streamlit was started from.
    env_path = Path(__file__).with_name(".env")
    load_dotenv(dotenv_path=env_path, override=False)

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY is not set. Create a .env file or set the environment variable."
        )
    genai.configure(api_key=api_key)
    # Model names from list_models() include the "models/" prefix.
    # Use Gemini 2.5 Flash as requested.
    return genai.GenerativeModel("models/gemini-2.5-flash")


@st.cache_data
def load_apartment_data() -> pd.DataFrame:
    data_path = os.path.join("data", "apartments_tx.csv")
    df = pd.read_csv(data_path)
    # Ensure correct dtypes
    df["bedrooms"] = df["bedrooms"].astype(int)
    df["bathrooms"] = df["bathrooms"].astype(float)
    df["rent"] = df["rent"].astype(int)
    return df


def build_context_table(df: pd.DataFrame, max_rows: int = 15) -> str:
    subset = df.head(max_rows).copy()
    # Build a compact, readable text table for the LLM
    lines = [
        "Below is a table of apartment options in Texas.",
        "Columns: name | city | bedrooms | bathrooms | rent | pet_friendly | parking | amenities | contact_phone",
        "",
    ]
    for _, row in subset.iterrows():
        amenities_short = shorten(str(row["amenities"]), width=60, placeholder="...")
        line = (
            f"{row['name']} | {row['city']} | {row['bedrooms']} | "
            f"{row['bathrooms']} | ${row['rent']} | {row['pet_friendly']} | "
            f"{row['parking']} | {amenities_short} | {row['contact_phone']}"
        )
        lines.append(line)
    return "\n".join(lines)


def answer_question(model, df: pd.DataFrame, question: str) -> str:
    context = build_context_table(df)

    system_prompt = (
        "You are an apartment search assistant for the state of Texas.\n"
        "You must answer ONLY using the information from the provided table of apartments.\n"
        "If you are not sure, say that the information is not available.\n"
        "Always mention the apartment name, city, monthly rent, bedrooms, and a contact phone\n"
        "when recommending options. Prices are per month in USD.\n"
    )

    # Gemini prompt: pass system and user context together
    full_prompt = (
        f"{system_prompt}\n\n"
        f"User question: {question}\n\n"
        f"Apartment data:\n{context}\n\n"
        "Based on this table, answer the user's question in a clear paragraph and, "
        "if relevant, list 1–3 specific apartments that match."
    )

    response = model.generate_content(full_prompt)
    return response.text if hasattr(response, "text") else str(response)


def main() -> None:
    st.set_page_config(
        page_title="Texas Apartments AI",
        page_icon="🏙️",
        layout="centered",
    )

    st.title("Texas Apartments AI")
    st.write(
        "Ask natural-language questions about available apartments in Texas. "
        "The assistant will answer using the built-in sample data."
    )

    with st.sidebar:
        st.header("About")
        st.markdown(
            "- **Scope**: Sample apartments in several Texas cities\n"
            "- **Source**: Local CSV file (`data/apartments_tx.csv`)\n"
            "- **Models**: Uses a Google Gemini LLM to generate answers\n"
        )

    df = load_apartment_data()

    st.subheader("Browse sample data")
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.subheader("Chat with the apartment assistant")
    question = st.text_area(
        "Type your question about apartments in Texas:",
        placeholder="e.g. I want a 2-bedroom in Austin with a gym under $2,000.",
        height=100,
    )

    if st.button("Ask AI") and question.strip():
        with st.spinner("Thinking..."):
            model = get_llm_model()
            try:
                answer = answer_question(model, df, question.strip())
            except Exception as e:
                st.error(f"Error contacting LLM: {e}")
            else:
                st.markdown("**AI Answer:**")
                st.write(answer)


if __name__ == "__main__":
    main()

