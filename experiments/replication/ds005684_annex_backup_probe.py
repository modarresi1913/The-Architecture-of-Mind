#!/usr/bin/env python3
"""Probe the configured GCS backup for four pinned ds005684 annex code objects.

This is an access test only. Payloads are retained only after exact size and
SHA-256 verification. No credentials or dataset-wide downloads are used.
"""
from __future__ import annotations
import hashlib, json, pathlib, sys, urllib.error, urllib.request

BASE = "https://storage.googleapis.com/openneuro-production/ds005684"
OBJECTS = [
 ("code/fmri_analysis/job_preprocess_ColSim_verXXXX.m","SHA256E-s13264--a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c.m",13264,"a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c"),
 ("code/fmri_analysis/set_general_info_ColSim.m","SHA256E-s4954--79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c.m",4954,"79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c"),
 ("code/task/task_0212_block1_CB1.sce","SHA256E-s31631--b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f.sce",31631,"b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f"),
 ("code/task/task_0212_block1_CB2.sce","SHA256E-s31636--e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0.sce",31636,"e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0"),
]
def main():
 out=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "annex-backup-probe-output"); out.mkdir(parents=True,exist_ok=True)
 results=[]
 for path,key,size,digest in OBJECTS:
  url=f"{BASE}/{key[:3]}/{key[3:6]}/{key}"
  rec={"path":path,"key":key,"expected_size":size,"expected_sha256":digest,"url":url,"status":"NOT_ACQUIRED"}
  try:
   req=urllib.request.Request(url,headers={"User-Agent":"ds005684-annex-backup-probe/1.0"})
   with urllib.request.urlopen(req,timeout=30) as resp:
    data=resp.read(size+1); rec["http_status"]=resp.status
   actual=hashlib.sha256(data).hexdigest()
   rec.update(actual_size=len(data),actual_sha256=actual)
   if len(data)==size and actual==digest:
    target=out/pathlib.Path(path).name; target.write_bytes(data); rec.update(status="ACQUIRED_AND_HASH_VERIFIED",output_file=str(target))
   else: rec["status"]="RESPONSE_RECEIVED_BUT_HASH_OR_SIZE_MISMATCH"
  except urllib.error.HTTPError as e: rec.update(http_status=e.code,error=str(e))
  except Exception as e: rec["error"]=f"{type(e).__name__}: {e}"
  results.append(rec); print(json.dumps(rec,sort_keys=True))
 report={"dataset_commit":"87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0","source":"git-annex branch remote.log GCS backup endpoint","attempted_objects":len(results),"verified_objects":sum(x["status"]=="ACQUIRED_AND_HASH_VERIFIED" for x in results),"results":results}
 (out/"annex-backup-probe-report.json").write_text(json.dumps(report,indent=2)+"\n")
 return 0 if report["verified_objects"]==len(results) else 2
if __name__=="__main__": raise SystemExit(main())
