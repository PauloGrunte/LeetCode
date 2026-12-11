Desafio - Two Sum - LeetCode
https://leetcode.com/problems/two-sum/description/

Resolução comentada:
Criamos dois laços de repetição aninhados, o primeiro - Initial - começa no index 0 da lista e avança 1 indíce por vez, o segundo - Final - começa no index Initial + 1 e compara todos os itens posteriores ao do item Initial buscando os dois valores que somados resultam no valor target. Caso o valor não seja encontrado, ele segue para a próxima execução do loop pai
```
 for initial in range(0,len(nums)):
            for final in range(initial+1,len(nums)):
                if nums[initial] + nums[final] == target:
                    return [initial,final]
                else: 
                    continue 
```
Solução 0(n)
