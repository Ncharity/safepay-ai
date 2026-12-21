# PROJECT BRIEF: SAFEPAY AI — INTELLIGENT MOBILE MONEY SCAM DETECTION PLATFORM

## 1. Project overview
Develop a professional, full-stack, AI-powered fraud awareness and scam detection application called SafePay AI.

The application will help individuals identify potentially fraudulent mobile money messages, suspicious payment requests, phishing messages, fake promotions and social engineering attempts.

Users should be able to submit text messages or upload screenshots. The application will use machine learning, Natural Language Processing and Large Language Models to analyse the content, identify potential scam indicators, explain the associated risks and recommend appropriate safety measures.

The initial target market is Zambia, particularly users of mobile money services, with future expansion across Africa.

This application will form part of my professional AI engineering and software development portfolio.

**Repository name:** `safepay-ai`

**Tagline:** Think Before You Transact.

## 2. Problem statement
Mobile money users may encounter fraudulent messages, impersonation attempts, fake prize notifications, suspicious payment requests and attempts to obtain confidential information.

Some users may struggle to distinguish legitimate communications from sophisticated social engineering attempts.

Traditional keyword-based detection systems can miss messages that use unfamiliar wording, contextual manipulation or multiple languages.

SafePay AI aims to provide an accessible fraud awareness tool that analyses suspicious communications and helps users make more informed decisions before transferring money or sharing sensitive information.

The application is an independent educational and advisory tool. It must not imply affiliation with banks, mobile money providers or regulatory authorities.

## 3. Project objectives

- Help users recognise potential financial scams.
- Analyse suspicious messages using genuine AI techniques.
- Provide understandable explanations of detected warning signs.
- Improve digital financial literacy.
- Demonstrate practical machine learning and LLM integration.
- Evaluate the accuracy and limitations of AI-powered scam classification.
- Develop an accessible, mobile-friendly application suitable for African users.
- Create a professional and well-documented GitHub portfolio project.

## 4. Target users

- Mobile money customers.
- Small business owners.
- Online shoppers.
- University students.
- Individuals with limited digital financial literacy.
- Community organisations providing fraud awareness education.

## 5. Functional requirements

### 5.1 Message analysis
Allow users to paste suspicious messages into a text input area.

Support:

- SMS messages.
- WhatsApp messages.
- Payment requests.
- Promotional messages.
- Suspicious emails.
- Impersonation messages.
Validate input and handle empty, invalid or excessively long submissions.

### 5.2 Screenshot analysis
Allow users to upload screenshots containing suspicious messages.

Use an OCR or appropriate multimodal AI model to extract visible text.

Display the extracted text for user review before analysis.

Do not automatically store uploaded screenshots or expose personal information.

### 5.3 AI-powered scam classification
Implement a genuine machine learning text classification pipeline.

Research and evaluate suitable approaches, including:

- TF-IDF with Logistic Regression as a baseline.
- Pretrained transformer-based text classification.
- Sentence embeddings with an appropriate classifier.
Use appropriately licensed public datasets and clearly labelled fictional Zambia-specific examples.

Potential classification categories include:

- Advance-fee scams.
- Fake prize notifications.
- Phishing.
- Mobile money impersonation.
- Fake investment promotions.
- Suspicious payment requests.
- Account verification scams.
- Job-related scams.
- Potentially legitimate messages.
- Uncertain or unrecognised messages.
Compare the baseline model with a more advanced approach where practical.

Do not rely entirely on manually programmed keyword rules.

### 5.4 Risk assessment
Generate an understandable risk assessment:

- Low apparent risk.
- Moderate risk.
- High risk.
- Insufficient information.
Explain the factors contributing to the assessment.

If numerical confidence scores are displayed, clearly explain what they represent. Do not present an uncalibrated model score as a verified probability of fraud.

A low-risk result must not be presented as a guarantee that a message is legitimate.

### 5.5 LLM-powered explanations
Integrate an LLM to provide contextual explanations based on the classifier output and message content.

The LLM should explain:

- Potential warning signs.
- Possible scam category.
- Why the message may be suspicious.
- What information the user should independently verify.
- Recommended safety precautions.
Use structured output validation with Pydantic.

Treat submitted messages as untrusted data and protect the LLM against prompt injection.

The LLM must not invent sender identities, claim to have verified transactions or guarantee that a message is fraudulent.

### 5.6 Fraud prevention knowledge base
Build a small Retrieval-Augmented Generation knowledge base containing verified fraud prevention information from relevant official sources.

Investigate guidance from:

- Bank of Zambia.
- Zambia Information and Communications Technology Authority.
- Official mobile money service providers.
- Recognised cybersecurity organisations.
Only include verified guidance and record its source and publication date where available.

