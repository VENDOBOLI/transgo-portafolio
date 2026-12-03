// SERVIDOR TRANSGO - FIRESTORE CON NODE
// -------------------------------------------------

const express = require('express');
const admin = require('firebase-admin');
const cors = require('cors');

const app = express();
app.use(express.json());
app.use(cors);

// --- INICIALIZACIÓN CON TU ARCHIVO JSON ---
// Este archivo debe estar en la misma carpeta que este server.js
const serviceAccount = require("./transgo-app-1ac43-firebase-adminsdk-fbsvc-a0f0af277e.json");

admin.initializeApp({
  credential: admin.credential.cert(serviceAccount)
});

// Ahora sí, Firestore está disponible
const db = admin.firestore();
const reservasRef = db.collection('reservas');

// ENDPOINT PARA GUARDAR UNA RESERVA
app.post('/api/reservas', async (req, res) => {
  try {
    await reservasRef.add({
      ...req.body,
      estado: "pendiente",
      createdAt: admin.firestore.FieldValue.serverTimestamp()
    });
    console.log('✅ Reserva guardada en Firebase');
    res.json({ message: "Reserva guardada exitosamente en Firebase ✅" });
  } catch (error) {
    console.error('❌ Error al guardar reserva:', error);
    res.status(500).json({ error: error.message });
  }
});

// ENDPOINT PARA VER TODAS LAS RESERVAS
app.get('/api/reservas', async (req, res) => {
  try {
    const snapshot = await reservasRef.get();
    const reservas = [];
    snapshot.forEach(doc => {
      reservas.push({ id: doc.id, ...doc.data() });
    });
    res.json(reservas);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// INICIAR SERVIDOR
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`🚀 Servidor TransGO corriendo en el puerto ${PORT}`);
  console.log(`📡 Endpoint POST: http://localhost:${PORT}/api/reservas`);
  console.log(`🗄️ Base de datos: Firebase Firestore (nube gratuita)`);