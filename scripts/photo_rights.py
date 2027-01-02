"""Editorial photo register: only independently reviewed Commons files are allowed.

A filename, author, copyright licence and review date are one record. Automated
search results and expired cache metadata cannot add photos to this register.
Expand it only after inspecting the original file page and relevant rights.
"""
from hashlib import md5, sha256
from urllib.parse import quote, unquote, urlsplit
import re

CHECKED = "2026-12-22"
COMMONS = "https://commons.wikimedia.org/wiki/File:"
# Original Commons file pages inspected on the review date. The photo of a
# passport is an archive illustration of its design, not a current document.
DEC26_PHOTOS = {"View_North_along_Sandbank_Road_towards_Leitrim_Lodge_Wood_-_geograph.org.uk_-_3377018.jpg", "Wet_along_Drumbarley_Road_-_geograph.org.uk_-_8419237.jpg", "Close-up_of_the_key_with_house_keychain.jpg", "Lower_Addiscombe_Road,_Croydon_-_geograph.org.uk_-_1347219.jpg", "Hayes_Lane,_Beckenham,_Kent_-_geograph.org.uk_-_1234568.jpg", "Inner_London_Crown_Court_-_geograph.org.uk_-_3117455.jpg", "FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_(50615352046).jpg", "Clint_Eastwood_at_2010_New_York_Film_Festival.jpg"}
DEC27_PHOTOS = {"Home_Office,_2_Marsham_Street.jpg", "PSNI_Skoda_Octavia.jpg"}
DEC28_PHOTOS = {"McDonald's_drive-through_fast_food_-_geograph.org.uk_-_5615560.jpg"}
DEC29_FILM_PHOTOS = {"Police_van_on_Cathedral_Square,_Peterborough_-_geograph.org.uk_-_6276919.jpg", "Robert_Eggers_-_The_Witch,Fantastic_Fest_2015-1667_(28894993650)_(cropped).jpg","Robert_Downey_Jr_2014_Comic_Con.jpg","Shah_Rukh_Khan_at_Jab_Harry_Met_Sejal_new_song_launch_'Beech_Beech_Mein'.jpg","Greta_Gerwig_at_the_2024_Cannes_Film_Festival.jpg"}
DEC29_FILM_PHOTOS.update({'Dulwich_Village_-_geograph.org.uk_-_1182802.jpg', 'Timothée_Chalamet_2024.jpg', 'Canary_Wharf_-_40_Bank_Street.jpg'})
DEC29_FILM_PHOTOS.add("Edinburgh_,_Scottish_Parliament_Building_-_geograph.org.uk_-_4960135.jpg")
DEC30_PHOTOS = {'Grand_Arcade,_Wigan_-_geograph.org.uk_-_1414203.jpg', 'Cambridge-TL-cab-2.jpg', 'Baked_sliced_potatoes.jpg', 'Poundstretcher_-_geograph.org.uk_-_3813628.jpg', 'Dileep_2016.jpg', 'Leyhill_prison_-_geograph.org.uk_-_343694.jpg'}
DEC30_PHOTOS.update({'Redhill_bus_station_-_geograph.org.uk_-_1799270.jpg', 'First_Minister_John_Swinney.jpg'})
DEC30_PHOTOS.update(["Path_in_Jesmond_Dene_-_geograph.org.uk_-_4483699.jpg","London_Eye_-_New_Year_2020_Fireworks.jpg","Keighley_Town_Centre_-_geograph.org.uk_-_2913803.jpg"])
REGISTER = {
    # Original Commons file pages and licences reviewed 30 December 2026.
    "Path_in_Jesmond_Dene_-_geograph.org.uk_-_4483699.jpg": ("Paul Gillett / Geograph", "CC BY-SA 2.0"),
    "London_Eye_-_New_Year_2020_Fireworks.jpg": ("sergejf / Wikimedia Commons", "CC BY 2.0"),
    "Keighley_Town_Centre_-_geograph.org.uk_-_2913803.jpg": ("Mary and Angus Hogg / Geograph", "CC BY-SA 2.0"),
    # Original file pages reviewed 30 December 2026: CC BY-SA 2.0 and CC BY 4.0.
    'Redhill_bus_station_-_geograph.org.uk_-_1799270.jpg': ('Dr Neil Clifton / Geograph', 'CC BY-SA 2.0'),
    'First_Minister_John_Swinney.jpg': ('Scottish Government', 'CC BY 4.0'),
    # Wigan archive scene reviewed 30 December 2026 on Commons and Geograph.
    'Grand_Arcade,_Wigan_-_geograph.org.uk_-_1414203.jpg': ('Gary Rogers / Geograph', 'CC BY-SA 2.0'),
    # Commons original file reviewed 30 December 2026; dedicated to public domain by its author.
    'Cambridge-TL-cab-2.jpg': ('Benjah-bmm27 / Wikimedia Commons', 'Public domain'),
    # Original Commons file pages, authors and licences reviewed 30 December 2026.
    'Poundstretcher_-_geograph.org.uk_-_3813628.jpg': ('N Chadwick / Geograph', 'CC BY-SA 2.0'),
    'Dileep_2016.jpg': ('Arunmohanpavi / Wikimedia Commons', 'CC BY-SA 4.0'),
    'Leyhill_prison_-_geograph.org.uk_-_343694.jpg': ('Roger Cornfoot / Geograph', 'CC BY-SA 2.0'),
    # Original Commons file and CC BY 3.0 licence reviewed 30 December 2026.
    'Baked_sliced_potatoes.jpg': ('gran / Wikimedia Commons', 'CC BY 3.0'),
    # Original file and CC BY-SA 2.0 licence checked on 29 December 2026.
    "Edinburgh_,_Scottish_Parliament_Building_-_geograph.org.uk_-_4960135.jpg": ("Lewis Clarke / Geograph", "CC BY-SA 2.0"),
    # Original Commons pages and licences reviewed on 29 December 2026.
    'Canary_Wharf_-_40_Bank_Street.jpg': ('ell brown / Wikimedia Commons', 'CC BY 2.0'),
    'Dulwich_Village_-_geograph.org.uk_-_1182802.jpg': ('Peter Trimming / Geograph', 'CC BY-SA 2.0'),
    'Timothée_Chalamet_2024.jpg': ('ManoSolo13241324 / Wikimedia Commons', 'CC0 1.0'),

    # Original file pages checked 29 December 2026.
    "Police_van_on_Cathedral_Square,_Peterborough_-_geograph.org.uk_-_6276919.jpg": ("Paul Bryan / Geograph", "CC BY-SA 2.0"),
    "Robert_Eggers_-_The_Witch,Fantastic_Fest_2015-1667_(28894993650)_(cropped).jpg": ("Anna Hanks / Wikimedia Commons", "CC BY 2.0"),
    # File pages, authors and licences reviewed on 29 December 2026.
    "Robert_Downey_Jr_2014_Comic_Con.jpg": ("Gage Skidmore", "CC BY-SA 2.0"),
    "Shah_Rukh_Khan_at_Jab_Harry_Met_Sejal_new_song_launch_'Beech_Beech_Mein'.jpg": ("Bollywood Hungama", "CC BY 3.0"),
    "Greta_Gerwig_at_the_2024_Cannes_Film_Festival.jpg": ("Frank Sun / WikiPortraits", "CC BY-SA 4.0"),
    # Commons file page and Geograph licence checked on 28 December 2026.
    "McDonald's_drive-through_fast_food_-_geograph.org.uk_-_5615560.jpg": ("David Smith / Geograph", "CC BY-SA 2.0"),
    "PSNI_Skoda_Octavia.jpg": ("KeysAMX / Wikimedia Commons", "CC BY-SA 4.0"),
    # Original file page and CC BY-SA 2.0 licence inspected on 27 December 2026.
    "Home_Office,_2_Marsham_Street.jpg": ("Steph Gray / Wikimedia Commons", "CC BY-SA 2.0"),
    "View_North_along_Sandbank_Road_towards_Leitrim_Lodge_Wood_-_geograph.org.uk_-_3377018.jpg": ("Eric Jones / Geograph", "CC BY-SA 2.0"),
    "Wet_along_Drumbarley_Road_-_geograph.org.uk_-_8419237.jpg": ("Kenneth Allen / Geograph", "CC BY-SA 2.0"),
    # Original file pages and licence terms checked on 26 December 2026.
    "Close-up_of_the_key_with_house_keychain.jpg": ("Nenad Stojković (Shixart1985) / Wikimedia Commons", "CC BY 2.0"),
    "Lower_Addiscombe_Road,_Croydon_-_geograph.org.uk_-_1347219.jpg": ("Dr Neil Clifton / Geograph", "CC BY-SA 2.0"),
    "Hayes_Lane,_Beckenham,_Kent_-_geograph.org.uk_-_1234568.jpg": ("Stacey Harris / Geograph", "CC BY-SA 2.0"),
    "Inner_London_Crown_Court_-_geograph.org.uk_-_3117455.jpg": ("Stephen Craven / Geograph", "CC BY-SA 2.0"),
    "FIRE_BRIGADE_ON_CALL_OUT_-BELFAST_MAY_2015--167917_(50615352046).jpg": ("William Murphy / Wikimedia Commons", "CC BY-SA 2.0"),
    # These two archive images were independently reviewed on 2026-12-23.
    "Liberty_Road,_Carrickfergus_-_geograph.org.uk_-_1730059.jpg": ("Dean Molyneaux / Geograph", "CC BY-SA 2.0"),
    "Coalisland_heading_south.jpg": ("Kenneth Allen / Geograph", "CC BY-SA 2.0"),
    "Clint_Eastwood_at_2010_New_York_Film_Festival.jpg": ("Raffi Asdourian / Wikimedia Commons", "CC BY 2.0"),
    "British_biometric_passport.jpg": ("Stratforder", "Public domain"),
    "City_of_London_skyline_1.jpg": ("Dimitri Hon", "CC BY-SA 3.0"),
    "Westminster_palace.jpg": ("DaniKauf", "CC BY-SA 3.0"),
    "Royal_Courts_of_Justice_exterior_-_05.jpg": ("The wub", "CC BY-SA 4.0"),
    "Electric_Cinema,_Notting_Hill.jpg": ("Alexander White", "CC BY-SA 4.0"),
    "GWR_Hitachi_train_at_Paddington_Station,_London.jpg": ("Vouliagmeni", "CC BY-SA 4.0"),
    "Traffic_on_Romney_Road_in_Greenwich,_London.jpg": ("Daniel Case", "CC BY-SA 3.0"),
    "Coolkeeragh_Power_Station_-_geograph.org.uk_-_414768.jpg": ("Kenneth Allen / Geograph", "CC BY-SA 2.0"),
    "Sir_John_Moore_School_classroom_-_geograph.org.uk_-_1970303.jpg": ("John Vigar / Geograph", "CC BY-SA 2.0"),
    "Battersea_Park_Road,_junction_with_Queenstown_Road,_London_SW8_-_geograph.org.uk_-_666248.jpg": ("Stacey Harris / Geograph", "CC BY-SA 2.0"),
    "Clock_Tower_-_Palace_of_Westminster,_London_-_September_2006.jpg": ("Diliff", "CC BY 2.5"),
    "Royal_Courts_of_Justice._Strand.JPG": ("Dhowes9", "CC BY-SA 3.0"),
    "The_phone_lying_on_the_desk.jpg": ("Ibrohim Toxirov", "CC BY-SA 4.0"),
    "Smartphone_with_case_cover_on_table.jpg": ("Santeri Viinamäki", "CC BY-SA 4.0"),
    "VegetablesSupermarket.jpg": ("Raysonho @ Open Grid Scheduler / Grid Engine", "CC0 1.0"),
    "Electric_meter_-Broomfield_Road,_Coventry,_England-16Jan2014.jpg": ("Gwydion M. Williams", "CC BY 2.0"),
    "Chemistry_Reseach_Laboratory_Entrance.JPG": ("M stone / English Wikipedia", "CC BY-SA 3.0"),
    "Andy_Burnham_in_Belfast_-_geograph.org.uk_-_8393829.jpg": ("Rossographer / Geograph", "CC BY-SA 2.0"),
    "Volodymyr_Zelensky_Official_portrait.jpg": ("President.gov.ua", "CC BY 4.0"),
    "Accident_and_Emergency_Entrance,_North_Manchester_General_Hospital_-_geograph.org.uk_-_3879654.jpg": ("David Dixon / Geograph", "CC BY-SA 2.0"),
    "Zia_Yusuf_addresses_Reform_UK_30th_June_2024_-_Birmingham_NEC.jpg": ("Z979 / Wikimedia Commons", "CC0 1.0"),
}