The AI should cite relevant knowledge base sources when generating recommendations.

### 5.7 Analysis history
Allow users to optionally save anonymised analysis results.

Display:

- Analysis date.
- Predicted category.
- Risk assessment.
- Detected warning signs.
- User feedback.
Avoid storing raw private messages unless the user explicitly consents.

Provide deletion functionality.

### 5.8 Fraud awareness centre
Create an educational section explaining:

- Common mobile money scams.
- Social engineering.
- Phishing.
- Safe mobile money practices.
- How to verify suspicious payment requests.
- How to protect confidential information.
- How to report suspected fraud through verified official channels.
Do not invent reporting numbers or contact details.

### 5.9 User feedback
Allow users to indicate whether an analysis was helpful or incorrect.

Use feedback to identify potential model improvements.

Do not automatically retrain the model using unverified feedback.

### 5.10 Analytics dashboard
Create an anonymised dashboard showing:

- Total analyses.
- Common predicted scam categories.
- Risk assessment distribution.
- Frequently detected warning signs.
- Analysis trends.
- User feedback statistics.
Clearly label demonstration data and avoid presenting platform predictions as national fraud statistics.

## 6. Technology stack

### Frontend

- React.
- TypeScript.
- Vite.
- Tailwind CSS.
- Lucide icons.
- Recharts.

### Backend

- Python.
- FastAPI.
- Pydantic.
- SQLAlchemy.

### Artificial intelligence

- Scikit-learn.
- Hugging Face Transformers.
- Sentence Transformers where appropriate.
- LangChain.
- A locally runnable or affordable LLM.
- Tesseract OCR or another suitable text extraction model.
- FAISS or Chroma for knowledge retrieval.

### Database

- SQLite for the initial MVP.
- PostgreSQL as a future production upgrade.

### Testing and development

- Pytest.
- Vitest.
- Git.
- GitHub.
- GitHub Actions.
- Docker where appropriate.
Prioritise free and open-source tools. Do not introduce paid APIs without approval.

The core classification functionality should remain usable without a paid LLM service.

## 7. AI processing pipeline
The application should follow this workflow:

1. Receive the submitted message or screenshot.
2. Extract text from screenshots where necessary.
3. Allow users to review extracted text.
4. Remove or redact unnecessary personal information.
5. Preprocess the message.
6. Run the machine learning classifier.
7. Generate a predicted category and model score.
8. Identify potential warning signs.
9. Retrieve relevant verified fraud prevention guidance.
10. Generate a structured explanation using the LLM.
11. Validate the AI output.
12. Display the final assessment and safety recommendations.
13. Collect optional user feedback.

## 8. AI model training and evaluation
Create a reproducible model training pipeline.

Include:

- Dataset acquisition and documentation.
- Data cleaning.
- Label validation.
- Class distribution analysis.
- Training, validation and test splits.
- Baseline model training.
- Model comparison.
- Performance evaluation.
- Error analysis.
- Model versioning.
Evaluate the model using:

- Accuracy.
- Precision.
- Recall.
- F1 score.
- Confusion matrix.
- False positive rate.
- False negative rate.
Prevent data leakage between training and testing datasets.

Pay particular attention to false negatives because missed scams may expose users to financial harm.

Evaluate Zambia-specific examples separately where possible.

Clearly distinguish synthetic test data from genuine locally collected data.

Do not claim real-world effectiveness without appropriate local validation.

## 9. User interface requirements
Build a modern, polished, responsive application that demonstrates professional frontend development skills.

Use the following proposed design system:

- Primary teal: #0D9488.
- Dark navy: #0F172A.
- Background: #F8FAFC.
- White: #FFFFFF.
- Success green: #16A34A.
- Warning amber: #D97706.
- Danger red: #DC2626.
Use Inter or Manrope typography.

Create the following pages:

- Landing page.
- Message analysis dashboard.
- Screenshot analysis page.
- Analysis results page.
- Analysis history.
- Fraud awareness centre.
- Analytics dashboard.
- About the AI model page.
- Privacy and limitations page.
Include responsive layouts, accessible navigation, loading indicators, empty states, meaningful error messages and professional data visualisations.

All implemented buttons and features must function correctly.

Avoid generic template styling and hardcoded analysis results.

## 10. Security, privacy and responsible AI
The application must:

