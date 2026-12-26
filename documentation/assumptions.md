# Project Assumptions

The OpsFlo AI Tool Calling System is developed based on the following assumptions:

1. **Language:** Users provide maintenance requests in English.
2. **AI Provider:** The application uses the Groq API for AI-based tool selection and maintenance report summarization.
3. **API Key:** A valid Groq API key is configured through environment variables.
4. **Currency:** All repair and downtime costs are calculated in Indian Rupees (₹).
5. **Predefined Tools:** The system supports three predefined tools:
   - `calculate_downtime`
   - `estimate_repair_cost`
   - `generate_summary`
6. **Input Validation:** User inputs are validated using Pydantic before function execution.
7. **Maintenance Data:** Users manually provide maintenance information. The application does not directly connect to factory machines or IoT devices.
8. **AI Summary:** Generated maintenance summaries should be reviewed by a human before making important operational decisions.
9. **Internet Connection:** An active internet connection is required for Groq API requests.