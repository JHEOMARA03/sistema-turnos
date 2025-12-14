import React, { useEffect, useState } from 'react';
import {
  IonPage,
  IonHeader,
  IonToolbar,
  IonTitle,
  IonContent,
  IonButton,
  IonList,
  IonItem,
  IonLabel,
  IonToast,
  IonLoading,
} from '@ionic/react';

import axios from 'axios';
import { io } from 'socket.io-client';

// URL del servidor (ajústala si tu backend usa otra)
const API_URL = 'http://localhost:8000';
const SOCKET_URL = 'http://localhost:8000';

const SacarTurno: React.FC = () => {
  const [turnos, setTurnos] = useState<any[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [toastMessage, setToastMessage] = useState<string>('');

  useEffect(() => {
    // 1. Cargar turnos al iniciar
    fetchTurnos();

    // 2. Conectar socket
    const socket = io(SOCKET_URL, { transports: ['websocket'] });

    socket.on('connect', () => {
      console.log('Conectado a Socket.IO');
    });

    // Actualización en tiempo real
    socket.on('turno_actualizado', () => {
      fetchTurnos();
    });

    return () => {
      socket.disconnect();
    };
  }, []);

  // Obtener turnos desde la API
  const fetchTurnos = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/turnos/`);
      setTurnos(response.data);
    } catch (err) {
      console.error('Error al obtener turnos:', err);
      setToastMessage('Error al cargar turnos');
    } finally {
      setLoading(false);
    }
  };

  // Reservar turno
  const reservarTurno = async (id: number) => {
    try {
      await axios.post(`${API_URL}/api/turnos/reservar/${id}/`);
      setToastMessage('Turno reservado con éxito');

      fetchTurnos();
    } catch (err) {
      console.error('Error al reservar turno:', err);
      setToastMessage('Error al reservar turno');
    }
  };

  return (
    <IonPage>
      <IonHeader>
        <IonToolbar>
          <IonTitle>Sacar Turno</IonTitle>
        </IonToolbar>
      </IonHeader>

      <IonContent className="ion-padding">

        {loading && <IonLoading isOpen={loading} message="Cargando turnos..." />}

        <IonList>
          {turnos.map((t) => (
            <IonItem key={t.id}>
              <IonLabel>
                Turno {t.numero} - {t.estado}
              </IonLabel>

              {t.estado === 'disponible' && (
                <IonButton onClick={() => reservarTurno(t.id)} slot="end">
                  Reservar
                </IonButton>
              )}
            </IonItem>
          ))}
        </IonList>

        <IonToast
          isOpen={toastMessage !== ''}
          message={toastMessage}
          duration={2000}
          onDidDismiss={() => setToastMessage('')}
        />
      </IonContent>
    </IonPage>
  );
};

export default SacarTurno;
