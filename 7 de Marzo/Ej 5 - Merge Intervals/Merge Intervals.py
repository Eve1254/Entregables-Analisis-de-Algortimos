class Solution:
    def merge(self, intervals):
        # Ordenar por inicio
        intervals.sort(key=lambda x: x[0])

        result = [intervals[0]]

        for start, end in intervals[1:]:
            last_end = result[-1][1]

            if start <= last_end:
                # Se solapan → fusionar
                result[-1][1] = max(last_end, end)
            else:
                # No se solapan → agregar nuevo
                result.append([start, end])

        return result