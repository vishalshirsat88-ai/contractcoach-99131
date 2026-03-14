ContractCoach - AI-driven contract negotiation and coaching tool

Getting Started

1. Clone the repository
2. Install dependencies by running `pip install -r requirements.txt`
3. Run the application using `gunicorn -w 4 app:app --bind 0.0.0.0:$PORT`
4. Access the application at `http://localhost:$PORT`

Endpoints

* GET / - Returns a welcome message
* POST /negotiate - Simulates contract negotiation
* GET /coach - Provides contract coaching

Environment Variables

* PORT - The port to run the application on (default: 5000)