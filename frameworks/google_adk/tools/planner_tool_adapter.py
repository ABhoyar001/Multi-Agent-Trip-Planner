from app.exceptions import invalid_optimization
from app.services import transport_schedule_service
from app.planners.planner_service import PlannerService

planner_service = PlannerService()


def plan_trip(
    source: str,
    destination: str,
    optimization: str = "distance",
    budget: float | None = None,
    preferred_transport: str | None = None,
    travel_date: str | None = None,
):
    """
    Plans a trip between two cities.

    Args:
        source: Source city
        destination: Destination city
        optimization: distance | time | cost

    Returns:
        JSON serializable trip information
    """

    print("=" * 60)
    print("PLAN_TRIP TOOL CALLED")

    print(f"Source               : {source}")
    print(f"Destination          : {destination}")
    print(f"Optimization         : {optimization}")
    print(f"Budget              : {budget}")
    print(f"Preferred Transport : {preferred_transport}")
    print(f"Travel Date         : {travel_date}")

    print("=" * 60)

    try:

        journey = planner_service.plan_trip(
            source_city=source,
            destination_city=destination,
            optimization=optimization,
            budget=budget,
            preferred_transport=preferred_transport,
            travel_date=travel_date,
        )

        response = {
            "summary": {
                "optimization": journey.summary.optimization,
                "total_distance_km": journey.summary.total_distance_km,
                "total_duration_minutes": journey.summary.total_duration_minutes,
                "total_cost": journey.summary.total_cost,
                "total_legs": journey.summary.total_legs,
            },
            "legs": [],
        }

        for leg in journey.legs:

            response["legs"].append(
                {
                    "source": leg.source,
                    "destination": leg.destination,
                    "transport": leg.transport,
                    "operator": leg.operator,
                    "distance_km": leg.distance_km,
                    "fare": leg.fare,
                    "duration_minutes": leg.duration_minutes,
                }
            )

        print("\nTOOL RESPONSE")
        print(response)
        print("=" * 60)

        return response

    except Exception as e:

        return {
            "status": "error",
            "message": str(e),
        }
