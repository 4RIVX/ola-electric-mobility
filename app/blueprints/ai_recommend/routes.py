from flask import render_template, request, jsonify, flash, redirect, url_for
from app.blueprints.ai_recommend import ai_recommend_bp

@ai_recommend_bp.route('/')
def index():
    """AI Recommendation page"""
    return render_template('ai_recommend.html')

@ai_recommend_bp.route('/recommend', methods=['POST'])
def recommend():
    """Process AI recommendation"""
    try:
        budget = int(request.form.get('budget', 130000))
        daily_travel = int(request.form.get('daily_travel', 30))
        usage_type = request.form.get('usage_type', 'commute')
        speed_preference = request.form.get('speed_preference', 'balanced')
        charging_access = request.form.get('charging_access', 'home')
        
        # AI recommendation logic based on user inputs
        recommendation = None
        
        if budget >= 140000:
            if speed_preference == 'performance' or daily_travel > 100:
                recommendation = {
                    'model': 'Ola S1 Pro',
                    'price': 149999,
                    'range': 181,
                    'top_speed': 116,
                    'battery': 3.97,
                    'reason': f'Perfect for performance lovers! With your budget of ₹{budget:,} and {daily_travel}km daily travel, the S1 Pro offers the best range (181km) and top speed (116 km/h). Ideal for {usage_type} usage with {charging_access} charging.'
                }
            else:
                recommendation = {
                    'model': 'Ola S1 Pro',
                    'price': 149999,
                    'range': 181,
                    'top_speed': 116,
                    'battery': 3.97,
                    'reason': f'Best overall choice! Your budget of ₹{budget:,} allows for the premium S1 Pro with superior range and performance. Perfect for {daily_travel}km daily commute.'
                }
        
        elif budget >= 100000 and budget < 140000:
            if daily_travel <= 80 and speed_preference != 'performance':
                recommendation = {
                    'model': 'Ola S1 Air',
                    'price': 119999,
                    'range': 101,
                    'top_speed': 90,
                    'battery': 2.98,
                    'reason': f'Great value for money! Your budget of ₹{budget:,} fits perfectly with the S1 Air. With {daily_travel}km daily travel, the 101km range is sufficient. Balanced performance for {usage_type} use.'
                }
            else:
                recommendation = {
                    'model': 'Ola S1 X',
                    'price': 99999,
                    'range': 151,
                    'top_speed': 85,
                    'battery': 3.0,
                    'reason': f'Best range in your budget! At ₹{budget:,}, the S1 X offers 151km range - perfect for your {daily_travel}km daily needs. Excellent for {usage_type} with reliable performance.'
                }
        
        else:  # budget < 100000
            recommendation = {
                'model': 'Ola S1 X',
                'price': 89999,
                'range': 151,
                'top_speed': 85,
                'battery': 3.0,
                'reason': f'Best budget option! At ₹{budget:,}, the S1 X offers incredible value with 151km range. Perfect for your {daily_travel}km daily travel and {usage_type} usage. Great starting point for EV ownership!'
            }
        
        # Add savings calculation
        monthly_petrol_cost = (daily_travel * 30 / 45) * 105  # 45 km/liter, ₹105/liter
        monthly_electric_cost = (daily_travel * 30 / 1.5) * 8  # 1.5 km/unit, ₹8/unit
        monthly_savings = monthly_petrol_cost - monthly_electric_cost
        
        recommendation['monthly_savings'] = round(monthly_savings)
        recommendation['yearly_savings'] = round(monthly_savings * 12)
        
        return render_template('ai_recommend.html', recommendation=recommendation)
    
    except Exception as e:
        flash('Error processing recommendation. Please try again.', 'danger')
        print(f"AI Recommend error: {e}")
        return redirect(url_for('ai_recommend.index'))
