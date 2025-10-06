import time
import math
import matplotlib.pyplot as plt


def function(n):
    counter = 0
    for i in range(n//2, n + 1):
        for j in range(1, n - n//2 + 1):
            k = 1
            while k <= n:
                counter += 1
                k *= 2
    return counter


sizes = [1, 10, 100, 1000, 10000]  

print("n\tTiempo (s)\tContador\tIteraciones Teóricas")
for n in sizes:
    start_time = time.time()
    count = function(n)
    end_time = time.time()
    elapsed = end_time - start_time
    
    # Cálculo teórico de iteraciones: (n/2 + 1) × (n/2) × ceil(log2(n))
    iter_outer = n - n//2 + 1
    iter_middle = n - n//2
    iter_inner = math.ceil(math.log2(n)) if n > 0 else 1
    theoretical = iter_outer * iter_middle * iter_inner
    
    print(f"{n}\t{elapsed:.6f}\t{count}\t{theoretical}")
    
    
# Graficar los resultados

n_values = [1, 10, 100, 1000, 10000]
times = [0.000003, 0.000007, 0.000836, 0.093654, 13.075479]

plt.plot(n_values, times, 'o-')
plt.xlabel('n (tamaño de entrada)')
plt.ylabel('Tiempo (segundos)')
plt.title('Ejercicio 1: Tiempo vs n - O(n² log n)')
plt.savefig('Ejercicio1_Tiempo_vs_n.png')
plt.show()
