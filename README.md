<div align="center">

<img src="assets/banner.svg" alt="CarDD Clean" width="100%"/>

<a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1200&color=38BDF8&center=true&vCenter=true&width=760&lines=Detect+dents%2C+scratches+and+cracks+on+cars;4%2C000+images+%C2%B7+6+damage+classes;COCO+format+%C2%B7+ready+for+YOLO+%26+Mask+R-CNN;Verified+and+reproducible+cleaning+script" alt="Typing animation"/></a>

<br/>

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Format](https://img.shields.io/badge/Format-COCO-f97316?style=for-the-badge)
![Tasks](https://img.shields.io/badge/Tasks-Detection%20%2B%20Segmentation-8b5cf6?style=for-the-badge)
![Data](https://img.shields.io/badge/Data-Verified-22c55e?style=for-the-badge)
![Made with](https://img.shields.io/badge/Made%20with-Pillow-ec4899?style=for-the-badge)

<br/>

**[Overview](#-overview) · [Dataset](#-dataset-at-a-glance) · [Cleaning](#-how-the-cleaning-works) · [Quick start](#-quick-start) · [Usage](#-using-the-clean-annotations) · [License](#%EF%B8%8F-license-and-credits)**

</div>

<img src="assets/divider.svg" width="100%" alt=""/>

## ✨ Overview

A cleaned and verified copy of the **[CarDD](https://cardd-ustc.github.io)** car damage dataset in COCO format, plus a small script that checks the data and rebuilds the clean annotation files.

Every image comes with **bounding boxes** and **segmentation masks** for each damage instance, so the same data works for **object detection** and **instance segmentation**.

> 🔒 The original files are **never modified**. The clean annotations are written to a separate folder.

<div align="center">

<img src="assets/stats.svg" alt="Dataset statistics" width="100%"/>

</div>

<img src="assets/divider.svg" width="100%" alt=""/>

## 📊 Dataset at a glance

<div align="center">

<img src="assets/splits.svg" alt="Train, val and test split" width="85%"/>

</div>

| Split | Images | Annotations |
|:-----:|:------:|:-----------:|
| 🟦 **train** | 2,816 | 6,211 |
| 🟩 **val** | 810 | 1,744 |
| 🟥 **test** | 374 | 785 |
| **Total** | **4,000** | **8,740** |

### 🎯 The 6 damage classes

<div align="center">

<img src="assets/classes.svg" alt="Instances per class" width="85%"/>

</div>

> ⚠️ **Classes are imbalanced.** `scratch` has about 11× more instances than `tire flat`. Keep this in mind when training and evaluating.

<img src="assets/divider.svg" width="100%" alt=""/>

## 🧹 How the cleaning works

<div align="center">

<img src="assets/pipeline.svg" alt="Cleaning pipeline" width="100%"/>

</div>

`clean.py` goes through each split (train, val, test) and:

1. **Keeps only images** that exist and open correctly.
2. **Keeps only annotations** that are valid: the box is not tiny, not outside the image, and the polygon has at least 3 points.
3. **Drops images** left without any annotation.
4. **Saves** the result to `clean_annotations/`.

<table>
<tr>
<td width="50%" valign="top">

### ✅ Checks that passed

- [x] All 4,000 images open and match the sizes in the JSON
- [x] No annotation without an image, and no image without annotations
- [x] No invalid boxes or polygons
- [x] No exact duplicate files, inside a split or between splits

> On this release the script removed nothing: the clean output matches the original counts exactly.

</td>
<td width="50%" valign="top">

### ❌ Not checked

- [ ] Near-duplicate images (same photo resized or cropped)
- [ ] Whether each label is correct (for example a `dent` labeled as `scratch`). That needs a manual review.

> This is a **structural** check. It does not replace a visual review of the labels.

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" alt=""/>

## 🗂️ Project structure

```text
.
├── assets/                    # README images
│   ├── banner.svg
│   ├── divider.svg
│   ├── stats.svg
│   ├── splits.svg
│   ├── classes.svg
│   └── pipeline.svg
├── data/                      # not tracked by git (see .gitignore)
│   └── CarDD_COCO/
│       ├── train2017/
│       ├── val2017/
│       ├── test2017/
│       ├── annotations/
│       │   ├── instances_train2017.json
│       │   ├── instances_val2017.json
│       │   ├── instances_test2017.json
│       │   └── image_info.xlsx
│       └── clean_annotations/ # created by clean.py
├── clean.py
├── requirements.txt
└── README.md
```

<img src="assets/divider.svg" width="100%" alt=""/>

## 🚀 Quick start

**1. Clone and install**

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
pip install -r requirements.txt
```

**2. Download the dataset** from the [official page](https://cardd-ustc.github.io) and extract it so you have `data/CarDD_COCO/`.

**3. Set the path** at the top of `clean.py`:

```python
ROOT = r"data/CarDD_COCO"
```

**4. Run**

```bash
python clean.py
```

Expected output:

```text
train: 2816 images | 6211 annotations
val: 810 images | 1744 annotations
test: 374 images | 785 annotations
Done: data/CarDD_COCO/clean_annotations
```

<img src="assets/divider.svg" width="100%" alt=""/>

## 🔍 Using the clean annotations

```python
import json

path = "data/CarDD_COCO/clean_annotations/instances_train2017.json"
data = json.load(open(path, encoding="utf-8"))

print(len(data["images"]), "images")
print(len(data["annotations"]), "annotations")
print([c["name"] for c in data["categories"]])
```

<details>
<summary><b>📖 What is inside a COCO annotation file?</b></summary>

<br/>

Each JSON file has three parts:

| Key | What it holds |
|:--|:--|
| `images` | One entry per image: id, file name, width, height |
| `annotations` | One entry per damage: image id, category id, bounding box `[x, y, w, h]`, segmentation polygon |
| `categories` | The 6 class names and their ids |

In short: the images are the questions, and the annotations are the answers that tell the model what damage is where.

</details>

<details>
<summary><b>💡 What can you build with it?</b></summary>

<br/>

| Task | How |
|:--|:--|
| **Damage detection** | Train YOLO or Faster R-CNN on the boxes |
| **Instance segmentation** | Train YOLOv8-seg or Mask R-CNN on the masks |
| **Severity estimate** (idea) | Compare the mask area to the image or car area and set your own thresholds |

</details>

<img src="assets/divider.svg" width="100%" alt=""/>

## ⚖️ License and credits

- The dataset belongs to its authors. The images come from Flickr and Shutterstock, and the official download requires accepting their terms. **Check the official terms before redistributing the images.**
- This repo does **not** include the images, only the cleaning code and documentation.
- `image_info.xlsx` is an extra metadata file shipped with the original release. The cleaning script does not use it.

**Please cite the original paper:**

```bibtex
@article{wang2023cardd,
  author  = {Wang, Xinkuang and Li, Wenjing and Wu, Zhongcheng},
  title   = {CarDD: A New Dataset for Vision-Based Car Damage Detection},
  journal = {IEEE Transactions on Intelligent Transportation Systems},
  year    = {2023},
  volume  = {24},
  number  = {7},
  pages   = {7202-7214},
  doi     = {10.1109/TITS.2023.3258480}
}
```

<div align="center">

If this helped you, leave a ⭐

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=120&section=footer" width="100%" alt=""/>

</div>
