from celery import shared_task

@shared_task
def tarea_prueba():
    print("Celery funciona correctamente")
    return "Tarea completada"
