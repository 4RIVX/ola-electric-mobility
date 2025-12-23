// Cost Simulator JavaScript
document.addEventListener('DOMContentLoaded', function() {
    const dailyInput = document.getElementById('daily-travel-sim');
    if (dailyInput) {
        dailyInput.addEventListener('input', function() {
            document.getElementById('daily-value').textContent = this.value + ' km';
        });
    }
    
    const calcBtn = document.getElementById('calculate-savings-btn');
    if (calcBtn) {
        calcBtn.addEventListener('click', calculateSavings);
    }
});

function calculateSavings() {
    const dailyTravel = parseFloat(document.getElementById('daily-travel-sim').value) || 30;
    const petrolPrice = parseFloat(document.getElementById('petrol-price').value) || 105;
    const electricityRate = parseFloat(document.getElementById('electricity-rate').value) || 8;
    
    const monthlyKm = dailyTravel * 30;
    const yearlyKm = monthlyKm * 12;
    
    // Petrol calculations
    const petrolMileage = 45; // km per liter
    const monthlyPetrolCost = (monthlyKm / petrolMileage) * petrolPrice;
    const yearlyPetrolCost = monthlyPetrolCost * 12;
    
    // Electric calculations
    const evEfficiency = 1.5; // km per unit
    const monthlyElectricCost = (monthlyKm / evEfficiency) * electricityRate;
    const yearlyElectricCost = monthlyElectricCost * 12;
    
    // Savings
    const monthlySavings = monthlyPetrolCost - monthlyElectricCost;
    const yearlySavings = monthlySavings * 12;
    
    // Environmental impact
    const co2Saved = monthlyKm * 0.12 * 12; // 120g CO2 per km
    
    // ROI
    const vehicleCost = 120000;
    const roiYears = (vehicleCost / yearlySavings).toFixed(1);
    
    // Display results
    document.getElementById('monthly-petrol-cost').textContent = '₹' + monthlyPetrolCost.toFixed(0);
    document.getElementById('monthly-electric-cost').textContent = '₹' + monthlyElectricCost.toFixed(0);
    document.getElementById('monthly-savings').textContent = '₹' + monthlySavings.toFixed(0);
    document.getElementById('yearly-savings').textContent = '₹' + yearlySavings.toFixed(0);
    document.getElementById('co2-saved').textContent = co2Saved.toFixed(0) + ' kg';
    document.getElementById('roi-years').textContent = roiYears + ' years';
    
    document.getElementById('simulator-results').classList.remove('hidden');
}
