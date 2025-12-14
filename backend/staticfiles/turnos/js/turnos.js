const servicioId = 1;
const wsUrl = `ws://localhost:8000/ws/turnos/${servicioId}/`;

const socket = new WebSocket(wsUrl);

socket.onopen = function () {
    document.getElementById("status").innerText = "Conectado ✓";
};

socket.onmessage = function (event) {
    const data = JSON.parse(event.data);
    document.getElementById("mensaje").innerText = "Nuevo mensaje: " + data.message;
};

socket.onerror = function () {
    document.getElementById("status").innerText = "Error al conectar ❌";
};

socket.onclose = function () {
    document.getElementById("status").innerText = "Conexión cerrada ⚠️";
};
