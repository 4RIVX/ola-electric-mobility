// AR Viewer JavaScript
let scene, camera, renderer, model;
let currentColor = 'black';

document.addEventListener('DOMContentLoaded', function() {
    // Model selector
    const modelCards = document.querySelectorAll('.model-card');
    modelCards.forEach(card => {
        card.addEventListener('click', function() {
            modelCards.forEach(c => c.classList.remove('active'));
            this.classList.add('active');
            const modelName = this.getAttribute('data-model');
            if (typeof OlaElectric !== 'undefined') {
                OlaElectric.showToast('Loading ' + modelName.toUpperCase(), 'info');
            }
        });
    });
    
    // Color picker
    const colorOptions = document.querySelectorAll('.color-option');
    colorOptions.forEach(option => {
        option.addEventListener('click', function() {
            const color = this.getAttribute('data-color');
            changeColor(color);
        });
    });
    
    // Initialize 3D viewer if canvas exists
    if (document.getElementById('ar-canvas')) {
        initARViewer();
    }
});

function initARViewer() {
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x000000);
    
    camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
    camera.position.z = 5;
    
    const canvas = document.getElementById('ar-canvas');
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
    renderer.setSize(canvas.clientWidth, canvas.clientHeight);
    
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.5);
    scene.add(ambientLight);
    
    const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
    directionalLight.position.set(5, 5, 5);
    scene.add(directionalLight);
    
    createScooterModel();
    animate();
    
    window.addEventListener('resize', onWindowResize);
}

function createScooterModel() {
    const geometry = new THREE.BoxGeometry(2, 1, 3);
    const material = new THREE.MeshPhongMaterial({ color: 0x000000 });
    model = new THREE.Mesh(geometry, material);
    scene.add(model);
}

function changeColor(color) {
    currentColor = color;
    const colorMap = {
        'black': 0x000000,
        'white': 0xffffff,
        'red': 0xe74c3c,
        'blue': 0x3498db,
        'silver': 0xc0c0c0
    };
    
    if (model) {
        model.material.color.setHex(colorMap[color]);
    }
    
    document.querySelectorAll('.color-option').forEach(el => {
        el.classList.remove('active');
    });
    document.querySelector('.color-option[data-color="' + color + '"]').classList.add('active');
}

function animate() {
    requestAnimationFrame(animate);
    
    if (model) {
        model.rotation.y += 0.005;
    }
    
    if (renderer && scene && camera) {
        renderer.render(scene, camera);
    }
}

function onWindowResize() {
    const canvas = document.getElementById('ar-canvas');
    camera.aspect = canvas.clientWidth / canvas.clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(canvas.clientWidth, canvas.clientHeight);
}
