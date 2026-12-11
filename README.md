# Student AI Mentor

An integrated AI and Machine Learning application built
using Python, FastAPI, RAG, an LLM and scikit-learn.

## Project Overview

Student AI Mentor helps students get answers from college
documents and estimate their expected marks using an ML model.

## Features

- RAG-based college document chatbot
- Answers with source filenames
- Not found response for unrelated questions
- ML regression marks prediction
- FastAPI REST API
- SQLite chat history
- Browser-based chat interface
- Input validation using Pydantic
- Automated API tests using pytest
- Optional Docker support

## Technologies

- Python
- FastAPI
- Scikit-learn
- TF-IDF
- Cosine Similarity
- OpenAI API
- SQLite
- HTML, CSS and JavaScript
- Pytest
- Docker

## Architecture

Browser UI
    |
    v
FastAPI
    |
    |---- RAG Retriever
    |         |
    |         v
    |       LLM
    |
    |---- ML Regression Model
    |
    v
SQLite Database

## Setup

Create a virtual environment:

    py -m venv venv

Activate it:

    venv\Scripts\activate

Install dependencies:

    py -m pip install -r requirements.txt

Create a .env file and add your OpenAI API key.

## Train the ML Model

    py train_model.py

## Start the Application

    py -m uvicorn main:app --reload

## Open the Application

    http://127.0.0.1:8000

## API Documentation

    http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application status |
| POST | /chat | Ask questions |
| POST | /predict | Predict marks |
| GET | /history | Retrieve chat history |

## Run Tests

    py -m pytest -v

## Machine Learning Note

The initial regression model uses synthetic demonstration
data. Replace it with an appropriate real dataset and
evaluate it before using it for actual student decisions.

## Future Improvements

- PDF document support
- User authentication
- FAISS or Chroma vector database
- Student-specific history
- Real student performance dataset
- Deployment to a cloud server