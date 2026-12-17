"""Remove progress-bar widget leftovers from executed notebooks (they show as empty boxes on GitHub)."""
import json, sys
for path in sys.argv[1:]:
    nb = json.load(open(path))
    nb["metadata"].pop("widgets", None)
    for c in nb["cells"]:
        if "outputs" in c:
            c["outputs"] = [o for o in c["outputs"] if "application/vnd.jupyter.widget-view+json" not in o.get("data", {})]
    json.dump(nb, open(path, "w"), indent=1, ensure_ascii=False)
    print("cleaned", path)
