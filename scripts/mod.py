def find_idle(items, min_cpu=5.0): return [i["id"] for i in items if i.get("cpu", 0) < min_cpu]
