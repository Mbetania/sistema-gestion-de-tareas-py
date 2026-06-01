import socket
import json

HOST = '127.0.0.1'
PORT = 9000


def enviar(data: dict) -> dict:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(json.dumps(data).encode() + b'\n')
        respuesta = b''
        while True:
            chunk = s.recv(4096)
            if not chunk:
                break
            respuesta += chunk
            if b'\n' in respuesta:
                break
    return json.loads(respuesta.decode().strip())


def crear_tarea():
    desc = input('Descripción de la tarea: ')
    r = enviar({'action': 'crear', 'descripcion': desc, 'usuario_id': 1})
    print('→', r.get('mensaje', r.get('error')))


def listar_tareas():
    r = enviar({'action': 'listar'})
    if r.get('ok'):
        tareas = r['tareas']
        if not tareas:
            print('No hay tareas.')
            return
        for t in tareas:
            estado = '✓' if t['completada'] else '○'
            print(f"  [{t['id']}] {estado} {t['descripcion']}")
    else:
        print('Error:', r.get('error'))


def ver_pendientes():
    r = enviar({'action': 'pendientes'})
    if r.get('ok'):
        tareas = r['tareas']
        if not tareas:
            print('No hay tareas pendientes.')
            return
        for t in tareas:
            print(f"  [{t['id']}] {t['descripcion']}")
    else:
        print('Error:', r.get('error'))


def completar_tarea():
    entrada = input('ID/s de tarea a completar (separados por coma): ')
    ids = [x.strip() for x in entrada.split(',') if x.strip().isdigit()]
    if not ids:
        print('ID inválido.')
        return
    for tid in ids:
        r = enviar({'action': 'completar', 'id': int(tid)})
        print('→', r.get('mensaje', r.get('error')))


def menu():
    print(f'Cliente conectando a {HOST}:{PORT}')
    while True:
        print('\n1. Crear tarea')
        print('2. Listar todas las tareas')
        print('3. Ver tareas pendientes')
        print('4. Completar tarea')
        print('5. Salir')
        op = input('Opción: ')
        if op == '1':
            crear_tarea()
        elif op == '2':
            listar_tareas()
        elif op == '3':
            ver_pendientes()
        elif op == '4':
            completar_tarea()
        elif op == '5':
            break
        else:
            print('Opción inválida.')


if __name__ == '__main__':
    try:
        menu()
    except KeyboardInterrupt:
        print('\nSaliendo...')
    except ConnectionRefusedError:
        print(f'No se pudo conectar al servidor en {HOST}:{PORT}. ¿Está corriendo servidor_socket.py?')
