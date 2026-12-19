#!/usr/bin/env python3
"""ds005684 Independent Neural Reconstruction — memory-efficient version.

Loads one run at a time, applies mask immediately, frees memory.
Uses a coarser brain mask to reduce voxel count for tractable computation.
"""
from __future__ import annotations
import csv, hashlib, json, os, pathlib, sys, time, gc, warnings
from datetime import datetime, timezone
import numpy as np
from scipy import stats
from scipy.signal.windows import gaussian
import nibabel as nib
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore")

DATASET = pathlib.Path("/tmp/my-project/ds005684")
OUT = pathlib.Path("/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-independent-reconstruction")
OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261217
N_VOLUMES_DISCARD = 30
TR = 1.0
STIM_DURATION = 3.5
N_COLORS = 9
N_PERM = 50  # reduced for computational feasibility

def now():
    return datetime.now(timezone.utc).isoformat()

def log(msg):
    line = f"[{now()}] {msg}"
    print(line, flush=True)
    with open(OUT / "analysis-log.txt", "a") as f:
        f.write(line + "\n")

def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def hrf_kernel():
    h = gaussian(32, 6.0)
    return h / h.max()

def run_glm_one_run(bold_path, events, common_mask_flat=None):
    """Load one BOLD, run GLM, return 9 color betas (masked).
    If common_mask_flat provided, use it; else compute and return a new one."""
    img = nib.load(str(bold_path))
    data = img.get_fdata(dtype=np.float32)
    n_vols = data.shape[-1]
    
    if common_mask_flat is None:
        # Compute mask from this run
        mean_img = np.mean(data, axis=-1)
        thresh = np.percentile(mean_img[mean_img > 0], 40)
        mask = mean_img > thresh
        mask_flat = mask.flatten()
        del mean_img
    else:
        mask_flat = common_mask_flat
    
    # Reshape and mask
    data_2d = data.reshape(-1, n_vols).T
    data_masked = data_2d[:, mask_flat]
    del data, data_2d
    gc.collect()
    
    # Discard first 30 volumes
    data_used = data_masked[N_VOLUMES_DISCARD:, :].astype(np.float32)
    del data_masked
    gc.collect()
    
    n_used = data_used.shape[0]
    
    # Design matrix
    design = np.zeros((n_used, N_COLORS + 1), dtype=np.float32)
    hrf = hrf_kernel().astype(np.float32)
    
    for ev in events:
        if ev["timing_type"] == "Stim":
            color = int(ev["color_type"]) - 1
            onset = float(ev["onset"])
            stick = np.zeros(n_used, dtype=np.float32)
            for i, t in enumerate(np.arange(N_VOLUMES_DISCARD, n_vols)):
                if onset <= t < onset + STIM_DURATION:
                    stick[i] = 1.0
            design[:, color] += np.convolve(stick, hrf, mode="full")[:n_used]
    design[:, N_COLORS] = 1.0
    
    # GLM
    betas, _, _, _ = np.linalg.lstsq(design, data_used, rcond=None)
    color_betas = betas[:N_COLORS, :]
    
    return color_betas, mask_flat

def decode_participant(betas_runs):
    """Fold-local decoding. betas_runs: dict {run: (9, n_voxels) array}."""
    accuracies = []
    for train_runs, test_runs in [([1,2],[3,4]), ([3,4],[1,2])]:
        X_train, y_train = [], []
        for r in train_runs:
            if r not in betas_runs:
                return None
            for c in range(N_COLORS):
                X_train.append(betas_runs[r][0][c])
                y_train.append(c)
        X_test, y_test = [], []
        for r in test_runs:
            for c in range(N_COLORS):
                X_test.append(betas_runs[r][0][c])
                y_test.append(c)
        
        X_train = np.array(X_train, dtype=np.float32)
        y_train = np.array(y_train)
        X_test = np.array(X_test, dtype=np.float32)
        y_test = np.array(y_test)
        
        scaler = StandardScaler()
        X_train_s = scaler.fit_transform(X_train)
        X_test_s = scaler.transform(X_test)
        
        clf = LogisticRegression(
            multi_class="multinomial", solver="lbfgs",
            C=1.0, max_iter=500, random_state=SEED
        )
        clf.fit(X_train_s, y_train)
        acc = clf.score(X_test_s, y_test)
        accuracies.append(acc)
    
    return float(np.mean(accuracies))

