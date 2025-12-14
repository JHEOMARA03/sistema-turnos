import React, { useEffect, useState } from 'react';
import { IonPage, IonHeader, IonToolbar, IonTitle, IonContent, IonList, IonItem, IonLabel } from '@ionic/react';
import { io } from 'socket.io-client';

interface Turno {
  id: number;
  numero: number;
  estado: string;
  servicio: { id: number; nombre: string };
}

const SalaEspera: React.FC = () => {
  const [turnos, setTurnos] = useState<Turno[]>([]);
  
  useEffect(() => {
    // Conectar al WebSocket
    const socket = io('http://localhost:8000/ws/turnos/');

    socket.on('connect', () => {
      console.log('Conectado al WebSocket');
    });

    // Escuchar evento de actualización de turnos
    socket.on('turno_actualizado', (data: Turno) => {
      setTurnos(prev => {
        const index = prev.findIndex(t => t.id === data.id);
        if (index >= 0) {
          const updated = [...prev];
          updated[index] = data;
          return updated;
        } else {
          return [...prev, data];
        }
      });
    });

    return () => {
      socket.disconnect();
    };
  }, []);

  return (
    <IonPage>
      <IonHeader>
        <IonToolbar>
          <IonTitle>Sala de Espera</IonTitle>
        </IonToolbar>
      </IonHeader>
      <IonContent className="ion-padding">
        <IonList>
          {turnos.map(turno => (
            <IonItem key={turno.id}>
              <IonLabel>
                {turno.servicio.nombre} - Turno #{turno.numero} ({turno.estado})
              </IonLabel>
            </IonItem>
          ))}
        </IonList>
      </IonContent>
    </IonPage>
  );
};

export default SalaEspera;
