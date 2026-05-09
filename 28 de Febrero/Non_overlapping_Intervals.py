#Descripción
#Recibirás un arreglo de intervalos intervals, donde intervals[i] = [start_i, end_i].
#Dos intervalos se solapan si comparten algún punto en común (por ejemplo [1, 2] y [2, 3] se solapan en el punto 2).
#Objetivo: devolver el mínimo número de intervalos que hay que eliminar para que los intervalos restantes no se solapen entre sí.

class Solution:
    def eraseOverlapIntervals(self, intervals):
        # Ordenar por el final
        intervals.sort(key=lambda x: x[1])

        end_actual = intervals[0][1]
        count = 0

        for i in range(1, len(intervals)):
            if intervals[i][0] < end_actual:
                # Hay solapamiento → eliminar
                count += 1
            else:
                # No hay solapamiento → actualizar
                end_actual = intervals[i][1]

        return count