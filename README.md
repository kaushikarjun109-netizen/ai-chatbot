# Manufacturing Data Chatbot

A Django-based chatbot prototype that answers questions about manufacturing operations using data stored in an SQLite database.

## Overview

The Manufacturing Data Chatbot provides a simple interface for querying production data, defective units, defect rates, machine downtime, and registered machines.

It is designed as a proof of concept for exploring how conversational interfaces can make manufacturing data easier to access.

## Features

* **Production Analytics:** Retrieve total production across recorded data or for a specific date.
* **Defect Analysis:** Calculate the overall defect rate and total defective units.
* **Downtime Monitoring:** Retrieve total recorded machine downtime.
* **Machine Information:** List registered machines.
* **Sample Dataset:** Generate synthetic manufacturing data for development and testing.
* **Web Interface:** Interact with the chatbot through a browser.

## Technology Stack

* Python
* Django
* SQLite
* HTML, CSS, and JavaScript

## Dataset

The development dataset contains synthetic manufacturing records:

* 20 machines
* 5,000 production records
* 500 downtime records

These records are generated for demonstration and testing purposes and do not represent real factory data.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/kaushikarjun109-netizen/ai-chatbot.git
cd ai-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

Install Django:

```bash
python -m pip install Django
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Generate sample data

```bash
python manage.py generate_data
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the following address in your browser:

`http://127.0.0.1:8000/`

## Example Questions

* What is the total production?
* What is the defect rate?
* How many defective units are there?
* What is the total downtime?
* Which machines are registered?
* What was the production on 20 October 2026?

## Current Limitations

This project is an early proof of concept. The chatbot currently uses predefined keyword matching to identify questions and retrieve database information. It does not yet use a large language model (LLM).

## Future Improvements

* Natural-language question understanding
* Machine-specific production and downtime analysis
* Interactive charts and data visualizations
* Improved input validation and automated tests
* Integration with an AI/LLM service
* Deployment to a public hosting platform

## Author

Arjun Kaushik

## License

This project is currently intended for educational and demonstration purposes.
