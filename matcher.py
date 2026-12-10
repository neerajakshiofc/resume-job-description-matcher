
import json
import os

import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import types
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from prompts import (
    build_matching_prompt,
    build_section_analysis_prompt,
    build_comparison_prompt,
    build_cover_letter_prompt,
    build_resume_rewrite_prompt,
    build_full_resume_prompt,
)

# Load environment variables
load_dotenv()

# Gemini configuration
API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client(api_key=API_KEY) if API_KEY else None

# Local semantic similarity model
model = SentenceTransformer("all-MiniLM-L6-v2")


def call_gemini(prompt: str, max_tokens: int = 2048,
                json_mode: bool = False) -> str:

    if client is None:
        raise ValueError(
            "GEMINI_API_KEY not found. Please add it to your .env file."
        )

    config = types.GenerateContentConfig(
        max_output_tokens=max_tokens,
        temperature=0.2,
        response_mime_type="application/json" if json_mode else "text/plain"
    )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=config
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response. Try again.")

    return response.text.strip()


def parse_json_response(raw: str) -> dict:

    raw = raw.strip()

    if raw.startswith("```"):
        raw = raw.split("```", 1)[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    return json.loads(raw)


def get_relevant_resume_chunks(
    resume_text: str,
    job_description: str,
    top_k: int = 10
) -> str:

    chunks = [
        c.strip()
        for c in resume_text.split("\n")
        if len(c.strip()) > 30
    ]

    if not chunks:
        return resume_text

    jd_embedding = model.encode([job_description])
    chunk_embeddings = model.encode(chunks)

    scores = cosine_similarity(
        jd_embedding,
        chunk_embeddings
    )[0]

    top_indices = np.argsort(scores)[::-1][:top_k]

    top_chunks = [chunks[i] for i in sorted(top_indices)]

    return "\n".join(top_chunks)


def analyze_match(job_description: str, resume_text: str) -> dict:

    relevant_resume = get_relevant_resume_chunks(
        resume_text, job_description
    )

    prompt = build_matching_prompt(
        job_description, relevant_resume
    )

    raw = call_gemini(prompt, 1024, json_mode=True)

    return parse_json_response(raw)


def analyze_sections(job_description: str, resume_text: str) -> dict:

    relevant_resume = get_relevant_resume_chunks(
        resume_text, job_description
    )

    prompt = build_section_analysis_prompt(
        job_description, relevant_resume
    )

    raw = call_gemini(prompt, 2048, json_mode=True)

    return parse_json_response(raw)


def compare_resumes(job_description: str, resumes: list[dict]) -> dict:

    processed = []

    for r in resumes:
        relevant_text = get_relevant_resume_chunks(
            r["text"], job_description
        )

        processed.append({
            "name": r["name"],
            "text": relevant_text
        })

    prompt = build_comparison_prompt(
        job_description, processed
    )

    raw = call_gemini(prompt, 2048, json_mode=True)

    return parse_json_response(raw)


def generate_cover_letter(job_description: str, resume_text: str) -> str:

    relevant_resume = get_relevant_resume_chunks(
        resume_text, job_description
    )

    prompt = build_cover_letter_prompt(
        job_description, relevant_resume
    )

    return call_gemini(prompt, 1024)


def generate_resume_rewrite(job_description: str, resume_text: str) -> dict:

    relevant_resume = get_relevant_resume_chunks(
        resume_text, job_description
    )

    prompt = build_resume_rewrite_prompt(
        job_description, relevant_resume
    )

    raw = call_gemini(prompt, 2048, json_mode=True)

    return parse_json_response(raw)


def generate_full_resume(job_description: str, resume_text: str) -> str:

    prompt = build_full_resume_prompt(
        job_description, resume_text
    )

    return call_gemini(prompt, 4096)
