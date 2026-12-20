I Content Generator 
An AI-powered content generation application built using Python, Streamlit, and Google Gemini API. It generates blog posts and social media captions based on
user-provided topics, tone, and content length.

--- Features

Generate blog posts and social media captions.
Choose different writing tones, such as Professional, Friendly, Creative, and Informative.
Select content length: Short, Medium, or Long.
Display generated content with word and character counts.
Validate empty inputs and handle API errors.

---Architecture & Workflow

The application follows a modular architecture, where each Python file handles a specific responsibility.
Application Flow:
User Input: The user enters a topic and selects content type, tone, and length through the Streamlit interface.
Input Validation: The application checks whether the required topic has been provided.
Prompt Engineering (prompts.py): Creates structured prompts based on the user's selected preferences.
Gemini Integration (gemini_client.py): Sends the generated prompt to the Google Gemini API and receives AI-generated content.
Content Processing (content_processor.py): Processes the generated text and calculates word and character counts.
Output Display (app.py): Displays the generated content and its statistics through the Streamlit interface.

----Workflow:
User Input → Input Validation → Prompt Engineering → Gemini API → Content Processing → Generated Output
