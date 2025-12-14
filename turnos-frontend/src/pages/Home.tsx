import { IonPage, IonHeader, IonToolbar, IonTitle, IonContent, IonButton } from '@ionic/react';
import { useHistory } from 'react-router-dom';

const Home: React.FC = () => {
  const history = useHistory();

  const irASacarTurno = () => {
    history.push('/sacar-turno');
  };

  return (
    <IonPage>
      <IonHeader>
        <IonToolbar>
          <IonTitle>Inicio</IonTitle>
        </IonToolbar>
      </IonHeader>

      <IonContent className="ion-padding">
        <h1>Sistema de Gestión de Turnos</h1>

        <p>Bienvenido. Seleccione una opción:</p>

        <IonButton expand="block" onClick={irASacarTurno}>
          Sacar Turno
        </IonButton>
      </IonContent>
    </IonPage>
  );
};

export default Home;
