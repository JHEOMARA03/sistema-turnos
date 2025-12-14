from channels.generic.websocket import AsyncJsonWebsocketConsumer

class TurnoConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.servicio_id = self.scope['url_route']['kwargs']['servicio_id']
        self.group_name = f'servicio_{self.servicio_id}'
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive_json(self, content):
        # opcional: manejar mensajes desde cliente si quieres
        await self.send_json({'received': content})

    async def turno_actualizado(self, event):
        # este método será invocado cuando backend haga group_send con type 'turno_actualizado'
        await self.send_json(event['data'])
