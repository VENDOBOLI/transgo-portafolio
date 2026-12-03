// -------------------------------------------------
// SERVIDOR TRANSGO - FIRESTORE EN LA NUBE
// -------------------------------------------------

const express = require('express');
const admin = require('firebase-admin');
const cors = require('cors');

// --- CONFIGURACIÓN: Señalar a Firebase dónde está tu JSON ---
// Esto hace que el SDK funcione incluso en Node.js v24
process.env.GOOGLE_APPLICATION_CREDENTIALS = "./transgo-app-1ac43-firebase-adminsdk-fbsvc-a0f0af277e.json";

// Inicializar Firebase (leerá las credenciales del env automáticamente)
const appFirebase = admin.initializeApp();

// Ahora sí, Firestore estará disponible
const db = admin.firestore();
const reservasRef = db.collection('reservas');

const expressApp = express();
expressApp.use(express.json());
expressApp.use(cors());

// ENDPOINT para guardar reserva
expressApp.post('/api/reservas', async (req, res) => {
  try {
    await reservasRef.add({
      ...req.body,
      estado: "pendiente",
      createdAt: admin.firestore.FieldValue.serverTimestamp()
    });
    console.log('✅ Reserva guardada en Firebase Firestore');
    res.json({ message: "Reserva guardada exitosamente en Firebase ✅" });
  } catch (error) {
    console.error('❌ Error al guardar reserva:', error);
    res.status(500).json({ error: error.message });
  }
});

// ENDPOINT para ver reservas
expressApp.get('/api/reservas', async (req, res) => {
  try {
    const snapshot = await reservasRef.get();
    const reservas = [];
    snapshot.forEach(doc => {
      reservas.push({ id: doc.id, ...doc.data() });
    });
    res.json(reservas);
  } catch (error) {
    console.error('❌ Error al leer reservas:', error);
    res.status(500).json({ error: error.message });
  }
});

const PORT = process.env.PORT || 3000;
expressApp.listen(PORT, () => {
  console.log(`🚀 Servidor TransGO corriendo en http://localhost:${PORT}`);
  console.log(`📡 Endpoint POST: http://localhost:${PORT}/api/reservas`);
  console.log(`🗄️ Base de datos: Firebase Firestore (nube gratuita)`);

  // server.js - Versión de prueba mínima
const express = require('express');
const app = express();

app.get('/', (req, res) => {
  res.send('¡Servidor Render activo! Conexión exitosa.');
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log('Servidor Render activo en el puerto', PORT);
});