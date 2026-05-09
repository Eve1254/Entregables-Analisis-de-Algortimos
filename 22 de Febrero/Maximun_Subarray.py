#Descripción breve
#Recibirás un arreglo de enteros nums.
#Debes encontrar el subarreglo contiguo (una porción seguida del arreglo) cuya suma sea máxima y devolver esa suma.
#Ejemplo: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4] → la respuesta es 6 (subarreglo [4, -1, 2, 1]).

#Sirve para practicar fuerza bruta (probar todos los subarreglos, O(n²) o O(n³)) vs solución en un solo recorrido (algoritmo de Kadane, #O(n)).


class Solution:
    def maxSubArray(self, nums):
        current_sum = nums[0]
        max_sum = nums[0]

        for i in range(1, len(nums)):
            current_sum = max(nums[i], current_sum + nums[i])
            max_sum = max(max_sum, current_sum)

        return max_sum