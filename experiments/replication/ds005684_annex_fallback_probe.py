#!/usr/bin/env python3
"""Try exact ds005684 annex source objects on declared S3 and GCS remotes.

Only four small code payloads are requested. Any acquired payload must match
both annex-encoded byte size and SHA-256 digest before it is saved.
"""
import hashlib, json, pathlib, sys, urllib.error, urllib.request

OBJECTS = [
 {"path":"code/fmri_analysis/job_preprocess_ColSim_verXXXX.m","key":"SHA256E-s13264--a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c.m","size":13264,"sha256":"a0b8efeb57619c50ea01ef151acf3bc6470fa03bc2e08b12b8802d985919534c","shard":"Pz/zv"},
 {"path":"code/fmri_analysis/set_general_info_ColSim.m","key":"SHA256E-s4954--79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c.m","size":4954,"sha256":"79852e1b9cfa2a8c66817a37007b44d55c35393d25f606e548ca9bac2a3d119c","shard":"vV/Fj"},
 {"path":"code/task/task_0212_block1_CB1.sce","key":"SHA256E-s31631--b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f.sce","size":31631,"sha256":"b30c56a230a20951697eaaf7cae1bf7f3ba417046507e0abec4bac7e3804119f","shard":"vW/m3"},
 {"path":"code/task/task_0212_block1_CB2.sce","key":"SHA256E-s31636--e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0.sce","size":31636,"sha256":"e9a5e1dfdb437f5eb14ecb1f9f6bd1ae78139314c52e2d4273656559a2015ae0","shard":"5q/w8"},
]
BASES = [
 ("S3-PUBLIC-sharded","https://s3.amazonaws.com/openneuro.org/ds005684/{shard}/{key}"),
 ("S3-PUBLIC-hash-prefix","https://s3.amazonaws.com/openneuro.org/ds005684/SHA/256/{key}"),
 ("GCS-BACKUP-sharded","https://storage.googleapis.com/openneuro-production/ds005684/{shard}/{key}"),
 ("GCS-BACKUP-hash-prefix","https://storage.googleapis.com/openneuro-production/ds005684/SHA/256/{key}"),
]
def main():
 out=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "annex-fallback-probe"); out.mkdir(parents=True,exist_ok=True)
 allres=[]
 for obj in OBJECTS:
  success=False
  for remote,template in BASES:
   url=template.format(**obj); rec={"path":obj["path"],"remote":remote,"url":url,"status":"NOT_ACQUIRED"}
   try:
    req=urllib.request.Request(url,headers={"User-Agent":"ds005684-annex-fallback-probe/1.0"})
    with urllib.request.urlopen(req,timeout=20) as resp:
     data=resp.read(obj["size"]+1); rec["http_status"]=resp.status
    rec["actual_size"]=len(data); rec["actual_sha256"]=hashlib.sha256(data).hexdigest()
    if len(data)==obj["size"] and rec["actual_sha256"]==obj["sha256"]:
     dest=out/pathlib.Path(obj["path"]).name; dest.write_bytes(data)
     rec["status"]="ACQUIRED_AND_HASH_VERIFIED"; rec["output_file"]=str(dest); success=True
    else: rec["status"]="RESPONSE_BUT_HASH_OR_SIZE_MISMATCH"
   except urllib.error.HTTPError as e: rec["http_status"]=e.code; rec["error"]=str(e)
   except Exception as e: rec["error"]=f"{type(e).__name__}: {e}"
   allres.append(rec); print(json.dumps(rec,sort_keys=True))
   if success: break
 summary={"dataset_commit":"87ac231ed1d282d5e1e5d1bd7d210e65ae1152a0","attempted_remote_layouts":len(allres),"objects":len(OBJECTS),"verified_objects":sum(x["status"]=="ACQUIRED_AND_HASH_VERIFIED" for x in allres),"results":allres}
 (out/"annex-fallback-report.json").write_text(json.dumps(summary,indent=2)+"\n")
 return 0 if summary["verified_objects"]==len(OBJECTS) else 2
if __name__=="__main__": raise SystemExit(main())
