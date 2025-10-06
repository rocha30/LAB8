import time
import matplotlib.pyplot as plt
def function(n):
    if n <= 1:
        return
    counter = 0
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            # Simulamos el printf
            counter += 1
            break  # ¡CRUCIAL!
    return counter

# Tamaños de entrada
sizes = [1, 10, 100, 1000, 10000, 100000, 1000000]

print("n\tTiempo (s)\tContador")
for n in sizes:
    start_time = time.time()
    count = function(n)
    end_time = time.time()
    print(f"{n}\t{end_time - start_time:.6f}\t{count}")
    
    

n_values = [1, 10, 100, 1000, 10000, 100000, 1000000]
times = [0.000000, 0.000002, 0.000007, 0.000088, 0.000883, 0.008706, 0.079726]

plt.plot(n_values, times, 'o-')
plt.xlabel('n (tamaño de entrada)')
plt.ylabel('Tiempo (segundos)')
plt.title('Ejercicio 2: Tiempo vs n - O(n)')
plt.savefig('Ejercicio2_Tiempo_vs_n.png')
plt.show()