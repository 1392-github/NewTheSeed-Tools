import os
import sys

from diff_match_patch import diff_match_patch
if len(sys.argv) >= 4:
    origin = sys.argv[1]
    new = sys.argv[2]
    result = sys.argv[3]
else:
    origin = input("원본 NewTheSeed의 templetes 폴더의 경로: ")
    new = input("수정한 templetes 폴더의 경로: ")
    result = input("패치 파일이 저장될 폴더: ")
dmp = diff_match_patch()

for file in os.listdir(new):
    originpath = os.path.join(origin, file)
    if not os.path.exists(originpath):
        print(f"{file} templete does not exists")
        continue
    with open(originpath, "r", encoding="utf-8") as f:
        org = f.read()
    with open(os.path.join(new, file), "r", encoding="utf-8") as f:
        ne = f.read()
        diff = dmp.diff_main(org, ne)
        dmp.diff_cleanupSemantic(diff)
        print(diff)
        with open(os.path.join(result, file), "w", encoding="utf-8") as f:
            f.write(dmp.patch_toText(dmp.patch_make(org, diff)))