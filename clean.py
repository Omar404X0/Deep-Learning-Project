import os, json
from PIL import Image

ROOT = r"C:\All Projects\deep\CarDD_release\CarDD_release\CarDD_COCO"
OUT = os.path.join(ROOT, "clean_annotations")
os.makedirs(OUT, exist_ok=True)

def image_ok(path):
    if not os.path.exists(path):
        return False
    try:
        with Image.open(path) as im:
            im.verify()
        return True
    except Exception:
        return False

def annotation_ok(a, img):
    x, y, w, h = a["bbox"]
    if w <= 1 or h <= 1:
        return False
    if x < 0 or y < 0 or x + w > img["width"] + 1 or y + h > img["height"] + 1:
        return False
    seg = a.get("segmentation")
    if isinstance(seg, list) and any(len(p) < 6 for p in seg):
        return False
    return True

for split in ["train", "val", "test"]:
    data = json.load(open(os.path.join(ROOT, "annotations", f"instances_{split}2017.json"), encoding="utf-8"))
    img_dir = os.path.join(ROOT, f"{split}2017")

    good_imgs = {}
    for img in data["images"]:
        if image_ok(os.path.join(img_dir, img["file_name"])):
            good_imgs[img["id"]] = img

    good_anns = [a for a in data["annotations"]
                 if a["image_id"] in good_imgs and annotation_ok(a, good_imgs[a["image_id"]])]

    ids_with_ann = {a["image_id"] for a in good_anns}
    final_imgs = [i for i in good_imgs.values() if i["id"] in ids_with_ann]

    data["images"] = final_imgs
    data["annotations"] = good_anns
    json.dump(data, open(os.path.join(OUT, f"instances_{split}2017.json"), "w", encoding="utf-8"))

    print(f"{split}: {len(final_imgs)} images | {len(good_anns)} annotations")

print("Done:", OUT)