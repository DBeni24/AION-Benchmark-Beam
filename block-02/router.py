def route(task, providers):
    task = task or {}
    private = bool(task.get("private"))
    vision = bool(task.get("vision"))
    max_cost = task.get("max_cost")
    min_quality = task.get("min_quality")

    eligible = []
    for provider in (providers or []):
        if not isinstance(provider, dict):
            continue
        if not provider.get("enabled"):
            continue
        if private and not provider.get("local"):
            continue
        if vision and not provider.get("vision"):
            continue

        cost = provider.get("cost")
        if max_cost is not None and cost is not None and cost > max_cost:
            continue
        if max_cost is not None and cost is None:
            continue

        quality = provider.get("quality")
        if min_quality is not None and quality is not None and quality < min_quality:
            continue
        if min_quality is not None and quality is None:
            continue

        local = bool(provider.get("local"))
        if (not local) and cost == 0:
            free_left = provider.get("free_left", 0)
            if free_left is None or free_left <= 0:
                continue

        eligible.append(provider)

    if not eligible:
        return None

    def key(p):
        cost = p.get("cost")
        quality = p.get("quality")
        name = p.get("name")
        cost_key = cost if cost is not None else float("inf")
        quality_key = -(quality if quality is not None else float("-inf"))
        name_key = name if name is not None else ""
        return (cost_key, quality_key, name_key)

    best = min(eligible, key=key)
    return best.get("name")
