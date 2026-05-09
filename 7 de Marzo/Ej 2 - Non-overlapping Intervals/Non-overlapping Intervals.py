class Solution:
    def eraseOverlapIntervals(self, intervals):
        # Ordenar por el final del intervalo
        intervals.sort(key=lambda x: x[1])
        
        count = 0
        end_actual = intervals[0][1]

        for i in range(1, len(intervals)):
            if intervals[i][0] < end_actual:
                # Se solapa → eliminar
                count += 1
            else:
                # No se solapa → actualizar
                end_actual = intervals[i][1]

        return count