import numpy as np
from app.models import Vehicle

def get_vehicle_recommendation(daily_travel, budget, range_need, usage_type):
    """
    AI-powered recommendation engine using simple ML logic
    In production, use scikit-learn or TensorFlow models
    """
    
    vehicles = [
        {
            'name': 'Ola S1 Pro',
            'price': 129999,
            'range': 181,
            'top_speed': 116,
            'score': 0
        },
        {
            'name': 'Ola S1 Air',
            'price': 99999,
            'range': 101,
            'top_speed': 90,
            'score': 0
        },
        {
            'name': 'Ola S1 X',
            'price': 84999,
            'range': 151,
            'top_speed': 85,
            'score': 0
        }
    ]
    
    # Scoring algorithm
    for vehicle in vehicles:
        score = 0
        
        # Budget match (40% weight)
        if vehicle['price'] <= budget:
            score += 40 * (1 - abs(vehicle['price'] - budget) / budget)
        else:
            score -= 20
        
        # Range match (35% weight)
        if vehicle['range'] >= range_need:
            score += 35
        else:
            score += 35 * (vehicle['range'] / range_need)
        
        # Daily travel suitability (25% weight)
        if daily_travel * 30 <= vehicle['range'] * 20:  # Monthly estimation
            score += 25
        else:
            score += 10
        
        vehicle['score'] = round(score, 2)
    
    # Sort by score
    vehicles.sort(key=lambda x: x['score'], reverse=True)
    
    # Calculate savings
    petrol_price = 105  # Rs per liter
    petrol_mileage = 45  # km per liter
    electricity_cost = 8  # Rs per unit
    ev_efficiency = 1.5  # km per unit
    
    monthly_km = daily_travel * 30
    petrol_cost_monthly = (monthly_km / petrol_mileage) * petrol_price
    ev_cost_monthly = (monthly_km / ev_efficiency) * electricity_cost
    monthly_savings = petrol_cost_monthly - ev_cost_monthly
    yearly_savings = monthly_savings * 12
    
    return {
        'recommended_vehicle': vehicles[0],
        'alternatives': vehicles[1:],
        'savings': {
            'monthly': round(monthly_savings, 2),
            'yearly': round(yearly_savings, 2),
            'co2_saved_kg': round(monthly_km * 0.12 * 12, 2)  # 120g CO2 per km
        }
    }

def predict_battery_lifecycle(battery_capacity, usage_pattern, fast_charge_frequency):
    """
    ML model to predict battery degradation
    Simplified version - use actual ML models in production
    """
    
    # Battery degradation factors
    base_degradation = 0.02  # 2% per year
    fast_charge_penalty = fast_charge_frequency * 0.005
    heavy_usage_penalty = 0.01 if usage_pattern == 'heavy' else 0
    
    total_degradation_rate = base_degradation + fast_charge_penalty + heavy_usage_penalty
    
    years_data = []
    current_capacity = battery_capacity
    
    for year in range(1, 11):  # 10-year prediction
        current_capacity *= (1 - total_degradation_rate)
        years_data.append({
            'year': year,
            'capacity_kwh': round(current_capacity, 2),
            'capacity_percentage': round((current_capacity / battery_capacity) * 100, 1),
            'estimated_range_km': round((current_capacity / battery_capacity) * 181, 0)
        })
    
    return {
        'predictions': years_data,
        'replacement_year': next((d['year'] for d in years_data if d['capacity_percentage'] < 70), 10)
    }
