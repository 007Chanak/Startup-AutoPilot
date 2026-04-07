import math
from sklearn.ensemble import IsolationForest
import numpy as np

class RunwayModel:
    """
    The 'Death Clock' of the startup. 
    Calculates how long the cash lasts based on real and simulated events.
    """
    def __init__(self, current_cash, monthly_fixed_costs, current_revenue):
        self.cash = current_cash
        self.fixed_costs = monthly_fixed_costs
        self.revenue = current_revenue

    def calculate_runway(self, extra_burn=0, extra_revenue=0):
        """
        Logic: Runway = Cash / (Expenses - Revenue)
        We add 'extra' parameters to allow for 'What-If' sliders in Streamlit.
        """
        net_burn = (self.fixed_costs + extra_burn) - (self.revenue + extra_revenue)
        
        # Scenario: Profitable or Break-even
        if net_burn <= 0:
            return float('inf') 
        
        runway_months = self.cash / net_burn
        return round(runway_months, 1)

class UnitEconomicsModel:
    """
    The 'Health Engine'.
    Determines if the business model is actually sustainable per customer.
    """
    def __init__(self, cac, arpu, gross_margin_pct, monthly_churn):
        self.cac = cac # Customer Acquisition Cost
        self.arpu = arpu # Avg Revenue Per User
        self.margin = gross_margin_pct / 100
        self.churn = monthly_churn / 100

    def get_ltv(self): #lifetime Value
        """LTV = (ARPU * Margin) / Churn"""
        if self.churn == 0: return float('inf')
        return round((self.arpu * self.margin) / self.churn, 2)

    def get_ltv_cac_ratio(self):
        """The 'Golden Ratio'. Goal is > 3.0"""
        ltv = self.get_ltv()
        if self.cac == 0: return 0
        return round(ltv / self.cac, 2)

    def get_payback_period(self):
        """Months to recover the cost of getting one customer."""
        monthly_profit_per_user = self.arpu * self.margin
        if monthly_profit_per_user == 0: return float('inf')
        return round(self.cac / monthly_profit_per_user, 1)

class IntelligenceLayer:
    def __init__(self, transaction_data):
        self.data = transaction_data # A list of transaction amounts

    def detect_leaky_buckets(self):
        """Finds unusual spending spikes using Unsupervised ML."""
        if len(self.data) < 5: 
            return "Need more data for ML analysis..."

        # Reshape data for the model
        inputs = [[x] for x in self.data]
        
        # Initialize the Model (Contamination = expected % of anomalies)
        model = IsolationForest(contamination=0.1, random_state=42)
        model.fit(inputs)
        
        # Predict: -1 is an anomaly, 1 is normal
        predictions = model.predict(inputs)
        
        anomalies = [self.data[i] for i, pred in enumerate(predictions) if pred == -1]
        return anomalies

class PredictiveLayer:
    def __init__(self, history):
        self.history = history # List of revenue/amounts from CSV

    def forecast_next_month(self):
        """Uses a linear trend to predict the next data point."""
        if len(self.history) < 4:
            return sum(self.history) / len(self.history) # Default to average
        
        # Create a simple time index [0, 1, 2, 3...]
        x = np.arange(len(self.history))
        y = np.array(self.history)
        
        # Calculate the slope (Trend)
        slope, intercept = np.polyfit(x, y, 1)
        
        # Predict the next point in the series
        prediction = slope * (len(self.history)) + intercept
        return round(max(0, prediction), 2)
    
class AdvisorLayer:
    @staticmethod
    def get_strategic_verdict(runway, ltv_cac, anomalies):
        """Generates a Prescriptive Strategy based on current health."""
        if runway < 6:
            return "🔴 CRITICAL: Survival Mode. Freeze all hiring and cut non-essential spend immediately. Your runway is under 6 months."
        elif ltv_cac < 3.0:
            return "🟡 WARNING: Growth Inefficiency. Your acquisition cost is too high. Optimize marketing unit economics before scaling further."
        elif len(anomalies) > 3:
            return "🟠 RISK: Financial Leakage. Multiple spending spikes detected. Perform a manual audit of 'Cloud' and 'Marketing' categories."
        else:
            return "🟢 HEALTHY: Optimal Operations. You have a strong 'Golden Ratio' and stable runway. Aggressive scaling is recommended."