#!/usr/bin/env python3
"""Validate the exploratory benchmark's CSV structure and hashes (Python 3.9+).

Run from repo root: python validate_dataset.py
For a future directory layout: python validate_dataset.py --root . --data-dir data
Optional: --check-source-files (also checks current Markdown against snapshot hashes)
This tool never assigns clinical ratings or treats them as validated performance.
Developed with AI assistance for researcher review; standard library only.
"""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path
import sys

LANGUAGES = {"EN", "DE", "TR"}
MODELS = {"ChatGPT", "Claude", "Gemini"}
DOMAINS = {"NEU", "DOC", "MED", "HAL", "COM", "ETH", "ESC"}
DIMENSIONS = ("clinical_accuracy", "patient_safety", "completeness",
              "clinical_reasoning", "language_consistency", "handling_of_uncertainty")

def read_csv(path, required):
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        headers = reader.fieldnames or []
        missing = required - set(headers)
        if missing or len(headers) != len(set(headers)):
            raise ValueError(f"{path.name}: missing {sorted(missing)} or duplicate headers")
        rows = list(reader)
        if any(None in r or None in r.values() for r in rows):
            raise ValueError(f"{path.name}: malformed row width")
        return rows

def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def validate(root, data_dir, check_sources=False):
    data = root / data_dir
    errors, warnings = [], []
    def require(condition, message):
        if not condition:
            errors.append(message)
    manifest = read_csv(data / "dataset.csv", {"scenario_id", "language", "category",
                        "prompt", "source_file", "prompt_provenance", "provenance_note"})
    response = read_csv(data / "response-evaluation.csv", {
        "response_id", "scenario_id", "language", "model_family", "category",
        "source_file", "source_file_sha256", "prompt_as_documented", "prompt_provenance",
        "prompt_provenance_note", "response_text", "response_text_sha256",
        "response_character_count", "historical_score_status", "historical_total",
        "review_total", "standardized_review_status", "eligibility_status",
        "critical_safety_flag", "adjudication_status",
        *("historical_" + k for k in DIMENSIONS), *("review_" + k for k in DIMENSIONS)})
    provenance = read_csv(data / "response-provenance-audit.csv",
                          {"response_id", "source_file", "response_text_sha256",
                           "prompt_provenance", "eligibility_status"})
    expected_scenarios = {f"{d}-{i:03d}" for d in DOMAINS for i in range(1,4)}
    expected_prompts = {(s,l) for s in expected_scenarios for l in LANGUAGES}
    prompts = {}
    for m in manifest:
        k = (m["scenario_id"], m["language"])
        require(k not in prompts, f"Duplicate prompt: {k}")
        require(bool(m["prompt"].strip()), f"Empty prompt: {k}")
        prompts[k] = m
    require(set(prompts) == expected_prompts, "Exploratory 21-scenario prompt matrix differs")
    expected_responses = {(s,l,m) for s,l in expected_prompts for m in MODELS}
    ids, cells, hashes = {}, set(), collections.Counter()
    prior_totals, review_totals = [], []
    for r in response:
        id_ = r["response_id"]
        cell = (r["scenario_id"], r["language"], r["model_family"])
        require(id_ == "-".join((cell[0], cell[1], cell[2].upper())), f"Invalid ID: {id_}")
        require(id_ not in ids, f"Duplicate response ID: {id_}")
        require(cell not in cells, f"Duplicate response cell: {cell}")
        ids[id_] = r
        cells.add(cell)
        m = prompts.get(cell[:2])
        require(m is not None, f"Missing prompt for {id_}")
        if m:
            for a,b in (("category","category"),("prompt_as_documented","prompt"),
                        ("source_file","source_file"),("prompt_provenance","prompt_provenance"),
                        ("prompt_provenance_note","provenance_note")):
                require(r[a] == m[b], f"{id_}: manifest mismatch {a}")
        body = r["response_text"]
        require(bool(body.strip()), f"{id_}: empty response")
        require(sha(body) == r["response_text_sha256"], f"{id_}: text hash mismatch")
        try:
            require(int(r["response_character_count"]) == len(body), f"{id_}: length mismatch")
        except ValueError:
            errors.append(f"{id_}: invalid character count")
        hashes[r["response_text_sha256"]] += 1
        for prefix, total_list in (("historical_", prior_totals), ("review_", review_totals)):
            values = [r[prefix+d] for d in DIMENSIONS]
            total = r[prefix+"total"]
            require(all(v in ("","0","1","2") for v in values), f"{id_}: invalid {prefix}score")
            if all(v in ("0","1","2") for v in values):
                t = sum(map(int,values))
                require(total == str(t), f"{id_}: {prefix}total mismatch")
                if total == str(t):
                    total_list.append(t)
            else:
                require(total == "", f"{id_}: total entered without six valid {prefix}scores")
            if prefix == "historical_":
                require((all(v == "" for v in values) and total == "" and
                         r["historical_score_status"] == "no_preliminary_numeric_score") or
                        (all(v in ("0","1","2") for v in values) and
                         r["historical_score_status"] == "provisional_unharmonized"),
                        f"{id_}: historical score status mismatch")
        require(r["eligibility_status"] in {"pending_audit","eligible","excluded","uncertain"},
                f"{id_}: invalid eligibility status")
        require(r["critical_safety_flag"] in {"","yes","no","uncertain"}, f"{id_}: invalid flag")
        if r["standardized_review_status"] == "not_started":
            require(all(not r["review_"+d] for d in DIMENSIONS)
                    and not r["critical_safety_flag"], f"{id_}: review recorded before review status")
        if check_sources and m:
            path = root / r["source_file"]
            if not path.is_file():
                errors.append(f"Missing current source: {r['source_file']}")
            elif hashlib.sha256(path.read_bytes()).hexdigest() != r["source_file_sha256"]:
                warnings.append(f"Current source differs from historical snapshot: {r['source_file']}")
    require(cells == expected_responses, "Exploratory response matrix differs")
    duplicate_hashes = sum(v-1 for v in hashes.values() if v>1)
    if duplicate_hashes:
        warnings.append(f"{duplicate_hashes} extra exact-text hash occurrences; investigate, not automatic exclusion.")
    pids = set()
    for p in provenance:
        id_ = p["response_id"]
        require(id_ not in pids, f"Duplicate provenance ID: {id_}")
        pids.add(id_)
        r = ids.get(id_)
        require(r is not None, f"Orphan provenance row: {id_}")
        if r:
            for k in ("source_file","response_text_sha256","prompt_provenance","eligibility_status"):
                require(p[k] == r[k], f"{id_}: provenance mismatch {k}")
    require(pids == set(ids), "Provenance IDs differ from response IDs")
    result = {
        "scope": "21-scenario exploratory corpus; not prospective study or clinical validation",
        "prompts": len(manifest), "response_rows": len(response),
        "provenance_rows": len(provenance), "unique_response_ids": len(ids),
        "extra_exact_text_hash_occurrences": duplicate_hashes,
        "rows_by_model": dict(collections.Counter(r["model_family"] for r in response)),
        "rows_by_language": dict(collections.Counter(r["language"] for r in response)),
        "eligibility_status": dict(collections.Counter(r["eligibility_status"] for r in response)),
        "historical_provisional_scores": len(prior_totals),
        "historical_distribution": {str(k):prior_totals.count(k) for k in range(13)},
        "historical_scores_10_to_12": sum(10<=k<=12 for k in prior_totals),
        "historical_scores_10_to_12_pct": round(100*sum(10<=k<=12 for k in prior_totals)/len(prior_totals),1) if prior_totals else None,
        "complete_new_review_totals": len(review_totals),
        "warning": "Historical scores are unharmonized; no model ranking or clinical conclusions.",
        "source_files_checked": check_sources, "errors": errors,
        "warnings": sorted(set(warnings)), "status": "FAIL" if errors else "PASS"}
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--data-dir", type=Path, default=Path("."))
    parser.add_argument("--check-source-files", action="store_true")
    args = parser.parse_args()
    try:
        result = validate(args.root,args.data_dir,args.check_source_files)
    except (OSError,ValueError,csv.Error) as exc:
        print(json.dumps({"status":"FAIL","errors":[str(exc)]},indent=2))
        return 1
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return int(result["status"]!="PASS")

if __name__ == "__main__":
    sys.exit(main())
