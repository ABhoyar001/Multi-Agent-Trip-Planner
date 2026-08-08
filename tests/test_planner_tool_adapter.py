from frameworks.google_adk.tools.planner_tool_adapter import plan_trip


def test():

    response = plan_trip(
        source="Mumbai",
        destination="Delhi",
        optimization="distance",
    )

    print(response)


if __name__ == "__main__":
    test()