# Reviewed 31 December 2026 against the original Commons file pages.
DEC31_PHOTOS = {"Aldi_Superstore_-_geograph.org.uk_-_1013876.jpg", "Nick_Park_2018.jpg"}
REGISTER.update({
    "Aldi_Superstore_-_geograph.org.uk_-_1013876.jpg": ("Gerald England / Geograph", "CC BY-SA 2.0"),
    "Nick_Park_2018.jpg": ("Boungawa", "CC BY-SA 4.0"),
})

# Original file pages and licences reviewed 31 December 2026.
DEC31_PHOTOS.update(["Susan_Boyle.jpg","Aberdeen_Sheriff_Court_-_geograph.org.uk_-_852698.jpg","Bradford_City_Centre_-_geograph.org.uk_-_8058919.jpg"])
REGISTER.update({
  "Susan_Boyle.jpg": [
    "Wasforgas / Wikimedia Commons",
    "CC BY-SA 3.0"
  ],
  "Aberdeen_Sheriff_Court_-_geograph.org.uk_-_852698.jpg": [
    "Bill Harrison / Geograph",
    "CC BY-SA 2.0"
  ],
  "Bradford_City_Centre_-_geograph.org.uk_-_8058919.jpg": [
    "Alan Murray-Rust / Geograph",
    "CC BY-SA 2.0"
  ]
})

