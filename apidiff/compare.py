"""Compare two API snapshots."""


def compare_api(
    old: list[tuple[str, str, str]],
    new: list[tuple[str, str, str]],
) -> dict[str, list[tuple[str, ...]]]:
    """Return added, removed, and changed public API entries."""
    old_map: dict[tuple[str, str], str] = {}
    for kind, name, signature in old:
        old_map[(kind, name)] = signature

    new_map: dict[tuple[str, str], str] = {}
    for kind, name, signature in new:
        new_map[(kind, name)] = signature

    added: list[tuple[str, ...]] = []
    removed: list[tuple[str, ...]] = []
    changed: list[tuple[str, ...]] = []

    for key in new_map:
        if key not in old_map:
            kind, name = key
            added.append((kind, name, new_map[key]))

    for key in old_map:
        if key not in new_map:
            kind, name = key
            removed.append((kind, name, old_map[key]))

    for key in new_map:
        if key in old_map and old_map[key] != new_map[key]:
            kind, name = key
            changed.append((kind, name, old_map[key], new_map[key]))

    return {
        "added": sorted(added),
        "removed": sorted(removed),
        "changed": sorted(changed),
    }
