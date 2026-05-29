# Registro de Pruebas

## PFO 3 — Sistema Distribuido con Sockets

### Servidor y cliente corriendo en paralelo
![pfo3-servidor-cliente](PFO3/image1.png)
Vista dividida: servidor (`servidor_socket.py`) en la terminal izquierda mostrando logs por acción y worker, cliente (`cliente_socket.py`) en la derecha creando una tarea via socket TCP.

### Listar todas las tareas
![pfo3-listar](PFO3/image2.png)
Listado completo de tareas con estado (✓ completada / ○ pendiente) recibido desde el servidor por socket.

### Completar múltiples tareas y ver pendientes
![pfo3-completar-pendientes](PFO3/image3.png)
Completado de las tareas ID 12 y 13 en una sola operación separada por coma, seguido del listado de tareas pendientes actualizado.

---

## Cliente de consola

### Registro de usuario y login
![registro-y-login](image.png)
Registro del usuario "canela" y login exitoso con generación de token JWT.

### Crear tareas y ver pendientes
![crear-tareas-pendientes](image2.png)
Creación de dos tareas ("subir proyecto" ID:9, "avanzar el curso" ID:10) y listado de tareas pendientes con sus IDs.

### Completar tarea y ver todas
![completar-y-ver-todas](image3.png)
Completar la tarea ID:9, visualización de todas las tareas con estado (✔️/❌) y salida del cliente.

---

## Interfaz web

### Registro de usuario
![ui-registro](image4.png)
Registro del usuario "pedro4" con mensaje de confirmación en la UI web.

### Vista "Todas" las tareas
![ui-todas](image5.png)
Vista de todas las tareas: "sacar la basura" marcada como hecha, dos tareas pendientes con botón Completar.

### Vista "Pendientes"
![ui-pendientes](image6.png)
Vista filtrada de tareas pendientes con botón Completar en cada una.
