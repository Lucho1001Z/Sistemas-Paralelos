#codigotarea
#un programa simple para ver cuanto tiempo tarda en correr 3  tareas de manera secuencial
import time
print("TAREA SECUENCIAL")
def tarea(nombre, duracion):
    print(f'Iniciando tarea {nombre}')
    time.sleep(duracion)
    print(f'Tarea {nombre} finalizada')
start_time = time.time()
tarea('A', 2)
tarea('B', 3)
tarea('C', 1)
end_time = time.time()
print(f'Tiempo total: {end_time - start_time} segundos')

#Programa principal
if __name__ == '__main__':
    pass



#cuanto tarda las mismas 3 tareas haciendo uso de threading
import threading
print("TAREA CON THREADING")
def tarea_con_thread(nombre, duracion):
    print(f'Iniciando tarea {nombre}')
    time.sleep(duracion)
    print(f'Tarea {nombre} finalizada')
start_time = time.time()
threads = []
for nombre, duracion in [('A', 2), ('B', 3), ('C', 1)]:
    thread = threading.Thread(target=tarea_con_thread, args=(nombre, duracion))
    threads.append(thread)
    thread.start()
for thread in threads:
    thread.join()
end_time = time.time()
print(f'Tiempo total con threading: {end_time - start_time} segundos')



#cuanto tarda las mismas 3 tareas haciendo uso de concurrent.futures
import concurrent.futures
print("TAREA CON CONCURRENT.FUTURES")
def tarea_con_futures(nombre, duracion):
    print(f'Iniciando tarea {nombre}')
    time.sleep(duracion)
    print(f'Tarea {nombre} finalizada')
start_time = time.time()
with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(tarea_con_futures, nombre, duracion) for nombre, duracion in [('A', 2), ('B', 3), ('C', 1)]]
    concurrent.futures.wait(futures)
end_time = time.time()
print(f'Tiempo total con concurrent.futures: {end_time - start_time} segundos')



#cuanto tarda las mismas 3 tareas haciendo uso de multiprocessing
import multiprocessing
print("TAREA CON MULTIPROCESSING")
def tarea_con_multiprocessing(nombre, duracion):
    print(f'Iniciando tarea {nombre}')
    time.sleep(duracion)
    print(f'Tarea {nombre} finalizada')
if __name__ == '__main__':
    start_time = time.time()
    processes = []
    for nombre, duracion in [('A', 2), ('B', 3), ('C', 1)]:
        process = multiprocessing.Process(target=tarea_con_multiprocessing, args=(nombre, duracion))
        processes.append(process)
        process.start()
    for process in processes:
        process.join()
    end_time = time.time()
    print(f'Tiempo total con multiprocessing: {end_time - start_time} segundos')