- Never request mobile money PINs, passwords or OTP codes.
- Redact sensitive information where practical.
- Protect uploaded files.
- Validate file types and sizes.
- Secure API keys using environment variables.
- Obtain consent before sending private messages to external AI providers.
- Avoid exposing raw messages in logs.
- Protect against prompt injection.
- Clearly communicate AI limitations.
- Avoid making definitive accusations against individuals.
- Never automatically block accounts or financial transactions.
The application should encourage independent verification through official service provider channels.

## 11. Software architecture
Separate the application into:

- Frontend interface.
- Backend API.
- Authentication services if required.
- Text preprocessing module.
- Screenshot processing module.
- Machine learning classification service.
- LLM explanation service.
- Knowledge retrieval service.
- Database layer.
- Analytics service.
- Testing and evaluation modules.
Keep the AI components modular so models can be replaced or improved independently.

## 12. Documentation requirements
Maintain documentation throughout the development process.

Create:

- README.md
- CHANGELOG.md
- docs/PROJECT_BRIEF.md
- docs/PROBLEM_RESEARCH.md
- docs/ARCHITECTURE.md
- docs/DEVELOPMENT_JOURNAL.md
- docs/DATASET_DOCUMENTATION.md
- docs/AI_MODEL_CARD.md
- docs/MODEL_EVALUATION.md
- docs/API_DOCUMENTATION.md
- docs/TESTING.md
- docs/LEARNING_NOTES.md
- docs/CASE_STUDY.md
- docs/DEPLOYMENT.md
Document actual development activities, technical decisions, challenges, solutions and test results.

The problem research document should contain credible evidence of the problem, existing solutions and identified opportunities.

The AI model card should explain the model's intended use, training data, evaluation results and limitations.

The project case study should distinguish my contributions from AI-assisted development.

Do not fabricate statistics, development experiences or evaluation results.

## 13. Development phases

### Phase 1: Research and machine learning

- Research relevant mobile money fraud challenges.
- Investigate available datasets.
- Select suitable classification categories.
- Build a baseline machine learning model.
- Evaluate initial performance.

### Phase 2: Full-stack development

- Initialise React and FastAPI.
- Implement the analysis API.
- Integrate the trained classifier.
- Build the professional user interface.
- Add results visualisation.

### Phase 3: Advanced AI integration

- Implement screenshot text extraction.
- Integrate the LLM explanation service.
- Build the fraud prevention knowledge base.
- Introduce RAG and structured outputs.

### Phase 4: Testing and publication

- Evaluate model performance.
- Execute backend and frontend tests.
- Review privacy and security.
- Complete documentation.
- Capture screenshots.
- Prepare the GitHub repository.
- Publish after verifying functionality.

## 14. Learning objectives
Through this project, I want to develop practical knowledge of:

- Supervised machine learning.
- Natural Language Processing.
- Text classification.
- Transformer models.
- Optical Character Recognition.
- LLM integration.
- Prompt engineering.
- Retrieval-Augmented Generation.
- Structured AI outputs.
- AI model evaluation.
- Explainable AI.
- REST API development.
- Full-stack software engineering.
- Responsible AI development.
- AI product management.
Explain these concepts throughout development and show how they are applied within the actual application.

## 15. Expected deliverables

- Functional React frontend.
- Working FastAPI backend.
- Reproducible machine learning training pipeline.
- Trained or integrated classification model.
- AI model evaluation report.
- Screenshot processing functionality.
- LLM-generated explanations.
- Verified fraud prevention knowledge base.
- Automated tests.
- Sample demonstration messages.
- Professional README.
- Technical documentation.
- Development journal.
- Portfolio case study.
- Application screenshots.
- GitHub Actions configuration.
- Installation and execution instructions.

## 16. Success criteria
The MVP should be considered successful when:

- Users can submit suspicious messages.
- A genuine machine learning model generates classifications.
- The model has been evaluated on a separate test dataset.
- Users receive understandable risk explanations.
- Uncertain results are handled appropriately.
- The interface displays real backend results.
- Core automated tests pass.
- The application can be installed and executed using the documented instructions.
Advanced functionality should be added only after the core MVP is working.

## 17. Instructions to the coding agent
Act as an experienced AI Engineer, Machine Learning Engineer, Full-Stack Developer, UI/UX Designer and Technical Mentor.

Begin with problem research, dataset investigation and an implementation plan.

Build a genuine machine learning classification system before introducing advanced LLM features.

Do not create a simple keyword checker and present it as a trained AI model.

Explain important algorithms, architecture decisions and model evaluation results throughout development.

Maintain documentation continuously.

Run tests and resolve identified issues before considering the application complete.

Do not invent model accuracy, claim unimplemented functionality or use hardcoded AI responses.

The final application should solve a meaningful problem, demonstrate genuine AI engineering capabilities and be professionally presented on my GitHub account.