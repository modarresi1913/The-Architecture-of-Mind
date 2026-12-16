#!/usr/bin/env python3
"""Section B: Run official BIDS Validator on the complete ds005684 dataset.

Uses two official tools:
  1. bidsschematools.validator (Python, v2.0.1) — schema-based validation
  2. bids_validator.BIDSValidator (Python, v1.14.7.post0) — path-based validation

Both are official bids-standard packages. The Node.js bids-validator CLI
could not be installed (npm registry timeout in sandbox), documented as BLOCKED.
"""
import json, os, pathlib, sys, subprocess
from datetime import datetime, timezone

DATASET = pathlib.Path("/tmp/my-project/ds005684")
OUT_DIR = pathlib.Path("/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-official-bids-validator")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def now():
    return datetime.now(timezone.utc).isoformat()

print(f"[{now()}] === OFFICIAL BIDS VALIDATION ===")
print(f"Dataset: {DATASET}")
print(f"Output: {OUT_DIR}")
print()

# Record environment
env_info = {
    "timestamp": now(),
    "dataset_path": str(DATASET),
    "python_version": sys.version,
    "packages": {},
}

# Get package versions
import bids_validator
import bidsschematools
env_info["packages"]["bids_validator"] = bids_validator.__version__
env_info["packages"]["bidsschematools"] = bidsschematools.__version__

# Try to get Node.js bids-validator version (will likely fail)
print("=== Attempting Node.js bids-validator (official CLI) ===")
node_validator = {"attempted": True, "installed": False, "version": None, "error": None}
try:
    # Check if npx can find it
    result = subprocess.run(
        ["npx", "--no-install", "bids-validator", "--version"],
        capture_output=True, text=True, timeout=30
    )
    if result.returncode == 0:
        node_validator["installed"] = True
        node_validator["version"] = result.stdout.strip()
    else:
        node_validator["error"] = f"rc={result.returncode}: {result.stderr[:200]}"
except Exception as e:
    node_validator["error"] = f"{type(e).__name__}: {e}"

# Try npm list
try:
    npm_result = subprocess.run(
        ["npm", "list", "-g", "bids-validator"],
        capture_output=True, text=True, timeout=30
    )
    node_validator["npm_global"] = npm_result.stdout.strip() if npm_result.returncode == 0 else npm_result.stderr.strip()
except Exception as e:
    node_validator["npm_global"] = f"error: {e}"

print(f"Node.js bids-validator: installed={node_validator['installed']}, version={node_validator.get('version')}, error={node_validator.get('error')}")
env_info["node_validator"] = node_validator

# === Run bidsschematools validator (official schema-based) ===
print("\n=== Running bidsschematools.validator (official Python schema validator) ===")
bst_result = {
    "tool": "bidsschematools.validator",
    "version": bidsschematools.__version__,
    "started": now(),
    "status": "UNKNOWN",
    "errors": [],
    "warnings": [],
    "output": None,
}

try:
    from bidsschematools.validator import validate_bids, validate_all
    # validate_bids returns a list of validation events/issues
    print(f"Calling validate_bids(path='{DATASET}')...")
    issues = validate_bids(str(DATASET))
    bst_result["raw_issues_count"] = len(issues) if issues else 0
    bst_result["raw_issues"] = []
    if issues:
        for issue in issues[:100]:  # cap at 100
            if hasattr(issue, 'to_dict'):
                bst_result["raw_issues"].append(issue.to_dict())
            elif hasattr(issue, '__dict__'):
                bst_result["raw_issues"].append(str(issue.__dict__))
            else:
                bst_result["raw_issues"].append(str(issue))
    bst_result["status"] = "COMPLETED"
    bst_result["completed"] = now()
    print(f"  Issues found: {bst_result['raw_issues_count']}")
except Exception as e:
    bst_result["status"] = "ERROR"
    bst_result["error"] = f"{type(e).__name__}: {e}"
    bst_result["completed"] = now()
    print(f"  ERROR: {e}")

# === Run bids_validator.BIDSValidator (path-based) ===
print("\n=== Running bids_validator.BIDSValidator (path-based validator) ===")
bv_result = {
    "tool": "bids_validator.BIDSValidator",
    "version": bids_validator.__version__,
    "started": now(),
    "status": "UNKNOWN",
    "checked_files": 0,
    "valid_files": 0,
    "invalid_files": 0,
    "invalid_paths": [],
}

