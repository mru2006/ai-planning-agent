from tests.test_backtracking import create_test_problem

from app.agents.planning_agent import PlanningAgent


def test_agent_auto_mode():
    problem = create_test_problem()

    agent = PlanningAgent(problem)

    result = agent.solve(algorithm="auto")

    assert result["solution"] is not None
    assert result["algorithm"] == "Backtracking + MRV"


def test_agent_backtracking():
    problem = create_test_problem()

    agent = PlanningAgent(problem)

    result = agent.solve(algorithm="backtracking")

    assert result["solution"] is not None
    assert result["algorithm"] == "Backtracking + MRV"


def test_agent_astar():
    problem = create_test_problem()

    agent = PlanningAgent(problem)

    result = agent.solve(algorithm="astar")

    assert result["solution"] is not None
    assert result["algorithm"] == "A* Search"