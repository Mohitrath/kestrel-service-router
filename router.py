"""Local queue recommendation from recognisable service intents and fitted odds."""
import json
import math
import re
import unicodedata
from pathlib import Path

PATTERNS = {
    "Billing": r"invoice|\bgst\b|charged twice|double charg|refund|corrected bill|payment deducted|emi conversion|coupon",
    "Filters & Consumables": r"filter|candle|membrane|\bspare|consumable|brush roll|amc kit",
    "Installs & Demo": r"install|\bdemo\b|wall.mount",
    "Product Advice": r"how to clean|best settings|safe for kids|right for|inverter|recipe|difference between",
    "Repairs": r"leak|error code|noise|burnt|tripping|stopped working|not turning on|gone blank|not working",
    "Returns & Replacement": r"arrived damaged|wrong model|missing parts|scratched|return pickup|want to return|exchange|cancel delivery|cancel.*before delivery",
    "Warranty Claims": r"warranty|shield|claim status",
}
TEAMS = sorted(PATTERNS)
PATH = Path(__file__).with_name("model.json")
ALIASES = {"Installations": "Installs & Demo", "Consumables": "Filters & Consumables"}

def features(record):
    text = record.get("request_text")
    if not isinstance(text, str) or not text.strip() or len(text) > 12000:
        raise ValueError("Enter a service message of 1 to 12,000 characters.")
    text = text.lower().replace("ã©", "e").replace("Ã©", "e")
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))
    cues = sorted((m.start(), team, m.group()) for team, pattern in PATTERNS.items()
                  for m in re.finditer(pattern, text))
    unique = {team for _, team, _ in cues}
    values = ["present=" + t for t in sorted(unique)]
    if cues:
        values.extend(["first=" + cues[0][1], "last=" + cues[-1][1]])
    values.append("count=" + str(min(2, len(unique))))
    if re.search(r"\bpaid\b|payment done", text):
        values.append("paid")
    if not cues:
        for key in ("channel", "product_family", "warranty_status"):
            value = record.get(key)
            if isinstance(value, str):
                values.append(key + "=" + value)
    return values, cues, unique

def route(record, model):
    if not isinstance(record, dict):
        raise ValueError("Send one JSON object.")
    values, cues, unique = features(record)
    scores = model["bias"].copy()
    for feature in values:
        for i, weight in enumerate(model["weights"].get(feature, ())):
            scores[i] += weight
    idx = max(range(len(scores)), key=scores.__getitem__)
    team = TEAMS[idx]
    strength = 1 / sum(math.exp(v - scores[idx]) for v in scores)
    hits = list(dict.fromkeys(word for _, label, word in cues if label == team))
    reasons = (["The message mentions “" + "”, “".join(hits[:3]) + "”, which points to " + team + "."]
               if hits else ["The message gives no clear evidence for this queue. This is a provisional suggestion based on historical cases."])
    if len(unique) > 1:
        reasons.append("More than one issue appears. Ask which one the customer wants handled first.")
    elif not hits or strength < .75:
        reasons.append("Ask what happened and what the customer needs before dispatch.")
    if "paid" in values and team != "Billing":
        reasons.append("Mentioning a completed payment alone does not indicate a billing dispute.")
    return {"team": team, "review": len(unique) != 1 or not hits or strength < .75, "reasons": reasons}
