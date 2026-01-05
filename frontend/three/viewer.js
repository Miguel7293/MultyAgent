import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { CSS2DRenderer, CSS2DObject } from 'three/addons/renderers/CSS2DRenderer.js';

let scene, camera, renderer, labelRenderer, controls;

// Mapa de colores por tipo de habitación
const roomColors = {
    'Kitchen': 0xffaa00,      // Naranja
    'Bedroom': 0x00aa00,      // Verde
    'Master Bedroom': 0x008800, // Verde oscuro
    'Bathroom': 0x0088ff,     // Azul
    'Living Room': 0xff5555,  // Rojo suave
    'Dining Room': 0xff55aa,  // Rosado
    'Hallway': 0xcccccc,      // Gris
    'default': 0x999999       // Gris oscuro
};

export function initViewer(container) {
    if (renderer) return;

    // 1. Escena y Fondo
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0xf0f0f0);

    // 2. Cámara
    camera = new THREE.PerspectiveCamera(45, container.clientWidth / container.clientHeight, 0.1, 1000);
    camera.position.set(15, 15, 15);

    // 3. Renderizador WebGL (El modelo 3D)
    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setSize(container.clientWidth, container.clientHeight);
    renderer.shadowMap.enabled = true; // Sombras
    container.appendChild(renderer.domElement);

    // 4. Renderizador de Etiquetas (El texto)
    labelRenderer = new CSS2DRenderer();
    labelRenderer.setSize(container.clientWidth, container.clientHeight);
    labelRenderer.domElement.style.position = 'absolute';
    labelRenderer.domElement.style.top = '0px';
    labelRenderer.domElement.style.pointerEvents = 'none'; // Permitir clicks a través del texto
    container.appendChild(labelRenderer.domElement);

    // 5. Controles
    controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;

    // 6. Luces Mejoradas
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.7);
    scene.add(ambientLight);

    const dirLight = new THREE.DirectionalLight(0xffffff, 0.8);
    dirLight.position.set(10, 20, 10);
    dirLight.castShadow = true;
    scene.add(dirLight);

    animate();

    window.addEventListener('resize', () => {
        if (!camera || !renderer) return;
        camera.aspect = container.clientWidth / container.clientHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(container.clientWidth, container.clientHeight);
        labelRenderer.setSize(container.clientWidth, container.clientHeight);
    });
}

function animate() {
    requestAnimationFrame(animate);
    controls.update();
    renderer.render(scene, camera);
    labelRenderer.render(scene, camera);
}

export function loadModel(url) {
    if (!scene) return;

    const loader = new GLTFLoader();

    // Limpiar escena anterior (Modelos y Etiquetas)
    for(let i = scene.children.length - 1; i >= 0; i--) {
        const child = scene.children[i];
        if (child.type === "Group" || child.type === "Mesh") {
            scene.remove(child);
        }
    }
    // Limpiar etiquetas HTML viejas (si quedaron en el DOM)
    const labels = document.querySelectorAll('.room-label');
    labels.forEach(l => l.remove());

    loader.load(url, (gltf) => {
        const model = gltf.scene;

        // Procesar cada habitación (mesh) dentro del modelo
        model.traverse((child) => {
            if (child.isMesh) {
                // 1. Asignar Color
                let color = roomColors['default'];
                for (const [key, val] of Object.entries(roomColors)) {
                    if (child.name.includes(key)) {
                        color = val;
                        break;
                    }
                }
                child.material = new THREE.MeshStandardMaterial({ 
                    color: color, 
                    roughness: 0.5,
                    metalness: 0.1
                });
                child.castShadow = true;
                child.receiveShadow = true;

                // 2. Crear Borde (Wireframe) para que se vea mejor la forma
                const edges = new THREE.EdgesGeometry(child.geometry);
                const line = new THREE.LineSegments(edges, new THREE.LineBasicMaterial({ color: 0x000000 }));
                child.add(line);

                // 3. Crear Etiqueta de Texto
                const div = document.createElement('div');
                div.className = 'room-label';
                div.textContent = child.name;
                div.style.backgroundColor = 'rgba(255, 255, 255, 0.8)';
                div.style.padding = '4px 8px';
                div.style.borderRadius = '4px';
                div.style.fontSize = '12px';
                div.style.fontFamily = 'Arial';
                div.style.border = '1px solid #ccc';

                const label = new CSS2DObject(div);
                label.position.set(0, 0, 0); // En el centro del cubo
                child.add(label);
            }
        });

        scene.add(model);
        
        // Centrar cámara en la casa
        const box = new THREE.Box3().setFromObject(model);
        const center = box.getCenter(new THREE.Vector3());
        controls.target.copy(center);
        camera.position.set(center.x + 15, center.y + 15, center.z + 15);
        
    }, undefined, (error) => console.error(error));
}