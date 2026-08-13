import random
from typing import Dict, List, Optional


class GeneticAlgorithmSolver:
    """
    Solves the timetable problem using
    a Genetic Algorithm.
    """

    def __init__(
        self,
        problem,
        constraint_checker,
        population_size: int = 30,
        generations: int = 100,
        mutation_rate: float = 0.1,
    ):
        self.problem = problem
        self.checker = constraint_checker

        self.population_size = population_size
        self.generations = generations
        self.mutation_rate = mutation_rate

        self.best_fitness = 0
        self.generations_completed = 0

    # ==========================================
    # MAIN SOLVER
    # ==========================================

    def solve(self) -> Optional[List[Dict]]:

        population = self._create_population()

        best_solution = None
        best_fitness = float("-inf")

        for generation in range(self.generations):

            self.generations_completed = generation + 1

            scored_population = []

            for chromosome in population:

                fitness = self._fitness(chromosome)

                scored_population.append(
                    (fitness, chromosome)
                )

                if fitness > best_fitness:

                    best_fitness = fitness

                    best_solution = [
                        gene.copy()
                        for gene in chromosome
                    ]

            self.best_fitness = best_fitness

            # Perfect solution
            if best_fitness == 0:
                return best_solution

            parents = self._selection(
                scored_population
            )

            new_population = []

            while len(new_population) < self.population_size:

                parent1 = random.choice(parents)
                parent2 = random.choice(parents)

                child = self._crossover(
                    parent1,
                    parent2
                )

                child = self._mutation(child)

                new_population.append(child)

            population = new_population

        return best_solution

    # ==========================================
    # POPULATION
    # ==========================================

    def _create_population(self):

        population = []

        for _ in range(self.population_size):

            chromosome = []

            for subject in self.problem.subjects:

                room = random.choice(
                    self.problem.rooms
                )

                time_slot = random.choice(
                    self.problem.time_slots
                )

                gene = {
                    "subject_id": subject.id,
                    "teacher_id": subject.teacher_id,
                    "room_id": room.id,
                    "time_slot_id": time_slot.id,
                }

                chromosome.append(gene)

            population.append(chromosome)

        return population

    # ==========================================
    # FITNESS
    # ==========================================

    def _fitness(self, chromosome):
        """
        Fitness is the negative number of violations.

        0   = perfect solution
        -1  = one violation
        -2  = two violations

        Each pair of assignments is checked only once.
        """

        violations = 0

        # --------------------------------------
        # Individual constraints
        # --------------------------------------

        for assignment in chromosome:

            subject = next(
                (
                    s
                    for s in self.problem.subjects
                    if s.id == assignment["subject_id"]
                ),
                None
            )

            room = next(
                (
                    r
                    for r in self.problem.rooms
                    if r.id == assignment["room_id"]
                ),
                None
            )

            # Room capacity
            if subject is not None and room is not None:

                if room.capacity < subject.student_count:
                    violations += 1

            # Teacher consistency
            if subject is not None:

                if assignment["teacher_id"] != subject.teacher_id:
                    violations += 1

        # --------------------------------------
        # Pairwise conflicts
        # --------------------------------------
        #
        # IMPORTANT:
        # Only compare j > i.
        #
        # Therefore:
        #
        # S1 vs S3 -> counted
        #
        # S3 vs S1 -> NOT counted again
        #
        # --------------------------------------

        for i in range(len(chromosome)):

            current = chromosome[i]

            for j in range(i + 1, len(chromosome)):

                other = chromosome[j]

                # Different time = no conflict
                if (
                    current["time_slot_id"]
                    != other["time_slot_id"]
                ):
                    continue

                # Teacher conflict
                if (
                    current["teacher_id"]
                    == other["teacher_id"]
                ):
                    violations += 1

                # Room conflict
                if (
                    current["room_id"]
                    == other["room_id"]
                ):
                    violations += 1

        return -violations

    # ==========================================
    # SELECTION
    # ==========================================

    def _selection(self, scored_population):

        scored_population.sort(
            key=lambda item: item[0],
            reverse=True
        )

        survivors = scored_population[
            :max(
                2,
                len(scored_population) // 2
            )
        ]

        return [
            chromosome
            for _, chromosome in survivors
        ]

    # ==========================================
    # CROSSOVER
    # ==========================================

    def _crossover(
        self,
        parent1,
        parent2
    ):

        if len(parent1) <= 1:

            return [
                gene.copy()
                for gene in parent1
            ]

        crossover_point = random.randint(
            1,
            len(parent1) - 1
        )

        child = (
            [
                gene.copy()
                for gene in parent1[:crossover_point]
            ]
            +
            [
                gene.copy()
                for gene in parent2[crossover_point:]
            ]
        )

        return child

    # ==========================================
    # MUTATION
    # ==========================================

    def _mutation(self, chromosome):

        mutated = []

        for gene in chromosome:

            new_gene = gene.copy()

            if random.random() < self.mutation_rate:

                room = random.choice(
                    self.problem.rooms
                )

                time_slot = random.choice(
                    self.problem.time_slots
                )

                new_gene["room_id"] = room.id
                new_gene["time_slot_id"] = time_slot.id

            mutated.append(new_gene)

        return mutated