# TEXTILE PRINT

Showcase website for custom-printed home textiles, with ordering through WhatsApp.
موقع عرض للأقمشة المطبوعة للمنزل، والطلب عن طريق واتساب.

## Sections | الأقسام

| Folder | القسم | Section |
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

Upload each image to the matching section folder in the repository. Both the simple root folder and the original automatic folder work. For clocks, for example, either path is accepted:

- `clocks/clocks-013.jpg`
- `images/auto/clocks/clocks-013.jpg`

The same applies to other sections (for example `pillows/pillows-002.jpg`). The site accepts `.jpg`, `.jpeg`, `.png`, and `.webp`. Use the section name followed by a hyphen and a number, such as `clocks-013.jpg`.

After you commit the upload to the `main` branch, GitHub Actions automatically copies images from supported section folders into the website's image folder, rebuilds `images/index.json`, and publishes the update. You do not need to edit the index or website code.

Optional: add a text file with the same name (for example `clocks-013.txt`): first line = title, remaining lines = description.

Rules:
- 12 images per page; pagination is automatic.
- Images stay in number order: 001–012 on page 1, 013–024 on page 2, and so on. The highest number carries the "جديد" badge wherever it appears.
- Without a txt file, the title is generated automatically (for example "ساعات مطبوعة 013").
- Recommended image size: about 1200px wide, under 300 KB.

## Site files

- `images/site/hero.jpg`: header image
- `images/site/cats/<section>.jpg`: cover image for each section card on the home page
- `images/site/logo.png`: transparent PNG logo, displayed instead of the text logo

## Deploy

Settings → Pages → Deploy from a branch → `main` / `(root)`.
The image workflow needs Actions write permission; it is declared in the workflow file.

## Security

Do not commit passwords or API keys. This project does not need any.
