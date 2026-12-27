"""Free-licence photos from Wikimedia Commons (shown from upload.wikimedia.org, credited at the bottom of each page)."""
from urllib.parse import quote
P={}
for l in '''buzz|DFC 2474 Busy night scene outside a brightly lit corner restaurant with diners gathered under string lights and traffic flowing along the street.jpg|PattayaPatrol|CC BY-SA 4.0|f/f9|Busy restaurant on a street corner at night
gate|Monument Villa. French Ambassador's Residence. Flags. Wrought iron gate. - Budapest, XII. district, Csaba street, 20 - ID. 8259.JPG|Globetrotter19|CC BY-SA 3.0|0/07|Grand yellow house behind an iron gate
villa|MGM - Villa Entry - 2008-10-03.jpg|Cygnusloop99|CC BY-SA 3.0|5/54|Luxury villa with palms and a gate
tram|Oklahoma City Streetcar - green car on 4th Street passing First United Methodist Church.jpg|Steve Morgan|CC BY-SA 4.0|f/fe|Modern green tram
smog|EAST RIVER AND MANHATTAN SKYLINE IN HEAVY SMOG - NARA - 548365 (restored).jpg|Chester Higgins, Jr.|Public domain|d/d0|City skyline in heavy smog
clean|Rathausbrücke über die Limmat, Rathaus und Limmatquai, Stadt Zürich-Altstadt ZH 20180908-jag9889.jpg|Jag9889|CC BY-SA 4.0|9/90|Clean riverside in an old city
jam|Driving Cars in a Traffic Jam.jpg|epSos.de|CC BY 2.0|e/e2|Traffic jam
gent|Cream, Shoreditch, London, UK (34409218183).jpg|Bex Walton|CC BY 2.0|0/0e|Trendy café in a former industrial area
derel|Porto Derelict Facade.JPG|TeWeBs|CC BY-SA 4.0|e/ec|Derelict building
devel|Waterfront Park at West Pilton - geograph.org.uk - 3930393.jpg|M J Richardson|CC BY-SA 2.0|8/80|New blocks of flats at the edge of a city
cram|Monster Building courtyard upward view Quarry Bay Hong Kong 2024 dllu.jpg|Daniel Lu|CC BY-SA 4.0|6/6a|Looking up between tightly packed blocks of flats
build|Dülmen, Baustelle "Ketteler Gärten" -- 2018 -- 1892.jpg|Dietmar Rabich|CC BY-SA 4.0|6/6f|Building site
royal|Flickr - europeanpeoplesparty - EPP Congress Warsaw (536).jpg|European People's Party|CC BY 2.0|c/cd|Long table laid for dinner in a palace
race|2023-04-23 Motorsport, ABB FIA Formula E World Championship, Berlin E-Prix 2023 1DX 1445 by Stepro.jpg|Steffen Prößdorf|CC BY-SA 4.0|0/04|Racing car on a track
brick|Efremov - 2026 - Brick texture of Khrushchev-type apartment house 01.jpg|Юрий Д.К.|CC BY 4.0|7/74|Brick wall
fridge|Food into a refrigerator - 20111002.jpg|Bretwa|CC0|0/09|Open fridge
crowd|Flushing Main St, Kissena Blvd, and 41 Av crowded intersection.jpg|Yanping Nora Soong|CC BY-SA 3.0|a/a7|Crowd crossing a busy street
castle|Belcastel 4.jpg|kallerna|CC BY-SA 4.0|b/bc|Castle above an old stone village
tunnel|Roman sewer in Cologne-7219.jpg|Raimond Spekking|CC BY-SA 4.0|7/7f|Old brick sewer
under|Brussels sewer museum (DSCF3589).jpg|Trougnouf (Benoit Brummer)|CC BY 4.0|5/5d|Dark sewer tunnel under a city
green|2018-03-03 Derelict building, Esplanada Doutor Frutuoso da Silva, Albufeira.JPG|Kolforn|CC BY-SA 4.0|a/a7|Abandoned house with peeling green paint
cranes|FrenchCathedral Mrz13 View02.jpg|A.Savin|CC BY-SA 3.0|9/9d|Cranes over the centre of Berlin
cranes2|Nanakramguda, Hyderabad - Emerging high-rise skyline with construction cranes and IT corridor towers.jpg|iMahesh|CC BY-SA 4.0|a/ab|New towers and cranes
desert|ISS036-E-48657 - View of Saudi Arabia.jpg|NASA|Public domain|c/c7|Saudi Arabia and the Red Sea from space
maglev|A maglev train coming out, Pudong International Airport, Shanghai.jpg|Alex Needham|Public domain|d/d1|Maglev train in Shanghai
detroit|Fisher-body-21-exterior-detroit-michigan.jpg|Dylan L. Tanner|CC BY-SA 4.0|f/ff|Abandoned car factory in Detroit
park|High Line, New York City, 20231001 1806 1489.jpg|Jakub Hałun|CC BY 4.0|6/6c|The High Line park in New York
chem|Wesseling Germany LyondellBasell-01.jpg|CEphoto, Uwe Aranas|CC BY-SA 3.0|d/d1|Chemical works
bus|Bus 801 Limoilou.jpg|Wilfredo Rodríguez|CC BY-SA 4.0|5/58|City bus
mine|Bytom Bobrek coal mine.jpg|Adrian Tync|CC BY-SA 4.0|6/67|Coal mine
sunset|Cle Skyline April 2019.jpg|Erik Drost, ForestCityCle216|CC BY 2.0|4/4a|City skyline at sunset'''.split("\n"):
    k,t,by,lic,h,alt=l.split("|");P[k]=dict(t=t,by=by,lic=lic,h=h,alt=alt)
USED=[]
def url(k,w=960):
    if k not in USED: USED.append(k)
    n=quote(P[k]["t"].replace(" ","_"),safe="(),!-_.~'")
    n=n.replace("'","%27")
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{P[k]['h']}/{n}/{w}px-{n}"
def img(k,w=960): return f'<img src="{url(k,w)}" alt="{P[k]["alt"]}" loading="lazy" decoding="async">'
def credits():
    if not USED: return ""
    x="".join(f'<li>{P[k]["alt"]}: <a href="https://commons.wikimedia.org/wiki/File:{quote(P[k]["t"].replace(" ","_"))}">{P[k]["by"]}</a>, {P[k]["lic"]}, cropped</li>' for k in USED)
    return f'<details class="cred"><summary>Photo credits (Wikimedia Commons)</summary><ul>{x}</ul></details>'
