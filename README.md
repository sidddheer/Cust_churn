# 🔮 Customer Churn Prediction Dashboard

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📖 Overview
This application serves as a user-friendly frontend interface for a Machine Learning model designed to predict customer churn. Built with **Streamlit**, it allows users to input customer demographic and account details, which are then sent to a **FastAPI** backend for real-time processing and prediction.

The goal is to help businesses identify at-risk customers and take proactive retention measures.

---

## 🚀 Key Features
* **Interactive Form:** Easy-to-use input fields for all relevant customer data points.
* **Real-Time Predictions:** Instant feedback on whether a customer is likely to churn.
* **REST API Integration:** Seamlessly communicates with a deployed FastAPI model.
* **Data Validation:** Constraints on numerical inputs (e.g., Tenure, Monthly Charges) to ensure accurate predictions.

---
## 🏗️ System Architecture

The application follows a decoupled client-server architecture:

```mermaid
graph LR
    User((👤 User)) -->|1. Enters Data| UI[Streamlit Frontend]
    
    subgraph Backend System
        UI -->|2. POST Request JSON| API{FastAPI Server}
        API -->|3. Preprocessing| Model[🤖 ML Model]
        Model -->|4. Prediction Probability| API
    end
    
    API -->|5. Return Response| UI
    UI -->|6. Display Result| User

    style UI fill:#ff4b4b,stroke:#333,stroke-width:2px,color:white
    style API fill:#009688,stroke:#333,stroke-width:2px,color:white
    style Model fill:#2496ed,stroke:#333,stroke-width:2px,color:white
```
## 🛠️ Tech Stack
| Component | Technology | Description |
| :--- | :--- | :--- |
| **Frontend** | Streamlit | Interactive web interface for data input. |
| **Backend** | FastAPI | Hosts the ML model and exposes prediction endpoints. |
| **Model** | Scikit-Learn | (Implied) The underlying classification model. |
| **Container** | Docker | Containerization for consistent deployment. |

---

## 📊 Data Inputs
The application accepts the following customer details to generate a prediction:

### 👤 Demographics
* **Gender:** Male/Female
* **Senior Citizen:** Yes/No
* **Partner:** Yes/No
* **Dependents:** Yes/No

### 📡 Services
* **Phone Service:** Single/Multiple Lines
* **Internet Service:** DSL, Fiber Optic, or None
* **Add-ons:** Online Security, Online Backup, Device Protection, Tech Support
* **Streaming:** TV, Movies

### 💳 Account Information
* **Contract Type:** Month-to-month, One year, Two year
* **Tenure:** Duration of service (in months)
* **Payment Method:** Electronic check, Mailed check, Bank transfer, Credit card
* **Billing:** Paperless Billing, Monthly Charges, Total Charges

---

## 💻 How to Run Locally

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/Cust_churn.git](https://github.com/your-username/Cust_churn.git)
    cd Cust_churn
    ```

2.  **Install dependencies:**
    ```bash
    pip install streamlit requests
    ```

3.  **Run the Streamlit App:**
    ```bash
    streamlit run streamlit_app.py
    ```

> **Note:** Ensure your backend API is running locally on `http://127.0.0.1:8000` or update the `api_url` variable in the script to point to your deployed backend.

---

## 📷 Screenshots
*(Add a screenshot of your Streamlit interface here)*
