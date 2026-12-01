# TEXTILE PRINT

Showcase website for custom-printed home textiles, with ordering through WhatsApp.
موقع عرض للأقمشة المطبوعة للمنزل، والطلب عن طريق واتساب.

## Sections | الأقسام (image folders)

| Folder (`images/auto/...`) | القسم | Section |
|---|---|---|
| `pillows` | أغطية وسائد | Pillow covers |
| `duvet` | اغطية اللحافات | Duvet / quilt covers |
| `curtains` | ستائر | Curtains |
| `tablecloths` | مفارش | Tablecloths |
| `runners` | رنرز | Runners |
| `rugs` | سجاد فرو | Faux-fur rugs |
| `clocks` | ساعات مطبوعة | Printed clocks |
| `tapestry` | تابسترى | Fabric tapestry |

## Adding images | رفع الصور
1. Upload the image into its folder, e.g. `images/auto/pillows/pillows-001.jpg`.
   File name = `<folder>-<number>.jpg` (the number is a sequence: 001, 002, 003 ...).
2. Optional: add a text file with the same name, e.g. `pillows-001.txt`
   (first line = title, the rest = description).
3. GitHub Actions rebuilds `images/index.json` automatically (about 1 minute). Nothing else to edit.

Rules:
- 12 images per page, pagination is automatic.
- The highest number in each section carries the "جديد" badge and is shown first.
- Without a txt file the name is automatic (e.g. "ستائر 003").
- Recommended image size: about 1200px wide, under 300 KB.

## Site files
- `images/site/hero.jpg` : header image
- `images/site/cats/<section>.jpg` : cover image of each section card on the home page (replace the file with the same name to change it)
- `images/site/logo.png` : drop the logo here (transparent PNG); it replaces the text logo automatically

## Deploy
Settings → Pages → Deploy from a branch → `main` / `(root)`.
Also: Settings → Actions → General → Workflow permissions → **Read and write permissions**.

## Security
Do not commit passwords or API keys. This project does not need any.
