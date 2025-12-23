from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.blueprints.main import main_bp
from app.extensions import db
from app.models import Vehicle, ChargingStation, Maintenance

@main_bp.route('/')
def index():
    """Homepage"""
    return render_template('index.html')

@main_bp.route('/vehicles')
@login_required
def vehicles():
    """User's vehicles list"""
    vehicles = Vehicle.query.filter_by(user_id=current_user.id).all()
    return render_template('vehicles.html', vehicles=vehicles)

@main_bp.route('/vehicle/<int:vehicle_id>')
@login_required
def vehicle_detail(vehicle_id):
    """Individual vehicle details"""
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    if vehicle.user_id != current_user.id:
        flash('Access denied', 'danger')
        return redirect(url_for('main.vehicles'))
    return render_template('vehicle_detail.html', vehicle=vehicle)

@main_bp.route('/ar-preview')
def ar_preview():
    """AR vehicle preview"""
    return render_template('ar_preview.html')

@main_bp.route('/cost-simulator')
def cost_simulator():
    """Cost simulator"""
    return render_template('cost_simulator.html')

@main_bp.route('/community')
def community():
    """Community forum"""
    return render_template('community.html')

@main_bp.route('/my-warranties')
@login_required
def my_warranties():
    """User warranties and maintenance records"""
    vehicles = Vehicle.query.filter_by(user_id=current_user.id).all()
    vehicle_ids = [v.id for v in vehicles]
    maintenance_records = Maintenance.query.filter(
        Maintenance.vehicle_id.in_(vehicle_ids)
    ).order_by(Maintenance.scheduled_date.desc()).all()
    
    return render_template('my_warranties.html', 
                          vehicles=vehicles,
                          maintenance_records=maintenance_records)

@main_bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@main_bp.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html')

@main_bp.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')
