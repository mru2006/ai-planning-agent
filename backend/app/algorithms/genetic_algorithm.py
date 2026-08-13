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

            # Calculate fitness
            scored_population = []

            for chromosome in population:

                fitness = self._fitness(chromosome)

                scored_population.append(
                    (fitness, chromosome)
                )

                if fitness > best_fitness:

                    best_fitness = fitness
                    best_solution = chromosome.copy()

            self.best_fitness = best_fitness

            # Perfect solution
            if best_fitness == 0:

                return best_solution

            # Selection
            parents = self._selection(
                scored_population
            )

            # Create next generation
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

        violations = 0

        # Check each assignment against
        # the rest of the chromosome
        for i, assignment in enumerate(chromosome):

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

            # ----------------------------------
            # Room capacity
            # ----------------------------------

            if subject and room:

                if room.capacity < subject.student_count:

                    violations += 1

            # ----------------------------------
            # Teacher consistency
            # ----------------------------------

            if subject:

                if (
                    assignment["teacher_id"]
                    != subject.teacher_id
                ):

                    violations += 1

            # ----------------------------------
            # Compare with other assignments
            # ----------------------------------

            for j, other in enumerate(chromosome):

                if i == j:
                    continue

                # Teacher conflict
                if (
                    assignment["teacher_id"]
                    == other["teacher_id"]
                    and
                    assignment["time_slot_id"]
                    == other["time_slot_id"]
                ):

                    violations += 1

                # Room conflict
                if (
                    assignment["room_id"]
                    == other["room_id"]
                    and
                    assignment["time_slot_id"]
                    == other["time_slot_id"]
                ):

                    violations += 1

        return -violations

    # ==========================================
    # SELECTION
    # ==========================================

    def _selection(self, scored_population):

        # Sort by fitness
        scored_population.sort(
            key=lambda x: x[0],
            reverse=True
        )

        # Keep the best 50%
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

            return parent1.copy()

        crossover_point = random.randint(
            1,
            len(parent1) - 1
        )

        child = (
            parent1[:crossover_point]
            +
            parent2[crossover_point:]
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

                new_gene["time_slot_id"] = (
                    time_slot.id
                )

            mutated.append(new_gene)

        return mutated