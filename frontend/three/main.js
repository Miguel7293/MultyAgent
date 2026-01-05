import { initViewer, loadModel } from './viewer.js';

const container = document.getElementById('3d-container');
initViewer(container); 

// Función para renderizar la tabla de costos
function renderBudgetTable(budgetData) {
    const container = document.getElementById('budget-container');
    container.innerHTML = ''; // Limpiar anterior

    if (!budgetData || !budgetData.material_list) {
        container.innerHTML = '<p>No hay datos de presupuesto disponibles.</p>';
        return;
    }

    // Crear tabla
    const table = document.createElement('table');
    table.className = 'budget-table';

    // Cabecera
    const thead = document.createElement('thead');
    thead.innerHTML = `
        <tr>
            <th>Material / Ítem</th>
            <th>Costo Estimado (${budgetData.currency})</th>
        </tr>
    `;
    table.appendChild(thead);

    // Cuerpo
    const tbody = document.createElement('tbody');
    let totalCalculated = 0;

    budgetData.material_list.forEach(item => {
        const row = document.createElement('tr');
        // Formatear dinero (ej: 12,050)
        const formattedCost = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(item.cost);
        
        row.innerHTML = `
            <td>${item.item.charAt(0).toUpperCase() + item.item.slice(1)}</td>
            <td>${formattedCost}</td>
        `;
        tbody.appendChild(row);
        totalCalculated += item.cost;
    });

    // Fila de Total
    const tfoot = document.createElement('tfoot');
    const formattedTotal = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(budgetData.total_cost);
    tfoot.innerHTML = `
        <tr>
            <td><strong>TOTAL</strong></td>
            <td><strong>${formattedTotal}</strong></td>
        </tr>
    `;
    table.appendChild(tbody);
    table.appendChild(tfoot);

    container.appendChild(table);
}

document.getElementById('designForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const loading = document.getElementById('loading');
    const results = document.getElementById('results');
    const btn = document.getElementById('generateBtn');
    
    loading.style.display = 'block';
    results.style.display = 'none';
    btn.disabled = true;

    const inputData = {
        target_audience: "Familia", 
        plot_type: "Urbano",
        plot_location: document.getElementById('location').value,
        family_size: parseInt(document.getElementById('familySize').value),
        architectural_style: document.getElementById('style').value,
        design_preferences: "Moderno",
        x: 15, y: 20,
        polygon: [{x:0, y:0}, {x:15, y:0}, {x:15, y:20}, {x:0, y:20}]
    };

    try {
        const response = await fetch('/generate-design', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(inputData)
        });

        if (!response.ok) throw new Error('Error en el servidor');

        const result = await response.json();
        
        loading.style.display = 'none';
        results.style.display = 'block';
        btn.disabled = false;

        // 1. Renderizar la Tabla de Costos (MEJORA VISUAL)
        renderBudgetTable(result.data.construction_budget);

        // 2. Cargar el Modelo 3D
        if (result.model_url) {
            loadModel(result.model_url);
        } else {
            alert("No se pudo generar el modelo 3D.");
        }

    } catch (error) {
        console.error(error);
        loading.style.display = 'none';
        btn.disabled = false;
        alert('Error: ' + error.message);
    }
});