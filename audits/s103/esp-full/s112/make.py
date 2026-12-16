"""make.py SEEDS ONLY LIMIT_HOURS SLUG [--test]: push one slice as a private Kaggle CPU notebook with internet (Kaggle API, kernels/push)."""
import json, sys, urllib.request, os
seeds, only, limit, slug = sys.argv[1:5]
text = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "notebook.py")).read().replace("@SEEDS@", seeds).replace("@ONLY@", only).replace("@LIMIT@", limit)
body = {"slug": "bettertobestresearch/" + slug, "newTitle": slug, "text": text, "language": "python", "kernelType": "script", "isPrivate": True,
        "enableGpu": False, "enableTpu": False, "enableInternet": True, "datasetDataSources": [], "competitionDataSources": [], "kernelDataSources": [], "categoryIds": []}
req = urllib.request.Request("https://www.kaggle.com/api/v1/kernels/push", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}, method="POST")
try: print(urllib.request.urlopen(req).read().decode())
except urllib.error.HTTPError as e: print(e.code, e.read().decode()[:500])