# Reviewed original Commons files on 31 December 2026.
DEC31_PHOTOS.update(["Preemptive_Strike_-_geograph.org.uk_-_1642711.jpg","Containers,_Port_of_Felixstowe_-_geograph.org.uk_-_3307675.jpg"])
REGISTER.update({
  "Preemptive_Strike_-_geograph.org.uk_-_1642711.jpg": [
    "Matthew Hatton / Geograph",
    "CC BY-SA 2.0"
  ],
  "Containers,_Port_of_Felixstowe_-_geograph.org.uk_-_3307675.jpg": [
    "N Chadwick / Geograph",
    "CC BY-SA 2.0"
  ]
})

# Original Commons file reviewed 1 January 2027.
JAN01_PHOTOS = {"No_smoking_sign_@_Canary_Wharf.jpg"}
REGISTER.update({"No_smoking_sign_@_Canary_Wharf.jpg": ("Senseiich / Wikimedia Commons", "CC BY-SA 3.0")})

JAN01_PHOTOS.update(["A_black_panther_(melanistic_african_leopard),_yawning.jpg"])
REGISTER.update({"A_black_panther_(melanistic_african_leopard),_yawning.jpg": ("FlyTheMouse / Wikimedia Commons", "CC BY 4.0")})

# Original Wikimedia Commons file pages reviewed 1 January 2027.
JAN01_PHOTOS.update(["Thames_Valley_Police_Station,_Slough_(geograph_7293792).jpg","London_New_Year's_Day_Parade_2019_-_01.jpg","Romesh_Ranganathan_in_2015.jpg"])
REGISTER.update({
  "Thames_Valley_Police_Station,_Slough_(geograph_7293792).jpg": [
    "JThomas / Geograph",
    "CC BY-SA 2.0"
  ],
  "London_New_Year's_Day_Parade_2019_-_01.jpg": [
    "Garry Knight (garryknight) / Wikimedia Commons",
    "CC BY 2.0"
  ],
  "Romesh_Ranganathan_in_2015.jpg": [
    "Rory James / Wikimedia Commons",
    "CC BY 2.0"
  ]
})

