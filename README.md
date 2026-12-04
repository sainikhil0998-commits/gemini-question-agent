# Gemini Question Agent

This project is a FastAPI application that accepts a question, sends it to Google Gemini, and returns the generated answer as JSON.

## What I Built

- I created a `POST /ask` endpoint to accept a question from the user.
- I used a Pydantic model called `AgentRequest` to define the request body.
- I added checks for blank questions and a missing Gemini API key.
- I used the Google Gen AI SDK to send the question to Gemini and return the generated text in an `answer` field.

## How It Works

1. The user sends a JSON request with a `question` field to `POST /ask`.
2. FastAPI reads the request and passes it to `ask_agent()`.
3. The function removes leading and trailing spaces from the question. If the question is blank, the API returns `400 Bad Request`.
4. The function reads `GEMINI_API_KEY` from the environment. If the key is missing, the API returns `503 Service Unavailable`.
5. The function sends the question to Gemini using the `gemini-3.1-flash-lite` model configured in the code.
6. The API reads `response.text` and returns it as JSON.

## Run the Project Locally

Open the VS Code PowerShell terminal in the project folder.

1. Install the dependencies.

   ```powershell
   python -m pip install fastapi uvicorn google-genai
   ```

2. Set your Gemini API key in the terminal. Replace `YOUR_API_KEY` with your own key. Keep the real key out of the source code and README.

   ```powershell
   $env:GEMINI_API_KEY = "YOUR_API_KEY"
   ```

3. Start the app in the same terminal.

   ```powershell
   python -m uvicorn main:app --reload
   ```

   This command assumes your Python file is named `main.py`. If your file has a different name, replace `main` with the filename without `.py`.

## Test in Swagger UI

1. Open [Swagger UI](http://127.0.0.1:8000/docs).
2. Expand `POST /ask` and click **Try it out**.
3. Enter the following JSON and click **Execute**.

   ```json
   {
     "question": "What is the capital of India?"
   }
   ```

Example response. The wording may vary.

```json
{
  "answer": "The capital of India is New Delhi."
}
```