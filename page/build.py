"""Build docs/index.html from page/template.html and the case-study outputs."""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def main():
    analysis = json.loads((ROOT / "outputs/analysis.json").read_text())
    validation = json.loads((ROOT / "outputs/validation.json").read_text())
    df = pd.read_csv(ROOT / "case_study/data/pricing_test.csv.gz",
                     usecols=["variant", "assign_day", "platform"])
    daily = pd.crosstab(df.assign_day, df.variant)
    android = pd.crosstab(df[df.platform == "android"].assign_day,
                          df[df.platform == "android"].variant)
    days = [{"day": int(d), "c": int(daily.loc[d, "control"]), "t": int(daily.loc[d, "treatment"]),
             "ac": int(android.loc[d, "control"]), "at": int(android.loc[d, "treatment"])}
            for d in daily.index]
    data = {"a": analysis, "v": validation, "days": days}
    html = (ROOT / "page/template.html").read_text()
    html = html.replace("__DATA__", json.dumps(data, separators=(",", ":")))
    (ROOT / "docs/index.html").write_text(html)
    print("wrote docs/index.html", len(html))


if __name__ == "__main__":
    main()