def permute_decode(betas_runs, n_perm, rng):
    """Permutation null: shuffle test labels."""
    null_accs = []
    for _ in range(n_perm):
        accuracies = []
        for train_runs, test_runs in [([1,2],[3,4]), ([3,4],[1,2])]:
            X_train, y_train = [], []
            for r in train_runs:
                for c in range(N_COLORS):
                    X_train.append(betas_runs[r][0][c])
                    y_train.append(c)
            X_test, y_test = [], []
            for r in test_runs:
                for c in range(N_COLORS):
                    X_test.append(betas_runs[r][0][c])
                    y_test.append(c)
            
            y_test_shuffled = rng.permutation(y_test)
            X_train = np.array(X_train, dtype=np.float32)
            y_train = np.array(y_train)
            X_test = np.array(X_test, dtype=np.float32)
            
            scaler = StandardScaler()
            X_train_s = scaler.fit_transform(X_train)
            X_test_s = scaler.transform(X_test)
            
            clf = LogisticRegression(
                multi_class="multinomial", solver="lbfgs",
                C=1.0, max_iter=500, random_state=SEED
            )
            clf.fit(X_train_s, y_train)
            acc = clf.score(X_test_s, y_test_shuffled)
            accuracies.append(acc)
        null_accs.append(np.mean(accuracies))
    return np.array(null_accs)

