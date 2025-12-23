// Charging Stations JavaScript
document.addEventListener('DOMContentLoaded', function() {
    // Book slot functionality
    const bookButtons = document.querySelectorAll('.book-slot-btn');
    bookButtons.forEach(button => {
        button.addEventListener('click', function() {
            const stationId = this.getAttribute('data-station-id');
            bookSlot(stationId);
        });
    });
    
    // Search nearby
    const searchBtn = document.getElementById('search-nearby-btn');
    if (searchBtn) {
        searchBtn.addEventListener('click', searchNearby);
    }
});

function bookSlot(stationId) {
    if (!confirm('Do you want to book a charging slot at this station?')) {
        return;
    }
    
    if (typeof OlaElectric !== 'undefined') {
        OlaElectric.showToast('Booking feature coming soon!', 'info');
    } else {
        alert('Booking feature coming soon!');
    }
}

function searchNearby() {
    const location = document.getElementById('search-location').value;
    if (!location) {
        if (typeof OlaElectric !== 'undefined') {
            OlaElectric.showToast('Please enter a location', 'warning');
        } else {
            alert('Please enter a location');
        }
        return;
    }
    
    if (typeof OlaElectric !== 'undefined') {
        OlaElectric.showToast('Searching for stations near ' + location, 'info');
    } else {
        alert('Searching for stations near ' + location);
    }
}
