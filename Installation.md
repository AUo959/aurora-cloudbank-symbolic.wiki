# Installation  

To install Aurora CloudBank Symbolic locally, follow these steps:  

- **Prerequisites**: ensure Python 3.11 or later is installed. It's recommended to use a virtual environment to isolate dependencies.  

- **Clone the repository**: run `git clone https://github.com/AUo959/aurora-cloudbank-symbolic.git` and `cd aurora-cloudbank-symbolic`.  

- **Create a virtual environment** (optional but recommended):  
  - `python3 -m venv venv`  
  - `source venv/bin/activate` (on Unix) or `venv\Scripts\activate` (on Windows).  

- **Install dependencies**: use pip to install the package requirements:  
  - `pip install -r requirements.txt`  

  The project uses optional extras for quantum backends and telemetry modules. To install all optional dependencies, run `pip install -e .[all]`.  

- **Environment configuration**: copy the `.env.template` file to `.env` and adjust environment variables for your deployment (e.g., memory settings, quantum provider tokens, API keys).  

- **Initialize the database and storage** (if using persistent memory): follow the instructions in the Memory System pages to configure storage backends such as Postgres, Redis, or cloud storage.  

- **Verify installation**: run `python -m aurora_api` to start the core API server. You should see logs indicating the API has started and listening on default port 8000.  

- **Explore further**: see the Deployment page for Docker/Kubernetes options, and visit the SDK Usage page for programmatic integration.
