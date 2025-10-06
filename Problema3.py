import time
import matplotlib.pyplot as plt

def function(n):
    counter = 0
    for i in range(1, n//3 + 1):
        for j in range(1, n + 1, 4):
            # Simulamos el printf
            counter += 1
    return counter

# Tamaños de entrada
sizes = [1, 10, 100, 1000, 10000, 100000]  # Para O(n²), 100000 sería muy lento

print("n\tTiempo (s)\tContador\tIteraciones Teóricas")
for n in sizes:
    start_time = time.time()
    count = function(n)
    end_time = time.time()
    
    # Cálculo teórico: (n/3) × (n/4)
    iter_outer = n // 3
    iter_inner = (n + 3) // 4  # Aproximación para contar correctamente
    theoretical = iter_outer * iter_inner
    
    print(f"{n}\t{end_time - start_time:.6f}\t{count}\t{theoretical}")
    
n_values = [1, 10, 100, 1000, 10000,100000] 
times = [0.000001, 0.000002, 0.000022, 0.002068, 0.217363, 22.948863]

plt.plot(n_values, times, 'o-')
plt.xlabel('n (tamaño de entrada)')
plt.ylabel('Tiempo (segundos)')
plt.title('Ejercicio 3: Tiempo vs n - O(n²)')
plt.savefig('Ejercicio3_Tiempo_vs_n.png')
plt.show()