# Original Commons file pages and reuse terms reviewed 1 January 2027.
JAN01_PHOTOS.update({"Cheltenham.racecourse.arp.jpg", "A38(M)_Aston_Expressway_-_geograph.org.uk_-_3794152.jpg"})
REGISTER.update({
    "Cheltenham.racecourse.arp.jpg": ("Adrian Pingstone (Arpingstone) / Wikimedia Commons", "Public domain"),
    "A38(M)_Aston_Expressway_-_geograph.org.uk_-_3794152.jpg": ("Chris Whippet / Geograph", "CC BY-SA 2.0"),
})

# Original Commons file reviewed 2 January 2027; FCO photograph, CC BY 2.0.
JAN02_PHOTOS = {"Foreign_&_Commonwealth_Office_(15787730718).jpg"}
REGISTER.update({"Foreign_&_Commonwealth_Office_(15787730718).jpg": ("Foreign and Commonwealth Office / Wikimedia Commons", "CC BY 2.0")})

# Original file pages inspected 2 January 2027, CC BY-SA 4.0 and CC0.
JAN02_PHOTOS.update({"A2613-Dubai_Airport-Emirates.jpg", "Beagle-dog.jpg"})
REGISTER.update({
    "A2613-Dubai_Airport-Emirates.jpg": ("A2613 / Wikimedia Commons", "CC BY-SA 4.0"),
    "Beagle-dog.jpg": ("Karen Arnold / Wikimedia Commons", "CC0 1.0"),
})

