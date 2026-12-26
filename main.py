import os
from pathlib import Path

ENTRY = "Whisk 200g flour, 3 tbsp malt powder, 2 tsp baking powder, 1/2 tsp soda, 1/2 tsp salt, 300ml buttermilk, 1 yolk, 30g brown butter; rest 10 min, fold stiff white, medium, flip at popped bubbles, 1 min."

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
