# Puts today's date (US Eastern) at the top right of the designed résumé, in the same type as WILLING TO TRAVEL.
# Run daily by .github/workflows/resume-date.yml (15 Dec, user: "Make the date update by itself").
import datetime, zoneinfo, pathlib, fitz
here = pathlib.Path(__file__).parent
d = fitz.open(here / "designed-base.pdf"); p = d[0]
ff = str(here / "Unbounded-Medium.ttf"); f = fitz.Font(fontfile=ff)
size = 6.5; tr = 40.84922 / 1000 * size                       # WILLING TO TRAVEL: Unbounded Medium 6.5pt, same tracking
day = datetime.datetime.now(zoneinfo.ZoneInfo("America/New_York")).date()
txt = day.strftime("%B ") + str(day.day) + day.strftime(", %Y"); txt = txt.upper()
w = sum(f.text_length(c, size) + tr for c in txt) - tr
x = 612 - 18 - w; y = 31.333333 * 0.75                          # right end 1/4" from the right edge, same baseline as WILLING TO TRAVEL
p.insert_font(fontname="UBM", fontfile=ff)
for c in txt:
    p.insert_text((x, y), c, fontname="UBM", fontsize=size, color=(1, 1, 1)); x += f.text_length(c, size) + tr
d.subset_fonts()
d.save(here.parent / "Timothy-M-Howard-Resume-Designed.pdf", garbage=3, deflate=True)
print(txt)
