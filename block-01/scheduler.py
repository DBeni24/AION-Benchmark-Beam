def pick(jobs, available, remaining):
    if not available:
        return None

    best_id = None
    best_priority = None
    found = False

    for job in (jobs or []):
        if not isinstance(job, dict):
            continue
        if job.get("state") != "queued":
            continue

        cost = job.get("cost")
        if isinstance(cost, bool) or not isinstance(cost, int):
            continue
        if cost < 0:
            continue
        if cost > remaining:
            continue

        priority = job.get("priority")
        if not found or priority > best_priority:
            best_priority = priority
            best_id = job.get("id")
            found = True

    return best_id if found else None
