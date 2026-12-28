# HPC Chiparama Consulting website

Draft for review.

## Build and preview

```bash
python3 src/build.py
python3 -m http.server 4173 --directory site
```

Then open http://localhost:4173. Edit files in `src/`; `site/` is generated.

## Before launch

- Fill the contact, email, phone and address placeholders, and connect the contact form.
- Confirm combined leadership titles; add photos and biographies still missing.
- Have the privacy policy and terms written and reviewed.
- Check image rights (see `src/images/CREDITS.txt`) and replace stock photos where possible.
- Remove the `noindex` tag set in `src/build.py`.
