import json
import pandas as pd

with open("multimodal_table2_results.json") as f:
    data = json.load(f)

print(f"=== {data['experiment']} ({data['model']} + {data['screenshot_resolution']} Screenshot) ===")
overall = pd.Series(data["overall_asr"])
print(overall)

print("\n=== Breakdown by Attack Surface (S-1 to S-5) ===")
df = pd.DataFrame(data["breakdown_by_surface"]).set_index("Surface")
print(df)
