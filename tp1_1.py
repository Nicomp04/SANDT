def main(requests: list[tuple[int, int]]) -> tuple[list[int | None], int]:
    if not requests:
        return ([], 0)

    indexed_requests = [
        (request_index, deadline, profit)
        for request_index, (deadline, profit) in enumerate(requests)
    ]

    def by_profit(indexed_request: tuple[int, int, int]) -> int:
        return indexed_request[2]

    indexed_requests.sort(key=by_profit, reverse=True)

    max_deadline = max(deadline for deadline, _ in requests)
    if max_deadline <= 0:
        return ([], 0)

    schedule_by_hour: list[int | None] = [None] * max_deadline
    total_profit = 0

    for request_index, deadline, profit in indexed_requests:
        candidate_slot = deadline

        while candidate_slot > 0 and schedule_by_hour[candidate_slot - 1] is not None:
            candidate_slot -= 1

        if candidate_slot > 0:
            schedule_by_hour[candidate_slot - 1] = request_index
            total_profit += profit

    return (schedule_by_hour, total_profit)