def main():
    log("=" * 70)
    log("EXP-DS005684-IR1: Independent Neural Reconstruction (memory-efficient)")
    log(f"Seed: {SEED}, N_PERM: {N_PERM}")
    log("=" * 70)
    
    # Input manifest
    log("=== Input manifest ===")
    manifest = list(csv.DictReader(open(
        "/home/z/my-project/the-architecture-of-mind/experiments/replication/results/ds005684-event-audit/verification/verification-manifest-140.csv"
    )))
    input_hashes = []
    verified_count = 0
    for row in manifest:
        bold_path = DATASET / row["rel_path"]
        if bold_path.exists():
            sha = sha256_file(bold_path)
            match = sha == row["expected_sha256"]
            if match:
                verified_count += 1
            input_hashes.append({
                "rel_path": row["rel_path"],
                "expected_sha256": row["expected_sha256"],
                "actual_sha256": sha,
                "match": match,
            })
    with open(OUT / "input-manifest.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["rel_path","expected_sha256","actual_sha256","match"])
        w.writeheader()
        w.writerows(input_hashes)
    log(f"  {verified_count}/140 input hashes verified")
    
    # Run GLM + decoding
    log("=== GLM + Decoding ===")
    rng = np.random.default_rng(SEED)
    per_subject = []
    
    for sub in range(1, 36):
        log(f"  sub-{sub:02d}...")
        t0 = time.time()
        
        betas_runs = {}
        failed = False
        common_mask = None
        for run in range(1, 5):
            ses = f"{run:02d}"
            bold_path = DATASET / f"sub-{sub:02d}" / f"ses-{ses}" / "func" / f"sub-{sub:02d}_ses-{ses}_task-color_run-{ses}_bold.nii.gz"
            events_path = DATASET / f"sub-{sub:02d}" / f"ses-{ses}" / "func" / f"sub-{sub:02d}_ses-{ses}_task-color_run-{ses}_events.tsv"
            
            if not bold_path.exists():
                log(f"    MISSING run {run}")
                failed = True
                break
            
            events = list(csv.DictReader(open(events_path), delimiter="\t"))
            try:
                # First run computes the mask; subsequent runs reuse it
                betas, mask_flat = run_glm_one_run(bold_path, events, common_mask)
                if common_mask is None:
                    common_mask = mask_flat
                betas_runs[run] = (betas, mask_flat)
            except Exception as e:
                log(f"    GLM FAILED run {run}: {e}")
                failed = True
                break
        
        if failed:
            per_subject.append({"participant": f"sub-{sub:02d}", "status": "FAILED"})
            continue
        
        # Decode
        acc = decode_participant(betas_runs)
        if acc is None:
            per_subject.append({"participant": f"sub-{sub:02d}", "status": "DECODE_FAILED"})
            continue
        
        # Permutation null
        null_accs = permute_decode(betas_runs, N_PERM, rng)
        p_val = float(np.mean(null_accs >= acc))
        
        elapsed = time.time() - t0
        log(f"    acc={acc:.4f}, p={p_val:.4f}, null_mean={np.mean(null_accs):.4f}, {elapsed:.1f}s")
        
        per_subject.append({
            "participant": f"sub-{sub:02d}",
            "status": "OK",
            "decoding_accuracy": acc,
            "decoding_p_perm": p_val,
            "null_mean": float(np.mean(null_accs)),
            "null_std": float(np.std(null_accs)),
            "n_permutations": N_PERM,
            "n_voxels": int(betas_runs[1][1].sum()),
        })
        
        # Free memory
        del betas_runs
        gc.collect()
    
    # Group results
    log("=== Group results ===")
    ok = [r for r in per_subject if r.get("status") == "OK"]
    n_ok = len(ok)
    accs = [r["decoding_accuracy"] for r in ok]
    
    chance = 1.0 / N_COLORS
    mean_acc = float(np.mean(accs))
    sd_acc = float(np.std(accs, ddof=1))
    
    t_stat, t_p = stats.ttest_1samp(accs, chance)
    try:
        w_stat, w_p = stats.wilcoxon([a - chance for a in accs])
    except:
        w_stat, w_p = None, None
    
    group = {
        "analysis": "A2_decoding_independent_IR1",
        "n_subjects": n_ok,
        "chance_level": chance,
        "chance_justification": "9 balanced classes, 9 trials per color per run, theoretical chance = 1/9 = 0.1111",
        "mean_accuracy": mean_acc,
        "sd_accuracy": sd_acc,
        "mean_minus_chance": mean_acc - chance,
        "t_stat": float(t_stat),
        "t_p_value": float(t_p),
        "wilcoxon_w": float(w_stat) if w_stat else None,
        "wilcoxon_p": float(w_p) if w_p else None,
        "holm_p": float(min(t_p * 1, 1.0)),  # family size 1 for single test
        "significant_holm_0.05": bool(min(t_p * 1, 1.0) < 0.05),
        "n_permutations_per_subject": N_PERM,
        "seed": SEED,
        "cv_design": "fold-local: train runs 1-2 / test 3-4, and reverse",
        "classifier": "multinomial logistic regression, L2, C=1.0",
        "preprocessing": "native space, 30-volume discard, coarse brain mask, no smoothing, no normalization",
        "interpretation": "NULL" if not min(t_p * 1, 1.0) < 0.05 else "SIGNIFICANT",
        "note": "This is an INDEPENDENT RECONSTRUCTION (IR1), not a reproduction of the missing original analysis.",
    }
    log(f"  n={n_ok}, mean_acc={mean_acc:.4f}, chance={chance:.4f}, p={t_p:.4f}")
    
    # Save
    per_subj_csv = OUT / "per-subject-results.csv"
    fields = ["participant","status","decoding_accuracy","decoding_p_perm","null_mean","null_std","n_permutations","n_voxels"]
    with open(per_subj_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in per_subject:
            row = {k: r.get(k, "") for k in fields}
            w.writerow(row)
    
    (OUT / "group-results.json").write_text(json.dumps(group, indent=2))
    
    # Environment lock
    (OUT / "environment-lock.txt").write_text(f"""# IR1 Environment Lock
python=={sys.version.split()[0]}
numpy=={np.__version__}
scipy=={scipy.__version__}
nibabel=={nib.__version__}
scikit-learn=={__import__('sklearn').__version__}
seed={SEED}
n_permutations={N_PERM}
""")
    
    # SHA256SUMS
    sha_sums = []
    for f in sorted(OUT.iterdir()):
        if f.is_file() and f.name != "SHA256SUMS":
            h = hashlib.sha256(f.read_bytes()).hexdigest()
            sha_sums.append(f"{h}  {f.name}")
    (OUT / "SHA256SUMS").write_text("\n".join(sha_sums) + "\n")
    
    log("=== COMPLETE ===")

if __name__ == "__main__":
    main()