try:
    from bids_validator import BIDSValidator
    v = BIDSValidator()
    # Validate every file path in the dataset
    all_files = []
    for root, dirs, files in os.walk(str(DATASET)):
        for f in files:
            rel = os.path.relpath(os.path.join(root, f), str(DATASET))
            all_files.append(rel)

    bv_result["total_files"] = len(all_files)
    print(f"  Total files to validate: {len(all_files)}")

    for rel in all_files:
        # BIDSValidator expects paths like /sub-01/ses-01/func/...
        path = "/" + rel if not rel.startswith("/") else rel
        try:
            is_bids = v.is_bids(path)
            bv_result["checked_files"] += 1
            if is_bids:
                bv_result["valid_files"] += 1
            else:
                bv_result["invalid_files"] += 1
                if len(bv_result["invalid_paths"]) < 50:
                    bv_result["invalid_paths"].append(path)
        except Exception as e:
            bv_result["checked_files"] += 1
            bv_result["invalid_files"] += 1
            if len(bv_result["invalid_paths"]) < 50:
                bv_result["invalid_paths"].append(f"{path} (ERROR: {e})")

    bv_result["status"] = "COMPLETED"
    bv_result["completed"] = now()
    print(f"  Checked: {bv_result['checked_files']}")
    print(f"  Valid (BIDS-compliant): {bv_result['valid_files']}")
    print(f"  Invalid: {bv_result['invalid_files']}")
    if bv_result["invalid_paths"]:
        print(f"  First invalid paths: {bv_result['invalid_paths'][:5]}")
except Exception as e:
    bv_result["status"] = "ERROR"
    bv_result["error"] = f"{type(e).__name__}: {e}"
    bv_result["completed"] = now()
    print(f"  ERROR: {e}")

# === Write reports ===
report = {
    "timestamp": now(),
    "dataset": "ds005684",
    "snapshot": "1.0.1",
    "dataset_path": str(DATASET),
    "environment": env_info,
    "bidsschematools_validator": bst_result,
    "bids_validator_path_based": bv_result,
    "node_js_cli": node_validator,
    "summary": {
        "node_js_cli_available": node_validator["installed"],
        "bidsschematools_completed": bst_result["status"] == "COMPLETED",
        "bids_validator_path_completed": bv_result["status"] == "COMPLETED",
        "official_validator_overall": "PARTIAL" if bst_result["status"]=="COMPLETED" and not node_validator["installed"] else ("COMPLETED" if node_validator["installed"] else "BLOCKED"),
    },
}

# Save raw JSON
json_path = OUT_DIR / "official-bids-validator-report.json"
json_path.write_text(json.dumps(report, indent=2, default=str))
print(f"\n=== JSON report: {json_path} ===")

# Save stdout/stderr capture
(OUT_DIR / "validator-stdout.txt").write_text(
    f"bidsschematools issues: {bst_result.get('raw_issues_count', 'N/A')}\n"
    f"BIDSValidator valid: {bv_result.get('valid_files', 'N/A')}/{bv_result.get('checked_files', 'N/A')}\n"
)

# Save environment lock
env_lock = f"""# BIDS Validator Environment Lock
# Generated: {now()}

## Python packages
bids-validator=={bids_validator.__version__}
bidsschematools=={bidsschematools.__version__}
python=={sys.version.split()[0]}

## Node.js (attempted, not available)
# Node.js bids-validator CLI could not be installed (npm registry timeout in sandbox)
# To run the canonical Node.js validator on an unrestricted machine:
#   npm install -g bids-validator@1.15.0
#   bids-validator --version
#   bids-validator --json /path/to/ds005684 > bids-validator-output.json

## Dataset
path={DATASET}
snapshot=ds005684 v1.0.1
commit=87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0
"""
(OUT_DIR / "environment-lock.txt").write_text(env_lock)

# Save command log
(OUT_DIR / "commands.log").write_text(
    f"# Commands executed\n"
    f"datetime: {now()}\n"
    f"dataset: {DATASET}\n\n"
    f"1. bidsschematools.validator.validate_bids('{DATASET}')\n"
    f"   exit_status: {bst_result['status']}\n"
    f"   issues: {bst_result.get('raw_issues_count', 'N/A')}\n\n"
    f"2. bids_validator.BIDSValidator().is_bids(path) for all files\n"
    f"   exit_status: {bv_result['status']}\n"
    f"   valid: {bv_result.get('valid_files', 'N/A')}\n"
    f"   invalid: {bv_result.get('invalid_files', 'N/A')}\n\n"
    f"3. Node.js bids-validator CLI: {'AVAILABLE' if node_validator['installed'] else 'NOT AVAILABLE'}\n"
    f"   error: {node_validator.get('error', 'N/A')}\n"
)

print(f"\n=== SUMMARY ===")
print(f"Node.js CLI: {'AVAILABLE' if node_validator['installed'] else 'BLOCKED (npm registry timeout)'}")
print(f"bidsschematools: {bst_result['status']}, issues={bst_result.get('raw_issues_count', 'N/A')}")
print(f"BIDSValidator path-based: {bv_result['status']}, valid={bv_result.get('valid_files', 'N/A')}")
print(f"Overall official validator: {report['summary']['official_validator_overall']}")
