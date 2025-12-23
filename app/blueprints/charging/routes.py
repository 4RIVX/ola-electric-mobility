from flask import render_template, jsonify, request, flash, redirect, url_for
from flask_login import login_required, current_user
from app.blueprints.charging import charging_bp
from app.models import ChargingStation, ChargingBooking
from app.extensions import db
from datetime import datetime

@charging_bp.route('/')
def index():
    """Charging stations list"""
    stations = ChargingStation.query.filter_by(operational=True).all()
    return render_template('charging_stations.html', stations=stations)


@charging_bp.route('/station/<int:station_id>')
def station_detail(station_id):
    """Individual station details"""
    station = ChargingStation.query.get_or_404(station_id)
    return render_template('station_detail.html', station=station)


@charging_bp.route('/book', methods=['POST'])
@login_required
def book_slot():
    """Book a charging slot"""
    station_id = request.form.get('station_id')
    vehicle_id = request.form.get('vehicle_id')
    
    if not station_id or not vehicle_id:
        flash('Missing required information', 'danger')
        return redirect(url_for('charging.index'))
    
    station = ChargingStation.query.get_or_404(station_id)
    
    if station.available_slots <= 0:
        flash('No slots available at this station', 'danger')
        return redirect(url_for('charging.index'))
    
    try:
        # Create booking
        booking = ChargingBooking(
            user_id=current_user.id,
            vehicle_id=vehicle_id,
            station_id=station_id,
            booking_time=datetime.utcnow(),
            status='pending'
        )
        
        # Decrease available slots
        station.available_slots -= 1
        
        db.session.add(booking)
        db.session.commit()
        
        flash(f'Slot booked successfully at {station.name}!', 'success')
        return redirect(url_for('charging.my_bookings'))
    
    except Exception as e:
        db.session.rollback()
        flash('Booking failed. Please try again.', 'danger')
        print(f"Booking error: {e}")
        return redirect(url_for('charging.index'))


@charging_bp.route('/my-bookings')
@login_required
def my_bookings():
    """User's charging bookings"""
    bookings = ChargingBooking.query.filter_by(
        user_id=current_user.id
    ).order_by(ChargingBooking.booking_time.desc()).all()
    
    return render_template('my_bookings.html', bookings=bookings)


@charging_bp.route('/cancel-booking/<int:booking_id>', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    """Cancel a booking"""
    booking = ChargingBooking.query.get_or_404(booking_id)
    
    if booking.user_id != current_user.id:
        flash('Access denied', 'danger')
        return redirect(url_for('charging.my_bookings'))
    
    if booking.status != 'pending':
        flash('Cannot cancel this booking', 'danger')
        return redirect(url_for('charging.my_bookings'))
    
    try:
        # Increase available slots
        station = ChargingStation.query.get(booking.station_id)
        station.available_slots += 1
        
        # Update booking status
        booking.status = 'cancelled'
        
        db.session.commit()
        flash('Booking cancelled successfully', 'success')
    
    except Exception as e:
        db.session.rollback()
        flash('Cancellation failed', 'danger')
        print(f"Cancellation error: {e}")
    
    return redirect(url_for('charging.my_bookings'))


@charging_bp.route('/api/stations')
def api_stations():
    """API endpoint for stations"""
    stations = ChargingStation.query.filter_by(operational=True).all()
    
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'latitude': s.latitude,
        'longitude': s.longitude,
        'available_slots': s.available_slots,
        'total_slots': s.total_slots,
        'charging_rate': s.charging_rate
    } for s in stations])


@charging_bp.route('/api/nearby')
def api_nearby_stations():
    """Get nearby stations based on location"""
    lat = request.args.get('lat', type=float)
    lon = request.args.get('lon', type=float)
    
    if not lat or not lon:
        return jsonify({'error': 'Location required'}), 400
    
    # For now, return all stations
    # TODO: Implement distance calculation
    stations = ChargingStation.query.filter_by(operational=True).all()
    
    return jsonify([{
        'id': s.id,
        'name': s.name,
        'latitude': s.latitude,
        'longitude': s.longitude,
        'available_slots': s.available_slots,
        'total_slots': s.total_slots,
        'charging_rate': s.charging_rate,
        'distance': 0  # TODO: Calculate actual distance
    } for s in stations])
