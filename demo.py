import json
from pathlib import Path

def normalize(row):
    version = row["version"]
    if version == 1:
        item, units = row["drug_code"], row["quantity"]
    elif version == 2:
        item, units = row["product_id"], row["units"]
    else:
        raise ValueError("Unsupported version")
    if not isinstance(item, str) or not item or type(units) is not int or units < 0:
        raise ValueError("Invalid item or units")
    return {"item": item, "units": units}

accepted, quarantine = [], []
for row in json.loads(Path(__file__).with_name("feed.json").read_text()):
    try:
        accepted.append(normalize(row))
    except (KeyError, ValueError) as error:
        quarantine.append({"source": row, "reason": str(error)})
assert accepted == [{"item":"RX1","units":8}, {"item":"RX2","units":5}]
assert [x["reason"] for x in quarantine] == ["Unsupported version","Invalid item or units"]
print(json.dumps({"accepted": accepted, "quarantine": quarantine}, indent=2))
