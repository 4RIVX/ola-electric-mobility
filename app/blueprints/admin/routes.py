from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from functools import wraps
from app.blueprints.admin import admin_bp
from app.models import User, Vehicle, ChargingStation, Maintenance, Telemetry
from app.extensions import db
from datetime import datetime, timedelta
from sqlalchemy import func

def admin_required(f):
    """Decorator to require admin access"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('Admin access required', 'danger')
            return redirect(url_for('main.index'))
        return f(*args, **kwargs)
    return decorated_function


@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """Admin dashboard"""
    # Get statistics
    total_users = User.query.count()
    total_vehicles = Vehicle.query.count()
    total_stations = ChargingStation.query.count()
    total_blockchain_records = Maintenance.query.filter(
        Maintenance.blockchain_hash.isnot(None)
    ).count()
    
    # Active users (logged in last 30 days)
    since = datetime.utcnow() - timedelta(days=30)
    daily_active_users = User.query.filter(
        User.last_login >= since
    ).count()
    
    # New users this month
    month_start = datetime.utcnow().replace(day=1, hour=0, minute=0, second=0)
    new_users = User.query.filter(
        User.created_at >= month_start
    ).count()
    
    # Latest users
    latest_users = User.query.order_by(
        User.created_at.desc()
    ).limit(5).all()
    
    # Vehicle distribution
    vehicle_distribution = db.session.query(
        Vehicle.model_name,
        func.count(Vehicle.id)
    ).group_by(Vehicle.model_name).all()
    
    # Active bookings (placeholder)
    active_bookings = 0
    
    return render_template('admin_dashboard.html',
                          total_users=total_users,
                          total_vehicles=total_vehicles,
                          total_stations=total_stations,
                          total_blockchain_records=total_blockchain_records,
                          daily_active_users=daily_active_users,
                          active_bookings=active_bookings,
                          new_users=new_users,
                          latest_users=latest_users,
                          vehicle_distribution=vehicle_distribution)


@admin_bp.route('/users')
@login_required
@admin_required
def users():
    """Manage users"""
    page = request.args.get('page', 1, type=int)
    users = User.query.order_by(User.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    return render_template('admin/users.html', users=users)


@admin_bp.route('/vehicles')
@login_required
@admin_required
def vehicles():
    """Manage vehicles"""
    page = request.args.get('page', 1, type=int)
    vehicles = Vehicle.query.order_by(Vehicle.purchase_date.desc()).paginate(
        page=page, per_page=20, error_out=False
    )
    return render_template('admin/vehicles.html', vehicles=vehicles)


@admin_bp.route('/charging-stations')
@login_required
@admin_required
def charging_stations():
    """Manage charging stations"""
    stations = ChargingStation.query.all()
    return render_template('admin/charging_stations.html', stations=stations)


@admin_bp.route('/add-station', methods=['GET', 'POST'])
@login_required
@admin_required
def add_station():
    """Add new charging station"""
    if request.method == 'POST':
        try:
            station = ChargingStation(
                name=request.form.get('name'),
                latitude=float(request.form.get('latitude')),
                longitude=float(request.form.get('longitude')),
                total_slots=int(request.form.get('total_slots')),
                available_slots=int(request.form.get('total_slots')),
                charging_rate=float(request.form.get('charging_rate')),
                operational=True
            )
            db.session.add(station)
            db.session.commit()
            flash('Charging station added successfully!', 'success')
            return redirect(url_for('admin.charging_stations'))
        except Exception as e:
            db.session.rollback()
            flash('Failed to add station', 'danger')
            print(f"Add station error: {e}")
    
    return render_template('admin/add_station.html')


@admin_bp.route('/maintenance')
@login_required
@admin_required
def maintenance():
    """Maintenance records"""
    records = Maintenance.query.order_by(
        Maintenance.scheduled_date.desc()
    ).limit(50).all()
    return render_template('admin/maintenance.html', records=records)


@admin_bp.route('/analytics')
@login_required
@admin_required
def analytics():
    """Analytics dashboard"""
    # Get various metrics
    total_distance = db.session.query(
        func.sum(Telemetry.distance_traveled)
    ).scalar() or 0
    
    # Average battery usage
    avg_battery = db.session.query(
        func.avg(Telemetry.battery_percentage)
    ).scalar() or 0
    
    return render_template('admin/analytics.html',
                          total_distance=total_distance,
                          avg_battery=avg_battery)


@admin_bp.route('/toggle-admin/<int:user_id>', methods=['POST'])
@login_required
@admin_required
def toggle_admin(user_id):
    """Toggle user admin status"""
    user = User.query.get_or_404(user_id)
    
    if user.id == current_user.id:
        flash('Cannot modify your own admin status', 'danger')
        return redirect(url_for('admin.users'))
    
    user.is_admin = not user.is_admin
    db.session.commit()
    
    flash(f'Admin status updated for {user.username}', 'success')
    return redirect(url_for('admin.users'))
