class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        population = [0] * 101

        for birth, death in logs:
            population[birth - 1950] += 1
            population[death - 1950] -= 1

        total = 0
        maximum = 0
        year = 1950

        for i in range(101):
            total += population[i]

            if total > maximum:
                maximum = total
                year = i + 1950

        return year