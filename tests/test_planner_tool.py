from frameworks.shared.planner_tool import PlannerTool


def test_planner():

    tool = PlannerTool()

    print(tool.metadata())

    result = tool.execute(
        source="Mumbai",
        destination="Delhi",
        optimization="distance",
    )

    print(result)


if __name__ == "__main__":
    test_planner()
