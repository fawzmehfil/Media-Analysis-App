import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2024-02-15-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

def analyze_transcript_with_gpt(transcript, title=""):
    prompt = f"""You are an intelligent system analyzing a transcript from a video titled: "{title}".

Here is the transcript:
\"\"\"
{transcript}
\"\"\"

Please provide:
1. A concise but detailed **description** of what is happening.
2. A **hypothesis** for the purpose or goal of the video.
3. If the video has visual elements that are described, incorporate them.

Respond in Markdown format with **bold headers** for Description and Hypothesis."""

    response = client.chat.completions.create(
        model=deployment_name,
        messages=[
            {"role": "system", "content": "You are an assistant that analyzes video transcripts."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content.strip()


def combine_hypotheses(results):
    combined_prompt = "You are given multiple hypotheses about different parts of a video. Combine them into one coherent hypothesis that explains the full video:\n\n"
    for idx, res in enumerate(results, 1):
        combined_prompt += f"Hypothesis {idx}:\n{res}\n\n"

    combined_prompt += "Now write a single unified hypothesis in Markdown format."

    response = client.chat.completions.create(
        model=deployment_name,
        messages=[
            {"role": "system", "content": "You are a hypothesis synthesizer."},
            {"role": "user", "content": combined_prompt}
        ]
    )
    return response.choices[0].message.content.strip()

def analyze_csv_summary(summary_text):
    prompt = f"""You are a data analyst assistant.

Here is a summary of a CSV file and the regression performed on it:
\"\"\"
{summary_text}
\"\"\"

Write a brief analysis in Markdown explaining:
- What the CSV appears to represent
- What the regression line shows
- Any patterns or trends

Respond in Markdown."""
    
    response = client.chat.completions.create(
        model=deployment_name,
        messages=[
            {"role": "system", "content": "You are an assistant analyzing CSV and regression output."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content.strip()
