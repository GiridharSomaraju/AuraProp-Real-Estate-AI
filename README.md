# AuraProp: AI-Driven Real Estate Valuation & Market Analytics 🏠

An advanced data science and machine learning application that predicts urban residential housing prices in Bangalore. Built with a responsive multipage web architecture, this platform leverages predictive modeling to decode real estate valuations.

---

## 🚀 Proposed Startup Concept: LocusAI Insights
**LocusAI Insights** is a conceptual real estate intelligence startup aimed at bringing transparency to the property market. By shifting away from traditional broker dependencies, the startup leverages machine learning to offer instantly calculable, data-driven real estate valuations for home buyers, sellers, and property investors.

---

## ✨ Key Project Features
* **Smart Price Estimator:** Delivers immediate, highly targeted market predictions across major urban locations using active features like Square Footage, BHK count, and Bathroom availability.
* **Interactive Dashboard (Multipage Layout):** Built using an advanced multipage layout that separates the core **Predictor Engine** from descriptive **Market Analytics**.
* **Dynamic Plotly Visualizations:** Includes real-time interactive charts tracking price-per-square-foot metrics and overall volume distributions.
* **Algorithmic Outlier Clean-up:** Features custom pipeline logic to automatically scrub erratic, corrupted entries (e.g., misaligned square footage ratios) to boost prediction reliability.

---

## 🛠️ System Architecture & Tech Stack
* **Language:** Python
* **Web UI Framework:** Streamlit (Multipage Structure)
* **Data Pipelines & Manipulation:** Pandas, NumPy
* **Machine Learning Engine:** Scikit-Learn (Linear Regression)
* **Interactive Graphs:** Plotly Express

---

## ⚙️ How to Setup and Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/AuraProp-Real-Estate-AI.git](https://github.com/YOUR_USERNAME/AuraProp-Real-Estate-AI.git)
   cd AuraProp-Real-Estate-AI

2. Install the required dependencies:

    ```bash
    pip install -r requirements.txt


3. **Download the Dataset:**
   Place the `Bengaluru_House_Data.csv` file from Kaggle directly into the root folder.

4. **Launch the web application:**
   ```bash
   streamlit run app.py

### 2. How to Run It inside VS Code Terminal

To see your pages and beautiful UI live locally, make sure you are in the project folder and type this command directly into your VS Code terminal:

```bash
streamlit run app.py