import socket
import json
import threading
import sqlite3
import os
from concurrent.futures import ThreadPoolExecutor

HOST = '0.0.0.0'
PORT = 9000
WORKER_THREADS = 4
DB_PATH = os.path.join(os.path.dirname(__file__), 'tareas.db')


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def process_task(task_data: dict) -> dict:
    action = task_data.get('action')
    worker = threading.current_thread().name
    print(f'  [worker:{worker}] procesando → {action}')

    if action == 'crear':
        conn = get_db()
        try:
            conn.execute(
                'INSERT INTO tareas (usuario_id, descripcion) VALUES (?, ?)',
                (task_data.get('usuario_id', 1), task_data['descripcion'])
            )
            conn.commit()
            return {'ok': True, 'mensaje': 'Tarea creada'}
        except Exception as e:
            return {'ok': False, 'error': str(e)}
        finally:
            conn.close()

    elif action == 'listar':
        conn = get_db()
        try:
            tareas = conn.execute('SELECT * FROM tareas').fetchall()
            return {'ok': True, 'tareas': [dict(t) for t in tareas]}
        finally:
            conn.close()

    elif action == 'pendientes':
        conn = get_db()
        try:
            tareas = conn.execute(
                'SELECT * FROM tareas WHERE completada = 0'
            ).fetchall()
            return {'ok': True, 'tareas': [dict(t) for t in tareas]}
        finally:
            conn.close()

    elif action == 'completar':
        conn = get_db()
        try:
            conn.execute(
                'UPDATE tareas SET completada = 1 WHERE id = ?',
                (task_data['id'],)
            )
            conn.commit()
            return {'ok': True, 'mensaje': f'Tarea {task_data["id"]} completada'}
        except Exception as e:
            return {'ok': False, 'error': str(e)}
        finally:
            conn.close()

    return {'ok': False, 'error': f'Acción desconocida: {action}'}


def handle_client(conn: socket.socket, addr: tuple, executor: ThreadPoolExecutor):
    try:
        data = b''
        while True:
            chunk = conn.recv(4096)
            if not chunk:
                break
            data += chunk
            if b'\n' in data:
                break

        if data:
            task_data = json.loads(data.decode().strip())
            action = task_data.get('action', '?')
            print(f'[+] {addr} → acción: {action}')
            future = executor.submit(process_task, task_data)
            result = future.result(timeout=10)
            status = 'ok' if result.get('ok') else 'error'
            print(f'[-] {addr} ← resultado: {status}')
            conn.sendall(json.dumps(result).encode() + b'\n')
    except json.JSONDecodeError:
        conn.sendall(json.dumps({'ok': False, 'error': 'JSON inválido'}).encode() + b'\n')
    except Exception as e:
        conn.sendall(json.dumps({'ok': False, 'error': str(e)}).encode() + b'\n')
    finally:
        conn.close()


def main():
    executor = ThreadPoolExecutor(max_workers=WORKER_THREADS, thread_name_prefix='worker')
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(10)
    print(f'Servidor escuchando en {HOST}:{PORT} | pool: {WORKER_THREADS} workers')

    try:
        while True:
            conn, addr = server.accept()
            threading.Thread(
                target=handle_client,
                args=(conn, addr, executor),
                daemon=True
            ).start()
    except KeyboardInterrupt:
        print('\nServidor detenido.')
    finally:
        server.close()
        executor.shutdown(wait=False)


if __name__ == '__main__':
    main()
