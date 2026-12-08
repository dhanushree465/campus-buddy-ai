# CampusBuddy AI – Project Report

## 1. Introduction
CampusBuddy AI is an AI-powered college assistant designed to help students with academic learning, programming, exam preparation, assignments, projects and career guidance.

## 2. Problem Statement
Students often need quick explanations and structured guidance across multiple subjects. CampusBuddy AI provides a single conversational interface for common learning and preparation tasks.

## 3. Objectives
- Provide clear explanations of academic concepts.
- Support beginner and intermediate programming questions.
- Assist with exam revision and study planning.
- Help students understand assignments and project ideas.
- Offer general career and internship preparation guidance.

## 4. Technologies Used
- Python: application logic.
- Streamlit: interactive web interface.
- OpenAI API: natural-language response generation.
- GitHub: source-code version control and hosting workflow.

## 5. System Workflow
1. The student enters a question in the chat interface.
2. The application sends the conversation and assistant instructions to the OpenAI API.
3. The model generates a response.
4. CampusBuddy AI displays the response and retains the conversation in the current session.

## 6. Main Modules
- Academic Assistance
- Programming Assistance
- Exam Preparation
- Assignment and Project Guidance
- Career Guidance

## 7. Security
The API key is read from environment variables or Streamlit secrets. It is not hardcoded in the source code and the local secrets file is excluded from Git.

## 8. Limitations
- Responses require an internet connection and a valid OpenAI API key.
- API usage may incur charges.
- The chatbot does not automatically know private college notices, timetables or student records. Such information must be supplied or connected through an authorized data source.
- AI-generated answers should be checked for accuracy, especially for official or high-stakes decisions.

## 9. Future Enhancements
- Add college-specific FAQs from verified documents.
- Add PDF upload and summarization.
- Add user accounts and persistent chat history.
- Add multilingual responses.
- Add a timetable and deadline reminder module.

## 10. Conclusion
CampusBuddy AI demonstrates how a conversational AI service can be integrated into a student-focused web application to provide accessible academic and career support.