def licence_url(licence, source):
    match = re.fullmatch(r"CC BY(-SA)? (2\.0|2\.5|3\.0|4\.0)", str(licence))
    if match:
        return "https://creativecommons.org/licenses/by" + ("-sa" if match[1] else "") + "/" + match[2] + "/"
    if licence == "CC0 1.0":
        return "https://creativecommons.org/publicdomain/zero/1.0/"
    if licence == "Public domain":
        return source
    return ""

def source_file(source):
    try:
        u = urlsplit(str(source))
        if u.scheme == "https" and u.hostname == "commons.wikimedia.org" and u.path.startswith("/wiki/File:"):
            return unquote(u.path[len("/wiki/File:"):]).replace(" ", "_")
    except ValueError:
        pass
    return ""

def file_url_matches(url, name):
    """Only a Commons original or thumbnail of this exact registered file."""
    try:
        u = urlsplit(str(url))
        if u.scheme != "https" or u.hostname not in ("upload.wikimedia.org", "thumb.wikimedia.org"):
            return False
        h = md5(name.encode("utf-8")).hexdigest()
        p = unquote(u.path).split("/")
        return (p[:3] == ["", "wikipedia", "commons"] and (
            p[3:] == [h[0],h[:2],name] or
            (len(p)==8 and p[3:7] == ["thumb",h[0],h[:2],name] and re.fullmatch(r"[0-9]+px-"+re.escape(name),p[7]))
        ))
    except (ValueError, TypeError):
        return False

def cached_path(url):
    return "assets/news-photos/" + sha256(str(url).encode("utf-8")).hexdigest()[:16] + ".webp"

def registered_photo(name, url=None):
    credit, licence = REGISTER[name]
    h = md5(name.encode("utf-8")).hexdigest()
    # Use original (not another file or derivative with different authorship).
    source = COMMONS + quote(name, safe="_,()-.'")
    url = url or "https://upload.wikimedia.org/wikipedia/commons/" + h[0] + "/" + h[:2] + "/" + quote(name, safe="_,()-.'")
    if not file_url_matches(url, name):
        raise ValueError("Photo URL does not match the reviewed Commons file")
    return dict(image_url=url, image_source=source, image_credit=credit,
                image_license=licence, image_license_url=licence_url(licence,source),
                image_alt="Illustrative archive photograph: " + name.replace("_"," "),
                image_label="Illustrative archive photograph — not event evidence",
                image_changes="Resized or converted for web; previews may crop the photograph.",
                image_rights_verified=True, image_rights_checked=("2027-01-02" if name in JAN02_PHOTOS else "2027-01-01" if name in JAN01_PHOTOS else "2026-12-31" if name in DEC31_PHOTOS else "2026-12-30" if name in DEC30_PHOTOS else "2026-12-29" if name in DEC29_FILM_PHOTOS else "2026-12-28" if name in DEC28_PHOTOS else "2026-12-27" if name in DEC27_PHOTOS else "2026-12-26" if name in DEC26_PHOTOS else "2026-12-23" if name in {"Liberty_Road,_Carrickfergus_-_geograph.org.uk_-_1730059.jpg", "Coalisland_heading_south.jpg"} else CHECKED))

def reviewed_photo(row):
    """Return definitive registered rights; discard stale backup, licence or local path."""
    name=source_file(row.get("image_source"))
    url=row.get("image_url")
    if name not in REGISTER or not file_url_matches(url,name):
        return None
    info=registered_photo(name,url)
    if row.get("image_local")==cached_path(url):
        info["image_local"]=row["image_local"]
    return info

def replace_photo(row, photo):
    for key in list(row):
        if key.startswith("image_"):
            row.pop(key)
    row.update(photo)
    return row

def is_reviewed_photo(row):
    verified=reviewed_photo(row)
    return bool(verified and all(row.get(k)==verified[k] for k in (
        "image_credit","image_license","image_license_url","image_rights_verified","image_rights_checked"))
        and (not row.get("image_local") or row["image_local"]==cached_path(row["image_url"]))
        and not row.get("image_backup_local"))

