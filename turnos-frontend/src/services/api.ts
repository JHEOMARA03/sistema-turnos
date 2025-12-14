import axios from 'axios';

const API = 'http://localhost:8000/api';

export const getServicios = async () => {
  const res = await axios.get(`${API}/servicios/`);
  return res.data;
};

export const crearTurno = async (servicioId: number) => {
  const res = await axios.post(`${API}/turnos/`, { servicio_id: servicioId });
  return res.data;
};

export const updateTurnoStatus = async (turnoId: number, estado: string) => {
  const res = await axios.post(`${API}/turnos/${turnoId}/set_estado/`, { estado });
  return res.data;
};