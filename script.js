// Script para conexión con el backend Node.js y Firebase
document.getElementById('reservationForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    // 1. Capturamos los datos usando el API nativo FormData
    const formData = new FormData(document.getElementById('reservationForm'));
    const data = Object.fromEntries(formData);
    data.estado = "pendiente"; // Estado por defecto

    // 2. Mostramos estado de carga
    const btn = document.querySelector('.btn-submit');
    const originalText = btn.innerText;
    btn.innerText = "Guardando...";
    btn.disabled = true;

    try {
        // 3. Enviamos los datos a tu backend en Node.js
        const response = await fetch('https://transgo-portafolio.onrender.com/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();
        
        // 4. Mostramos el resultado
        alert(result.message || "¡Reserva guardada exitosamente!");
        document.getElementById('reservationForm').reset();
        btn.innerText = originalText;
        btn.disabled = false;

    } catch (error) {
        console.error('Error:', error);
        alert('Error al conectar con el servidor. Asegúrate de que el Node.js esté corriendo en http://localhost:3000.');
        btn.innerText = originalText;
        btn.disabled = false;
    }
});
