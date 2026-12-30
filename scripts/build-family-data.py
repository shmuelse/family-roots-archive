#!/usr/bin/env python3
"""Generate public/data/family-tree.json from verified brief facts only."""
import json
from pathlib import Path

PEOPLE = []
RELS = []


def person(**kwargs):
    defaults = {
        "maidenName": "",
        "honorific": "",
        "birthYear": "",
        "birthPlace": "",
        "deathHebrew": "",
        "deathGregorian": "",
        "deathPlace": "",
        "burial": "",
        "occupation": "",
        "residence": "",
        "notes": "",
        "gravestoneInscription": "",
        "images": [],
        "sources": [],
        "parentIds": [],
        "spouseIds": [],
        "stepParentIds": [],
        "yadVashemIds": [],
    }
    defaults.update(kwargs)
    PEOPLE.append(defaults)
    return defaults["id"]


def rel(rtype, a, b, note=""):
    RELS.append({"type": rtype, "from": a, "to": b, "note": note})


DUMA_CREDIT = "מוהילבסקיה גוברנסקיה ודומוסטי / רשימות הבוחרים לדומה, 1906–1907, נחלת הכלל דרך Wikimedia Commons"
DUMA_1906_SRC = "images/duma-1906-klimovichi-prostak.jpg"
DUMA_1907_SRC = "images/duma-1907-klimovichi-prostak.jpg"
DUMA_KHOTIMSK_SRC = "images/duma-1907-khotimsk-rivkin.jpg"
DUMA_1906_URL = "https://commons.wikimedia.org/wiki/File:Kimovichi_Duma_Voters_1906.pdf"
DUMA_1907_URL = "https://commons.wikimedia.org/wiki/File:Duma_voters_1907_Klimovichi.pdf"

FAMILY_PHOTO_CREDIT = "ארכיון משפחתי"
GAZETTE_CREDIT = "העתון הרשמי של ממשלת פלשתינה (א״י) / The Palestine Gazette, 30 באפריל 1936, עמ׳ 512"
GAZETTE_URL = "https://catalog.archives.gov.il/site/publication/palestine-gazette/"
SOFER_PORTRAIT_SRC = "images/menachem-mendel-leib-sofer-prostakov.jpg"
GAZETTE_SRC = "images/palestine-gazette-1936-04-30-p512-prostakow-benarje.jpg"
WEDDING_1_SRC = "images/kfar-chabad-rivkin-wedding-1.jpg"
WEDDING_2_SRC = "images/kfar-chabad-rivkin-wedding-2.jpg"

SOFER_PORTRAIT_IMAGE = {
    "src": SOFER_PORTRAIT_SRC,
    "caption": "תצלום ארכיוני של מנחם מענדל לייב סופר פרוסטקוב, יושב אל שולחנו וכותב סת״ם",
    "credit": FAMILY_PHOTO_CREDIT,
}
GAZETTE_IMAGE = {
    "src": GAZETTE_SRC,
    "caption": "העתון הרשמי, 30 באפריל 1936, עמ׳ 512: שינוי השם מ־Prostakow Girsas ל־Benarje Zwi Meir, נתינות פלסטינית, כתובת ירושלים",
    "credit": GAZETTE_CREDIT,
    "transcription": "Old Name: Prostakow | Girsas\nNew Name: Benarje | Zwi Meir\nNationality: Palestinian\nAddress: Jerusalem",
    "title": "שינוי השם הרשמי — פרוסטקוב לגירסס אל בן-אריה צבי מאיר",
    "date": "30 באפריל 1936",
    "description": "Girsas הוא הכתיב הליטאי לשם הירש / צבי, מתקופת ישיבת סלבודקה בליטא. השם בן-אריה נבחר על שם האב מנחם מנדל לייב — לייב הוא אריה.",
    "url": GAZETTE_URL,
}
WEDDING_2_IDENTIFICATIONS = (
    "זיהוי משפחתי, 28.12.2026. זו חתונת מרדכי (מוטקה) ציבין בכפר חב״ד.\n"
    "משמאל לימין:\n"
    "• הכי משמאל: הסבתא שיינה ריבקין לבית אזימוב\n"
    "• שנייה משמאל (בירוק): מנוחה ציבין\n"
    "• באדום עם הפסים הלבנים ליד הכלה: נעמי אריאלי (לבית ציבין)\n"
    "• הכלה: אשתו של מרדכי (מוטקה) ציבין\n"
    "• הרביעית מימין: סבתא רחל סגל (לבית בן-אריה)\n"
    "• השלישית מימין: סבתא דובה בן-אריה\n"
    "• שנייה מימין (בכחול): רישא וולובסקי\n"
    "• הכי מימין: פסיה וולובסקי\n"
    "מימין לשמאל:\n"
    "• הכי מימין: פסיה וולובסקי\n"
    "• שנייה מימין (בכחול): רישא וולובסקי\n"
    "• השלישית מימין: סבתא דובה בן-אריה\n"
    "• הרביעית מימין: סבתא רחל סגל (לבית בן-אריה)\n"
    "• הכלה: אשתו של מרדכי (מוטקה) ציבין\n"
    "• באדום עם הפסים הלבנים ליד הכלה: נעמי אריאלי (לבית ציבין)\n"
    "• שנייה משמאל (בירוק): מנוחה ציבין\n"
    "• הכי משמאל: הסבתא שיינה ריבקין לבית אזימוב\n"
    "נשים נוספות בתמונה טרם זוהו."
)
WEDDING_1_IDENTIFICATIONS = (
    "זיהוי משפחתי, 28.12.2026.\n"
    "במרכז (עומד): ר' שלמה מנחם מענדל אזימוב (מלוד, אחיה של שיינא).\n"
    "לימינו (משמאל בתמונה): אחותו שיינא ריבקין לבית אזימוב.\n"
    "בשורה התחתונה מימין לשמאל: סבתא דובה בן-אריה, סבתא רחל סגל, ובשמאל למטה — דודה זלדה (זיווה) (זיהוי משוער).\n"
    "האישה העומדת מימין למעלה טרם זוהתה."
)
WEDDING_1_IMAGE = {
    "src": WEDDING_1_SRC,
    "caption": "חתונה בכפר חב״ד — התמונה בשחור־לבן. במרכז: ר' שלמה מנחם מענדל אזימוב; לימינו (משמאל בתמונה): אחותו שיינא ריבקין לבית אזימוב; בשורה התחתונה מימין לשמאל: סבתא דובה בן-אריה, סבתא רחל סגל, ובשמאל למטה — דודה זלדה (זיווה) (זיהוי משוער). האישה העומדת מימין למעלה טרם זוהתה.",
    "credit": FAMILY_PHOTO_CREDIT,
    "title": "חתונה בכפר חב״ד — התמונה בשחור־לבן",
    "date": "זיהוי משפחתי, 28.12.2026",
    "description": WEDDING_1_IDENTIFICATIONS,
}
WEDDING_2_IMAGE = {
    "src": WEDDING_2_SRC,
    "caption": "חתונת מרדכי (מוטקה) ציבין בכפר חב״ד — התמונה הצבעונית. משמאל לימין: שיינה ריבקין לבית אזימוב, מנוחה ציבין, נעמי אריאלי (לבית ציבין), הכלה, סבתא רחל סגל, סבתא דובה בן-אריה, רישא וולובסקי ופסיה וולובסקי",
    "credit": FAMILY_PHOTO_CREDIT,
    "title": "חתונת מרדכי (מוטקה) ציבין — התמונה הצבעונית",
    "date": "זיהוי משפחתי, 28.12.2026",
    "description": WEDDING_2_IDENTIFICATIONS,
}

GRAVEZ_CREDIT = "מקור: Gravez"
GRAVLOV_CREDIT = "מקור: Gravlov"
YADVASHEM_EVAC_CREDIT = "יד ושם — רשימת תושבים שפונו לאוסה, 1942"
JEWISHGEN_REVISION_CREDIT = "JewishGen Belarus Census and Revision Lists — שומיאץ׳, נפת קלימוביץ׳, פלך מוהילב"
JEWISHGEN_MARRIAGE_CREDIT = "JewishGen Belarus Marriages — קלימוביץ׳, NHAB 2406/1/61"
CZA_CREDIT = "הארכיון הציוני המרכזי, המדור לחיפוש קרובים, תיק 96403"
CEMETERY_PHOTO_CREDIT = "בית העלמין היהודי בקלימוביץ׳"
KLIMOVICHI_CEMETERY_URL = "http://mogjewshistory.ru/Klimovichi"
JEWISHGEN_REVISION_URL = "https://www.jewishgen.org/belarus/lists/belarus_revisionlists.html"
JEWISHGEN_MARRIAGE_URL = "https://www.jewishgen.org/belarus/lists/belarus_marriagesanddivorces.html"
CZA_SEARCH_URL = "http://www.zionistarchives.org.il/en/familyresearch/GenealogyDatabases/Pages/RelativeSearch.aspx"
CZA_L10_URL = "https://www.zionistarchives.org.il/en/familyresearch/GenealogyDatabases/Pages/PalestineOffices.aspx"

REVISION_SRC = "images/1851_1858_shumyachi_revision_lists_prostak.jpg"
MARRIAGE_SRC = "images/1893_klimovichi_marriage_prostak_sima_rachel.jpg"
SIMA_GRAVE_SRC = "images/sima_rachel_prostakov_klimovichi_gravestone.jpg"
CHAYA_SARA_GRAVE_SRC = "images/chaya_sara_azimov_klimovichi_gravestone.jpg"
MOSHE_NISSAN_GRAVE_SRC = "images/moshe_nissan_azimov_klimovichi_gravestone.jpg"
MOSHE_NISSAN_GRAVE_2_SRC = "images/moshe_nissan_azimov_klimovichi_gravestone_2.jpg"
CHAYA_SARA_GRAVE_DRIVE_URL = "https://drive.google.com/file/d/1s--wzz7-1grYJVMgqorkHBWbrQBoJ6Gt/view"
MOSHE_NISSAN_GRAVE_DRIVE_1_URL = "https://drive.google.com/file/d/1dRYVPUy42BEDO8oI-5Je1xcKGKU-XLs_/view"
MOSHE_NISSAN_GRAVE_DRIVE_2_URL = "https://drive.google.com/file/d/1PgRFMEw05xAQC3tKFRLbRrTjBNuhcopr/view"
KLIMOVICHI_CEMETERY_DRIVE_FOLDER = "https://drive.google.com/drive/folders/14Jqt5BbZ1b1W1_ftzkgzedjTLdsEsE8B"
AZIMOV_280_DRIVE_URL = "https://drive.google.com/file/d/1Jrbp81nHyBt-DHY4ulwCRZ0Hsmmvnx7O/view"
AZIMOV_375_DRIVE_URL = "https://drive.google.com/file/d/12L7wJ6T0uuns-lZACL_27W1PoB6p9rxc/view"
NIAB_2406_INDEX_URL = "https://inv.velikie.org/archive/niab/2406/1/"
NIAB_2151_INDEX_URL = "https://inv.velikie.org/archive/niab/2151/1/"
NIAB_2406_OFFICIAL_URL = "https://fk.archives.gov.by/fond/58658/"
DUMA_1906_NEW_SRC = "images/1906_klimovichi_duma_p13_row924_mendel_prostak.jpg"
RIFKIN_1947_SRC = "images/1947_cza_96403_salzburg_izchok_rifkin_worksheet.jpg"
VARDI_1966_SRC = "images/1966_cza_96403_rafael_vardi_letter_shlomo_prostakov.jpg"
DOBA_1966_SRC = "images/1966_cza_96403_doba_ben_aryeh_handwritten_reply.jpg"
SHIFMAN_1966_SRC = "images/1966_cza_96403_shifman_ben_aryeh_letter.jpg"
AGENCY_1966_SRC = "images/1966_cza_96403_agency_reply_to_doba.jpg"
SHLOMO_GRAVE_SRC = "images/shlomo-zalman-prostakov-leningrad-gravestone.jpg"
ZELDA_SIMA_GRAVE_SRC = "images/zelda-sima-prostakova-leningrad-gravestone.jpg"
YV_ZELDA_EVAC_SRC = "images/1942_yadvashem_osa_evacuation_zelda_prostakova.jpg"
YV_SIMA_EVAC_SRC = "images/1942_yadvashem_osa_evacuation_sima_prostakova.jpg"
GRAVLOV_SHLOMO_URL = "https://gravlov.com/person/1250669"
GRAVLOV_ZELDA_URL = "https://gravlov.com/person/1251427"
GRAVLOV_SIMA_URL = "https://gravlov.com/person/1251428"
YV_ZELDA_URL = "https://collections.yadvashem.org/he/names/9993211"
YV_SIMA_URL = "https://collections.yadvashem.org/he/names/9993230"
LENINGRAD_CEMETERY = "בית העלמין קורבנות 9 בינואר, סנט פטרסבורג (Кладбище Памяти жертв 9 января)"

RACHEL_GRAVESTONE = {
    "src": "images/rachel-segal-gravestone.jpg",
    "caption": "מצבת סבתא רחל סגל ע\"ה — הר המנוחות, ירושלים (י' סיון תשנ\"ח)",
    "credit": GRAVEZ_CREDIT,
}
DOBA_GRAVESTONE = {
    "src": "images/doba-ben-aryeh-gravestone.jpg",
    "caption": "מצבת הרבנית דובה בן-אריה לבית שפירא ע\"ה — הר המנוחות, ירושלים (א' אלול תשנ\"ט)",
    "credit": GRAVEZ_CREDIT,
}
TZVI_MEIR_GRAVESTONE = {
    "src": "images/tzvi-meir-gravestone.jpg",
    "caption": "מצבת הרב צבי מאיר בן-אריה (פרוסטקוב) ז\"ל — בית העלמין קריית שאול (י\"ג תמוז תשי\"ב)",
    "credit": GRAVEZ_CREDIT,
}

DUMA_1906_IMAGE = {
    "src": DUMA_1906_SRC,
    "caption": "רשימת הבוחרים לדומה, קלימוביץ׳ 1906, עמ׳ 13, שורה 924: Простакъ Мендель Еселевичъ — בעל בית בקלימוביץ׳",
    "credit": DUMA_CREDIT,
    "transcription": "924 Простакъ Мендель Еселевичъ",
}
DUMA_1907_IMAGE = {
    "src": DUMA_1907_SRC,
    "caption": "רשימת הבוחרים לדומה, קלימוביץ׳ 1907, עמ׳ 14, שורה 633: Проставъ Мендель Еселевичъ — יהודי, שווי נכס 50 רובל, קלימוביץ׳",
    "credit": DUMA_CREDIT,
    "transcription": "633 Проставъ Мендель Еселевичъ | еврей | 50 | г. Климовичи",
}
DUMA_KHOTIMSK_IMAGE = {
    "src": DUMA_KHOTIMSK_SRC,
    "caption": "רשימת הבוחרים לדומה, מחוז קלימוביץ׳ 1907, חוטימסק, עמ׳ 15, שורות 712–713 ו־722: Рывкинъ Нахманъ Неуховъ, Рывкинъ Моисей Нахмановъ, Рывкинъ Мееръ-Носонъ Ицковъ",
    "credit": DUMA_CREDIT,
    "transcription": "712 Рывкинъ Нахманъ Неуховъ\n713 Рывкинъ Моисей Нахмановъ\n722 Рывкинъ Мееръ-Носонъ Ицковъ",
}

REVISION_IMAGE = {
    "src": REVISION_SRC,
    "caption": "רשימות הרביזיה של שומיאץ׳: 2 באפריל 1851 (NHAB Minsk 2151/1/113, עמ׳ 411ב–412) ו־29 במאי 1858 (NHAB Minsk 2151/1/114, עמ׳ 424ב–425)",
    "credit": JEWISHGEN_REVISION_CREDIT,
    "transcription": "1851: PROSTAK Meer Yosel' head of household, age 20/37; Nison Yosel' brother, 18/35; Freyda wife of Meer, age 35; Sheyna daughter of Meer, age 5; Pesya wife of Nison, father Girsha, age 34; Sora niece, age 10; Tsypa niece, age 8.\n1858: Meer Yosel' head, 37/44; Yesel' Meer son, was missed/omitted, age 28; Nison Yosel' brother, died 1855; Freyda wife, father Shakhno, age 42.",
    "title": "רשימות רביזיה — שומיאץ׳ 1851 ו־1858",
    "date": "2 באפריל 1851 ו־29 במאי 1858",
    "description": "משק הבית של מאיר בן יוסל פרוסטק בשומיאץ׳. ב־1858 מופיע הבן יוסל, שהושמט ב־1851, בן 28 — אביו של מנחם מענדל לייב.",
    "url": JEWISHGEN_REVISION_URL,
}
MARRIAGE_IMAGE = {
    "src": MARRIAGE_SRC,
    "caption": "רישום נישואין, קלימוביץ׳, 26 בפברואר 1893, NHAB 2406/1/61, מספר 5: לייב פרוסטק בן יסאל, בן 25, גרוש, וסימה רוכליה בת שלמה זלמן, בת 22, משומיאץ׳",
    "credit": JEWISHGEN_MARRIAGE_CREDIT,
    "transcription": "קלימוביץ׳ / מוהילב | 26/2/1893 | לייב פרוסטק | סימה רוכליה | יסאל | שלמה זלמן | שומיאץ׳ | 25 | 22 | החתן גרוש | 1893 | טבת | 5 | NHAB2406/1/61",
    "title": "נישואי לייב פרוסטק וסימה רוכליה — 26.2.1893",
    "date": "26 בפברואר 1893",
    "description": "החתן נרשם גרוש. הכלה משומיאץ׳, עיירת משפחת פרוסטק ברשימות הרביזיה.",
    "url": JEWISHGEN_MARRIAGE_URL,
}
SIMA_GRAVESTONE = {
    "src": SIMA_GRAVE_SRC,
    "caption": "מצבת סימא רחל בת ר׳ שלמה זלמן, אשת מנדל סופר פראסטקוב — בית העלמין היהודי בקלימוביץ׳",
    "credit": CEMETERY_PHOTO_CREDIT,
    "transcription": "פ״נ\nהאשה היקרה\nסימא רחל בת ר׳ שלמה זלמן\nאשת ... מנדל סופר פראסטקוב\n... תשרי ...\nתנצבה",
}
CHAYA_SARA_INSCRIPTION = (
    "פ״נ\n"
    "חי׳ שרה בת ר׳ צבי\n"
    "נפ׳ ט״ו אדר ב׳ תרפ״ט\n"
    "השמימה עלתה\n"
    "כל שנותיה עמלה\n"
    "[מנוחה] לא ראתה\n"
    "רק צדק וישר פעלה\n"
    "תנצב״ה"
)
CHAYA_SARA_GRAVE_CREDIT = "סקר בית העלמין בקלימוביץ׳ 2021, מצבה 134"
CHAYA_SARA_GRAVESTONE = {
    "src": CHAYA_SARA_GRAVE_SRC,
    "caption": "מצבת חיה שרה אזימוב בת ר׳ צבי — בית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 134 בסקר 2021",
    "credit": CHAYA_SARA_GRAVE_CREDIT,
    "transcription": CHAYA_SARA_INSCRIPTION,
    "title": "מצבת חיה שרה אזימוב — קלימוביץ׳, מצבה 134",
    "date": "ט״ו באדר ב׳ תרפ״ט (27 במרץ 1929)",
    "description": "על כרטיס קנה המידה בתצלום: KLIMOVICHI-21 / 134. השורה השישית פגועה; ההשלמה [מנוחה] היא השלמת פענוח. קטלוג הסקר מתרגם את השורה השחוקה: покоя и отдыха не видела — ומאשר את ההשלמה [מנוחה] לא ראתה.",
    "url": CHAYA_SARA_GRAVE_DRIVE_URL,
}
MOSHE_NISSAN_INSCRIPTION = (
    "פ״נ\n"
    "איש תם וישר\n"
    "ה״ה ר׳ משה ניסן\n"
    "ב״ר זלמן\n"
    "נ׳ ... כסלו\n"
    "תרפ״ד\n"
    "תנצב״ה"
)
MOSHE_NISSAN_LEFT_INSCRIPTION = (
    "החצי השמאלי של אותה מצבה כפולה:\n"
    "ר׳ צבי הירש ב״ר משה\n"
    "נפטר בתרע״ח (1918)\n"
    "הכיתוב שחוק בחלקו; בקטלוג: Цви Гирш | Моше | 1918\n"
    "זיהוי: ר׳ צבי הירש אזימוב, ״הירשל קלימוביצ׳ער״, בן משה ניסן וחיה שרה"
)
BOOKLET_PDF_URL = "https://media.col.org.il/files/uploads/original/2023/08/64e5d942e311a_1692784962.pdf"
BOOKLET_CREDIT = "תשורת ״מיר זיינען פון קלימוביץ׳״ (קמינצקי, 2023)"
BOOKLET_P17_SRC = "images/2023_klimovichi_booklet_p17.jpg"
BOOKLET_P24_SRC = "images/2023_klimovichi_booklet_p24.jpg"
BOOKLET_P25_SRC = "images/2023_klimovichi_booklet_p25.jpg"
BOOKLET_P32_SRC = "images/2023_klimovichi_booklet_p32.jpg"
BOOKLET_P33_SRC = "images/2023_klimovichi_booklet_p33.jpg"
BOOKLET_P45_SRC = "images/2023_klimovichi_booklet_p45.jpg"
RIVKIN_325_GRAVE_SRC = "images/yehoshua_zelig_rivkin_klimovichi_gravestone.jpg"
RIVKIN_325_DRIVE_URL = "https://drive.google.com/file/d/1XKaWX_y9MvaTV0ocDJCYWaqSDY87JZXN/view"
DUMA_1907_P3_URL = "https://upload.wikimedia.org/wikipedia/commons/1/1b/Duma_voters_1907_Klimovichi.pdf#page=3"
BOOKLET_P17_IMAGE = {
    "src": BOOKLET_P17_SRC,
    "caption": "תשורה ״מיר זיינען פון קלימוביץ׳״, עמ׳ 17: ר׳ ברוך צדוק פבזנר ורישא, וחמש בנותיהם ובהן חיה שרה שנישאה לר׳ משה ניסן אזימוב. הערה 15: רישא הייתה נשואה קודם, התגרשה, ולה בן יהודה לייב קזחקוב מחוטימסק.",
    "credit": BOOKLET_CREDIT,
    "title": "עמ׳ 17 — ברוך צדוק, רישא וחמש הבנות",
    "date": "2023",
    "description": "התשורה רושמת את חיה שרה כבת ר׳ ברוך צדוק ורישא. מצבה 134 רושמת חי׳ שרה בת ר׳ צבי. השערת העבודה: חיה שרה היא בת רישא מבעלה הראשון ר׳ צבי, וברוך צדוק הוא אב חורג.",
    "url": BOOKLET_PDF_URL + "#page=17",
}
BOOKLET_P24_IMAGE = {
    "src": BOOKLET_P24_SRC,
    "caption": "תשורה ״מיר זיינען פון קלימוביץ׳״, עמ׳ 24: ר׳ צבי הירש אזימוב, ״הירשל קלימוביצ׳ער״, נולד בקלימוביץ׳ בתרמ״ה לר׳ משה ניסן אזימוב; אמו חיה שרה פבזנר נרשמה כבתו של ברוך צדוק פבזנר.",
    "credit": BOOKLET_CREDIT,
    "title": "עמ׳ 24 — ר׳ צבי הירש אזימוב, הירשל קלימוביצ׳ער",
    "date": "2023",
    "description": "מראשוני תלמידי תומכי תמימים בליובאוויטש (תרנ״ז/נ״ח), חוזר מאמרי הרבי הרש״ב. האם נקראת כאן חיה שרה פבזנר, בתו של ברוך צדוק.",
    "url": BOOKLET_PDF_URL + "#page=24",
}
BOOKLET_P25_IMAGE = {
    "src": BOOKLET_P25_SRC,
    "caption": "תשורה ״מיר זיינען פון קלימוביץ׳״, עמ׳ 25: נפטר בשחפת בכ״ח מנחם אב תרע״ח, בן שלושים ושלוש; בזיווג שני נשא את עלקא בת ר׳ יהושע העשיל לוין; בנו ר׳ חיים הלל התייתם בילדותו.",
    "credit": BOOKLET_CREDIT,
    "title": "עמ׳ 25 — פטירת ר׳ צבי הירש אזימוב וזיווגו השני",
    "date": "2023",
    "description": "הפטירה בכ״ח מנחם אב תרע״ח (1918) תואמת את החצי השמאלי של מצבה 244: ר׳ צבי הירש ב״ר משה, תרע״ח.",
    "url": BOOKLET_PDF_URL + "#page=25",
}
BOOKLET_P32_IMAGE = {
    "src": BOOKLET_P32_SRC,
    "caption": "תשורה ״מיר זיינען פון קלימוביץ׳״, עמ׳ 32: ר׳ יהושע זעליג הכהן ריבקין, בן ר׳ שמעון וגנעשא (איידלה), נשא את שיינא באשא בת ר׳ מרדכי ומאשא מאלה פבזנר.",
    "credit": BOOKLET_CREDIT,
    "title": "עמ׳ 32 — משפחת ריבקין",
    "date": "2023",
    "description": "התשורה מאמתת את שם המשפחה ריבקין של מצבה 325.",
    "url": BOOKLET_PDF_URL + "#page=32",
}
BOOKLET_P33_IMAGE = {
    "src": BOOKLET_P33_SRC,
    "caption": "תשורה ״מיר זיינען פון קלימוביץ׳״, עמ׳ 33: מצבת ר׳ יהושע זעליג ריבקין בקלימוביץ׳, ומרת שיינא באשא ריבקין.",
    "credit": BOOKLET_CREDIT,
    "title": "עמ׳ 33 — מצבת ר׳ יהושע זעליג ריבקין",
    "date": "2023",
    "description": "בתשורה מופיע תצלום המצבה; סקר 2021 מתעד אותה כמצבה 325.",
    "url": BOOKLET_PDF_URL + "#page=33",
}
BOOKLET_P45_IMAGE = {
    "src": BOOKLET_P45_SRC,
    "caption": "תשורה ״מיר זיינען פון קלימוביץ׳״, עמ׳ 45: ר׳ חיים הלל אזימוב, בן ר׳ צבי הירש, נישא בתרצ״ו למרת רישא בת ר׳ שמואל פבזנר; היא נקראה על שם סבתה רישא פויזנר אשת ר׳ ברוך צדוק.",
    "credit": BOOKLET_CREDIT,
    "title": "עמ׳ 45 — ר׳ חיים הלל אזימוב ומרת רישא",
    "date": "2023",
    "description": "התשורה חוזרת על ייחוס חיה שרה כבת ר׳ ברוך צדוק. אין באתר שמות צאצאים חיים.",
    "url": BOOKLET_PDF_URL + "#page=45",
}
RIVKIN_325_INSCRIPTION = (
    "פ״נ\n"
    "איש תם וישר\n"
    "ה״ה מו״ה יהושע זעליג ב״ר\n"
    "שמעון הכהן\n"
    "נפטר ... תרפ״ט\n"
    "תנצב״ה"
)
RIVKIN_325_GRAVESTONE = {
    "src": RIVKIN_325_GRAVE_SRC,
    "caption": "מצבת ר׳ יהושע זעליג ב״ר שמעון הכהן ריבקין — בית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 325 בסקר 2021",
    "credit": "סקר בית העלמין בקלימוביץ׳ 2021, מצבה 325",
    "transcription": RIVKIN_325_INSCRIPTION,
    "title": "מצבת ר׳ יהושע זעליג ריבקין — קלימוביץ׳, מצבה 325",
    "date": "תרפ״ט",
    "description": "על כרטיס קנה המידה בתצלום: KLIMOVICHI-21 / 325. שם המשפחה ריבקין אומת בתשורה ״מיר זיינען פון קלימוביץ׳״, עמ׳ 32–33.",
    "url": RIVKIN_325_DRIVE_URL,
}
MOSHE_NISSAN_GRAVE_CREDIT = "סקר בית העלמין בקלימוביץ׳ 2021, מצבה 244"
MOSHE_NISSAN_GRAVESTONE = {
    "src": MOSHE_NISSAN_GRAVE_SRC,
    "caption": "מצבה כפולה מס׳ 244 — משה ניסן ב״ר זלמן אזימוב (החצי הימני) ור׳ צבי הירש ב״ר משה (החצי השמאלי), בית העלמין היהודי בקלימוביץ׳",
    "credit": MOSHE_NISSAN_GRAVE_CREDIT,
    "transcription": MOSHE_NISSAN_INSCRIPTION + "\n\n" + MOSHE_NISSAN_LEFT_INSCRIPTION,
    "title": "מצבה כפולה 244 — משה ניסן אזימוב",
    "date": "כסלו תרפ״ד (1923)",
    "description": "על כרטיס קנה המידה בתצלום: 244. החצי הימני קריא: פ״נ / איש תם וישר / ה״ה ר׳ משה ניסן / ב״ר זלמן / נ׳ ... כסלו / תרפ״ד תנצב״ה. החצי השמאלי שחוק בחלקו: ר׳ צבי הירש ב״ר משה, תרע״ח. זו מצבת אב ובן משותפת: החצי השמאלי הוא ר׳ צבי הירש אזימוב, בן משה ניסן.",
    "url": MOSHE_NISSAN_GRAVE_DRIVE_1_URL,
}
MOSHE_NISSAN_GRAVESTONE_2 = {
    "src": MOSHE_NISSAN_GRAVE_2_SRC,
    "caption": "מצבה כפולה מס׳ 244 — תצלום נוסף מאותו סקר, בית העלמין היהודי בקלימוביץ׳",
    "credit": MOSHE_NISSAN_GRAVE_CREDIT,
    "transcription": MOSHE_NISSAN_INSCRIPTION + "\n\n" + MOSHE_NISSAN_LEFT_INSCRIPTION,
    "title": "מצבה כפולה 244 — תצלום נוסף",
    "date": "כסלו תרפ״ד (1923)",
    "description": "תצלום שני של אותה מצבה כפולה מסקר 2021. בקטלוג נרשמו בלי שם משפחה: Моше Нисан | Залман | 1923, ו־Цви Гирш | Моше | 1918.",
    "url": MOSHE_NISSAN_GRAVE_DRIVE_2_URL,
}
DUMA_1906_NEW_IMAGE = {
    "src": DUMA_1906_NEW_SRC,
    "caption": "רשימת הבוחרים לדומה, קלימוביץ׳ 1906, עמ׳ 18 בסריקה החדשה, שורה 924: Простакъ Мендель Еселевичъ — בעל בית בקלימוביץ׳",
    "credit": DUMA_CREDIT,
    "transcription": "924 Простакъ Мендель Еселевичъ",
    "title": "קלימוביץ׳ 1906 — עמ׳ 18, שורה 924",
    "date": "1906",
    "description": "סריקה נוספת של רשימת 1906. בעמוד המודפס בסריקה זו מופיע המספר 18; השורה 924 חוזרת על Простакъ Мендель Еселевичъ. הסריקה הקודמת בארכיון היא מעמ׳ 13 של אותה רשימה.",
    "url": DUMA_1906_URL,
}
RIFKIN_1947_IMAGE = {
    "src": RIFKIN_1947_SRC,
    "caption": "כרטיס עבודה של הסוכנות היהודית, זלצבורג, 9.6.1947, תיק 96403: יצחק ריפקין מחנה פוך־אובראלם מחפש את בן דודו הירש מאיר פרוסטקוב",
    "credit": CZA_CREDIT,
    "transcription": "Person sought: Hersh Mejer Prostakow | Tel-Aviv, Palestine | b. 1902 Klimovicz | Father Mendel-Leib | Mother Sejne | Cousin Alexander-Siskind Brumin b. 1909 | Inquirer Izchok Rifkin | Jewish Camp Puch-Oberalm b. Salzburg | Relationship Kousin | Last communication 1926-1927",
    "title": "יצחק ריפקין מחפש את הירש מאיר פרוסטקוב — 9.6.1947",
    "date": "9 ביוני 1947",
}
VARDI_1966_IMAGE = {
    "src": VARDI_1966_SRC,
    "caption": "מכתב רפאל ורדי מכפר ויתקין, 16.3.1966, תיק 96403: שלמה פרוסטקוב מלנינגרד מחפש את אחיו צבי מאיר בן־ארי",
    "credit": CZA_CREDIT,
    "transcription": "שלמה פרוסטקוב מלנינגרד מבקש את אחיו צבי מאיר בן־ארי, נולד בשנת 1902 בעיר קלימוביץ׳. היה מלומדי ישיבת סלובודקה. מ־1925 עד 1929 היה בחברון. ב־1929 עבר לירושלים, ואחר כך לתל אביב.",
    "title": "רפאל ורדי בשם שלמה פרוסטקוב — 16.3.1966",
    "date": "16 במרץ 1966",
}
DOBA_1966_IMAGE = {
    "src": DOBA_1966_SRC,
    "caption": "תשובתה בכתב ידה של דובה בן־אריה, 26.3.1966, תיק 96403: רח׳ מהרש״ל 1, בני ברק; נולדה 1909 ברוביזביץ׳; בת ישעיהו והניה; עלתה 1936",
    "credit": CZA_CREDIT,
    "transcription": "שם המשפחה: בן־אריה (פרוסטקוב)\nהשם הפרטי: דובה\nעיר הלידה: רוביזביץ\nשנת הלידה: 1909\nשם האב: ישעיהו — שם האם: הניה\nהכתובת: בני ברק רח׳ מהרש״ל\nשנת עליה: 1936\nאני אשתו של המנוח צבי מאיר בן־אריה (פרוסטקוב). יש לי שתי בנות נשואות ונכדים.",
    "title": "תשובת דובה בן־אריה — 26.3.1966",
    "date": "26 במרץ 1966",
}
SHIFMAN_1966_IMAGE = {
    "src": SHIFMAN_1966_SRC,
    "caption": "מכתב שיפמן בן־אריה, רח׳ וסרמן 3, בני ברק, 15.5.1966, תיק 96403: ״אני הבת של צבי מאיר ז״ל״",
    "credit": CZA_CREDIT,
    "transcription": "שיפמן בן אריה\nרח׳ וסרמן 3 ב״ב\nאני הבת של צבי מאיר ז״ל",
    "title": "שיפמן בן־אריה מבקשת העתק — 15.5.1966",
    "date": "15 במאי 1966",
}
AGENCY_1966_IMAGE = {
    "src": AGENCY_1966_SRC,
    "caption": "תשובת המדור לחיפוש קרובים לדובה בן־אריה, 31.3.1966, תיק 96403: חיבור עם רפאל ורדי מכפר ויתקין בעניין שלמה פרוסטקוב מלנינגרד",
    "credit": CZA_CREDIT,
    "transcription": "לכבוד דובה בן אריה, רח׳ מהרש״ל 1, בני ברק. מספר 96403. הנדון: צבי מאיר בן־ארי. מאת רפאל ורדי, כפר ויתקין. 31.3.66.",
    "title": "תשובת המדור לחיפוש קרובים — 31.3.1966",
    "date": "31 במרץ 1966",
}
SHLOMO_GRAVESTONE = {
    "src": SHLOMO_GRAVE_SRC,
    "caption": "מצבת שלמה זלמן פרוסטקוב — בית העלמין קורבנות 9 בינואר, סנט פטרסבורג, חלקה 49A, מקום 73zG",
    "credit": GRAVLOV_CREDIT,
    "transcription": "ПРОСТАКОВ\nШЛЕЙМА-ЗАЛМАН\nЛЕЙБОВИЧ\n1899–1968",
    "title": "מצבת שלמה זלמן פרוסטקוב — סנט פטרסבורג",
    "date": "1899–1968",
    "description": "הכיתוב על האבן: ПРОСТАКОВ / ШЛЕЙМА-ЗАЛМАН / ЛЕЙБОВИЧ / 1899–1968. ЛЕЙБОВИЧ הוא הפטרונים הרוסי ״בן לייב״, על שם האב מנחם מנדל לייב, ואינו שם משפחה.",
    "url": GRAVLOV_SHLOMO_URL,
}
ZELDA_SIMA_GRAVESTONE = {
    "src": ZELDA_SIMA_GRAVE_SRC,
    "caption": "מצבת גרניט משותפת של זלדה פרוסטקובה ובתה סימה פרוסטקובה — בית העלמין קורבנות 9 בינואר, סנט פטרסבורג, חלקה 49С, מקום w4Q7",
    "credit": GRAVLOV_CREDIT,
    "transcription": "ПРОСТАКОВЫ\nЗЕЛЬДА АЙЗИКОВНА 1906–1973\nСИМА ШЛЕЙМОВНА 1931–1989",
    "title": "מצבת זלדה וסימה פרוסטקובה — סנט פטרסבורג",
    "date": "1906–1973 / 1931–1989",
    "description": "על האבן קריא СИМА ШЛЕЙМОВНА. במפתח הטקסט של Gravlov תועתק בטעות השם השחוק כ־Леймовна.",
    "url": GRAVLOV_ZELDA_URL,
}
YV_ZELDA_EVAC_IMAGE = {
    "src": YV_ZELDA_EVAC_SRC,
    "caption": "רשימת מפונים לאוסה, 1942, יד ושם רשומה 9993211: Простакова Зельда Айзиковна, ילידת 1906, מגיהה מלנינגרד",
    "credit": YADVASHEM_EVAC_CREDIT,
    "transcription": "Простакова Зельда Айзиковна | 1906 | Ленинград | корректор | эвакуирована | Оса, 1942",
    "title": "יד ושם 9993211 — זלדה פרוסטקובה ברשימת הפינוי לאוסה",
    "date": "1942",
    "description": "זלדה בת אייזיק, מגיהה, תושבת לנינגרד, פונתה ב־1942 לאוסה שבמחוז פרם (מולוטוב).",
    "url": YV_ZELDA_URL,
}
YV_SIMA_EVAC_IMAGE = {
    "src": YV_SIMA_EVAC_SRC,
    "caption": "רשימת מפונים לאוסה, 1942, יד ושם רשומה 9993230: Простакова Сима, ילידת 1931, בת Solomon ו־Zelda, תלמידה מלנינגרד",
    "credit": YADVASHEM_EVAC_CREDIT,
    "transcription": "Простакова Сима Соломоновна | 1931 | отец Соломон | мать Зельда | Ленинград | учащаяся | эвакуирована | Оса, 1942",
    "title": "יד ושם 9993230 — סימה פרוסטקובה ברשימת הפינוי לאוסה",
    "date": "1942",
    "description": "סימה בת שלמה (Solomon) וזלדה (Zelda), תלמידה, תושבת לנינגרד, פונתה ב־1942 עם אמה לאוסה שבמחוז פרם.",
    "url": YV_SIMA_URL,
}

# --- Prostkov / Ben-Aryeh ---
person(
    id="rachel",
    displayName="רחל סגל (לבית בן-אריה / פרוסטקוב)",
    shortName="רחל סגל",
    maidenName="בן-אריה / פרוסטקוב",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="ben-aryeh",
    role="סבתא — שורש העץ",
    residence="בני ברק",
    deathHebrew="יום חמישי י׳ בסיון תשנ״ח",
    deathGregorian="4 ביוני 1998",
    burial="הר המנוחות, ירושלים — חברה קדישא ראשית כללית, גוש פרושים 31 / לא, חלקה 1, שורה 7, מקום 5, לצד אמה הרבנית דובה",
    bio="רחל סגל לבית בן-אריה (פרוסטקוב) היא שורש עץ המשפחה באתר זה. בתם של הרב צבי מאיר בן-אריה (פרוסטקוב) והרבנית דובה בן-אריה לבית שפירא, ואחותה של זלדה (זיווה). התגוררה בבני ברק. נפטרה ביום חמישי י׳ בסיון תשנ״ח (4 ביוני 1998) ונטמנה בהר המנוחות בירושלים, לצד אמה.",
    parentIds=["tzvi-meir", "doba"],
    portrait="images/rachel-segal-gravestone.jpg",
    images=[RACHEL_GRAVESTONE],
    sources=[
        {
            "label": "Gravez — רחל סגל",
            "url": "https://gravez.me/deceased/1457B5DA-367E-4BCE-9C5D-6B7739D9130F",
        }
    ],
)

person(
    id="ziva",
    displayName="זלדה (זיווה)",
    shortName="זלדה (זיווה)",
    gender="female",
    status="living",
    honorific="תבדלח״א",
    branch="ben-aryeh",
    role="אחותה של סבתא רחל",
    bio="זלדה, שכינויה זיווה, היא אחותה של סבתא רחל, בתם של הרב צבי מאיר בן-אריה (פרוסטקוב) והרבנית דובה בן-אריה לבית שפירא. תבדלח״א. לפי עדותה, בנות משפחת בן-אריה היו סועדות חינם במסעדת ״ישורון״ של זושא ריבקין בתל אביב, בתור בנות דודות.",
    notes="עדות חיה של זלדה (זיווה), תבדלח״א: בנות בן-אריה אכלו חינם במסעדת ישורון של זושא ריבקין בתל אביב, בתור בנות דודות. שתי תמונות מחתונה בכפר חב״ד פתחו את החקירה הגנאלוגית על הקשר ריבקין–בן-אריה. ב־28.12.2026 זוהתה התמונה הצבעונית כחתונת מרדכי (מוטקה) ציבין, ובה סבתא דובה וסבתא רחל בתמונת המשפחה המרכזית לצד שיינה ריבקין לבית אזימוב, משפחת ציבין, ופסיה ורישא וולובסקי. באותו יום זוהתה גם התמונה בשחור־לבן: במרכז עומד ר' שלמה מנחם מענדל אזימוב מלוד, אחיה של שיינא; לימינו (משמאל בתמונה) אחותו שיינא ריבקין לבית אזימוב; בשורה התחתונה מימין לשמאל סבתא דובה בן-אריה, סבתא רחל סגל, ובשמאל למטה דודה זלדה (זיווה) בזיהוי משוער. האישה העומדת מימין למעלה טרם זוהתה.",
    parentIds=["tzvi-meir", "doba"],
    images=[WEDDING_1_IMAGE, WEDDING_2_IMAGE],
)

person(
    id="tzvi-meir",
    displayName="הרב צבי מאיר בן-אריה (פרוסטקוב)",
    shortName="הרב צבי מאיר בן-אריה",
    gender="male",
    status="deceased",
    honorific="ז״ל",
    branch="ben-aryeh",
    role="אביה של סבתא רחל",
    birthYear="1902",
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    occupation="רב ולמדן; מסר שיעור תלמוד",
    deathHebrew="י״ג בתמוז תשי״ב",
    deathGregorian="6 ביולי 1952",
    burial="בית העלמין קריית שאול, תל אביב — גוש 5, אזור 3, שורה 14, מקום 16",
    bio="הרב צבי מאיר בן-אריה (פרוסטקוב), בנו של מנחם מענדל לייב סופר פרוסטקוב מקלימוביץ׳ (פלך מוהילב, בלארוס) ושל סימא רחל בת שלמה זלמן. נולד ב־1902 בקלימוביץ׳, לפי מכתב רפאל ורדי מ־16.3.1966 ולפי כרטיס יצחק ריפקין מ־9.6.1947. תלמיד ישיבות מיר וסלבודקה, מעשרת מייסדי ישיבת חברון, וניצול מאורעות תרפ״ט (1929). לפי מכתב ורדי עלה ב־1925 מסלבודקה דרך ישיבת כנסת ישראל, שהה בחברון עד 1929, עבר לירושלים ב־1929, ואחר כך לתל אביב. ב־30 באפריל 1936 פורסם בעתון הרשמי של ממשלת פלשתינה (The Palestine Gazette), עמ׳ 512, שינוי שמו הרשמי: משם הישן Prostakow Girsas לשם החדש Benarje Zwi Meir, בנתינות פלסטינית ובכתובת ירושלים. Girsas הוא הכתיב הליטאי לשם הירש / צבי, מתקופת ישיבת סלבודקה בליטא. השם בן-אריה נבחר על שם אביו מנחם מנדל לייב — לייב הוא אריה. השם מאיר עובר בבית פרוסטק ממאיר בן יוסל, ראש משק הבית בשומיאץ׳ ב־1851 וב־1858. מסר שיעור תלמוד בהיכל התלמוד ברחוב יהודה הלוי 13 בתל אביב, כפי שדווח בעיתון הארץ ב־7 ביולי 1938. אחיו שלמה זלמן פרוסטקוב חיפש אותו מלנינגרד ב־1966. נפטר בי״ג בתמוז תשי״ב (6 ביולי 1952) ונטמן בבית העלמין קריית שאול.",
    notes="בקטלוג הספרייה הלאומית נרשמה בטעות שנת פטירה 1942 במקום 1952. ב־24 בדצמבר 2026 התקבל מהספרייה הלאומית תצלום הדיוקן הרשמי מתיק ארכיון דוד תדהר ARC. 4* 1489 03 6886. הכיתוב המודפס מתחת לדיוקן: הרב צבי מאיר בן-אריה נ\"י (פרוסטקוב) (ב\"ר מנדיל ליב שי', קלימביץ פלך מוהליב, רוסיא). למד בישיבות מיר, סלובודקא וחברון. הערת עיפרון בכתב יד מתחת לכיתוב: היכל התלמוד, ת\"א. תיקון שנת הפטירה בקטלוג הועבר לצוות הקטלוג של הספרייה הלאומית (פנייה 00293045). באותו יום התקבלה גם סריקת העתון הרשמי מ־30.4.1936, עמ׳ 512, המתעדת את שינוי השם מ־Prostakow Girsas ל־Benarje Zwi Meir. בתיק 96403 בארכיון הציוני המרכזי נשמרו כרטיס 1947 של יצחק ריפקין ומכתבי 1966 של רפאל ורדי, דובה בן־אריה ושיפמן בן־אריה.",
    gravestoneInscription="פ״נ\nהרב ר׳ צבי מאיר\nב״ר מנחם מנדל לייב ז״ל\nבן – אריה\n(פרוסטקוב)\nישב באהלה של תורה\nכל ימיו\nביסורים ובסבל\nנפטר י״ג תמוז תשי״ב\nת.נ.צ.ב.ה.",
    parentIds=["menachem-mendel", "rivka"],
    spouseIds=["doba"],
    portrait="images/tzvi-meir-portrait-nli.jpg",
    portraitCredit="מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית",
    images=[
        {
            "src": "images/tzvi-meir-portrait-nli.jpg",
            "caption": "תצלום דיוקן רשמי של הרב צבי מאיר בן-אריה (פרוסטקוב) מארכיון דוד תדהר",
            "credit": "מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית",
            "transcription": "הרב צבי מאיר בן-אריה נ\"י (פרוסטקוב) (ב\"ר מנדיל ליב שי', קלימביץ פלך מוהליב, רוסיא). למד בישיבות מיר, סלובודקא וחברון.",
            "pencilNote": "היכל התלמוד, ת\"א",
        },
        TZVI_MEIR_GRAVESTONE,
        {
            "src": "images/tidhar-envelope-nli.jpg",
            "caption": "מעטפת התצלום: ״בן-אריה, הרב צבי מאיר (פרוסטקוב)״ ו״תמונה״",
            "credit": "מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית",
        },
        {
            "src": "images/tidhar-folder-nli.jpg",
            "caption": "תיק ארכיון דוד תדהר בספרייה הלאומית, ARC. 4* 1489 03 6886, ברקוד NLI1378678",
            "credit": "מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית",
        },
        GAZETTE_IMAGE,
        VARDI_1966_IMAGE,
        RIFKIN_1947_IMAGE,
        AGENCY_1966_IMAGE,
    ],
    sources=[
        {
            "label": "Gravez — הרב צבי מאיר בן-אריה",
            "url": "https://gravez.me/deceased/69CE7413-0D2A-4258-BFF9-8C1245F011A8",
        },
        {
            "label": "הארץ, 7 ביולי 1938",
            "url": "https://www.nli.org.il/he/newspapers/?a=d&d=haretz19380707-01.2.64",
        },
        {
            "label": "הספרייה הלאומית — ארכיון דוד תדהר",
            "url": "https://www.nli.org.il/he/archives/NNL_ARCHIVE_AL997014373140905171",
        },
        {
            "label": "ארכיון המדינה — העתון הרשמי של ממשלת פלשתינה (א״י)",
            "url": GAZETTE_URL,
        },
        {
            "label": "הארכיון הציוני המרכזי — המדור לחיפוש קרובים",
            "url": CZA_SEARCH_URL,
        },
    ],
)

person(
    id="doba",
    displayName="הרבנית דובה בן-אריה לבית שפירא",
    shortName="הרבנית דובה בן-אריה",
    maidenName="שפירא",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="shapira",
    role="אמה של סבתא רחל",
    birthYear="1909",
    birthPlace="רוביזביץ׳ (Rubizhevichi)",
    residence="רחוב רבי עקיבא 112, בני ברק (1956); רחוב מהרש״ל 1, בני ברק (1966)",
    deathHebrew="א׳ באלול תשנ״ט",
    deathGregorian="13 באוגוסט 1999",
    burial="הר המנוחות, ירושלים — גוש פרושים 31, חלקה 1, שורה 7, מקום 4, לצד בתה רחל",
    bio="הרבנית דובה בן-אריה לבית שפירא, בתם של ישעיהו שפירא הי״ד והניה (חניה). נולדה ב־1909 ברוביזביץ׳ ועלתה לארץ ב־1936, לפי תשובתה בכתב ידה למדור לחיפוש קרובים ב־26.3.1966. אמה החורגת הייתה בלהה שפירא לבית שלוסברג הי״ד. ב־13 ביוני 1956 מילאה דפי עד ל־19 נספים ממשפחתה. ביד ושם היא מאונדקסת תחת ארבעה איותים: דובה בן אריו, דובה בן אריה, דובה בן ארי, דובה בן אריי. התגוררה בשנת 1956 ברחוב רבי עקיבא 112 בבני ברק, ובשנת 1966 ברחוב מהרש״ל 1 בבני ברק. באותה תשובה כתבה שהיא אלמנתו של צבי מאיר בן־אריה (פרוסטקוב), ושיש לה שתי בנות נשואות ונכדים. נפטרה בא׳ באלול תשנ״ט (13 באוגוסט 1999) ונטמנה בהר המנוחות בירושלים, לצד בתה רחל.",
    parentIds=["yeshayahu", "henia"],
    stepParentIds=["bella"],
    spouseIds=["tzvi-meir"],
    portrait="images/doba-ben-aryeh-gravestone.jpg",
    images=[
        DOBA_GRAVESTONE,
        {
            "src": "images/pot1094079.jpg",
            "caption": "דף העד המקורי שמילאה דובה בכתב ידה ב־13.6.1956 על אביה ישעיהו שפירא",
        },
        DOBA_1966_IMAGE,
        AGENCY_1966_IMAGE,
        SHIFMAN_1966_IMAGE,
    ],
    sources=[
        {
            "label": "Gravez — דובה בן-אריה",
            "url": "https://gravez.me/deceased/CA1A4D35-2D23-4E5C-8C46-81AA308C7568",
        },
        {
            "label": "יד ושם — אשכול ניצולה / מגישה",
            "url": "https://collections.yadvashem.org/he/names/16989611",
        },
        {
            "label": "יד ושם — דף עד ישעיהו שפירא",
            "url": "https://collections.yadvashem.org/he/names/1094079",
        },
        {
            "label": "הארכיון הציוני המרכזי — המדור לחיפוש קרובים",
            "url": CZA_SEARCH_URL,
        },
    ],
)

person(
    id="yesel-prostak",
    displayName="יוסל (יסאל / יוסף) בן מאיר פרוסטק",
    shortName="יוסל בן מאיר פרוסטק",
    gender="male",
    status="unknown",
    branch="ben-aryeh",
    role="אבי מנחם מנדל לייב פרוסטק (סבא רבא של סבתא רחל)",
    birthYear="בערך 1830",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    bio="יוסל (יסאל / יוסף) בן מאיר פרוסטק הוא אביו של מנחם מענדל לייב סופר פרוסטקוב / פרוסטק. ברשימת הרביזיה של שומיאץ׳ מ־29 במאי 1858 נרשם Yesel' בן Meer, בן, והושמט ברשימה הקודמת; גילו 28, כלומר נולד בערך ב־1830. ברשימת 2 באפריל 1851 הוא אינו מופיע במשק הבית של אביו מאיר. שמו עולה גם מרשימות הבוחרים לדומה של קלימוביץ׳ משנת 1906 ומשנת 1907, שבהן בנו נרשם בפטרונים Еселевичъ — ״בן יסל״. ברישום הנישואין של קלימוביץ׳ מ־26.2.1893 נרשם החתן לייב פרוסטק בן יסאל. שם המשפחה הרשמי היה Простакъ (פרוסטק); הצורה פרוסטקוב התפתחה ממנו.",
    notes="איך הגענו למסקנה: רשימות הדומה קבעו את שם האב יסל. רשימת 1858 של שומיאץ׳ זיהתה את יסל עצמו כבן מאיר, בן 28, שהושמט ב־1851. רישום הנישואין של 1893 חוזר על הפטרונים יסאל. כך נסגר הפער בין דור הדומה לבין משק הבית של מאיר בן יוסל.",
    parentIds=["meir-prostak", "freyda-prostak"],
    images=[REVISION_IMAGE, MARRIAGE_IMAGE, DUMA_1906_IMAGE, DUMA_1907_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        },
        {
            "label": "JewishGen — נישואין וגירושין בבלארוס",
            "url": JEWISHGEN_MARRIAGE_URL,
        },
        {
            "label": "Wikimedia Commons — רשימת בוחרי הדומה בקלימוביץ׳, 1906",
            "url": DUMA_1906_URL,
        },
        {
            "label": "Wikimedia Commons — רשימת בוחרי הדומה בקלימוביץ׳, 1907",
            "url": DUMA_1907_URL,
        },
    ],
)

person(
    id="menachem-mendel",
    displayName="מנחם מענדל לייב סופר פרוסטקוב",
    shortName="מנחם מענדל לייב סופר פרוסטקוב",
    gender="male",
    status="unknown",
    branch="ben-aryeh",
    role="סבא רבא של סבתא רחל מצד אביה",
    birthYear="בערך 1868",
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    occupation="סופר סת״ם",
    bio="מנחם מענדל לייב סופר פרוסטקוב מקלימוביץ׳, פלך מוהילב, בלארוס. סופר סת״ם, ובמשפחה נודע בשם מנחם מנדל לייב סופר פרוסטקוב. בנו של יוסל (יסאל) בן מאיר פרוסטק ואביו של הרב צבי מאיר בן-אריה (פרוסטקוב) ושל שלמה זלמן פרוסטקוב. ברישום הנישואין של קלימוביץ׳ מ־26 בפברואר 1893, NHAB 2406/1/61 מספר 5, נרשם לייב פרוסטק בן יסאל, בן 25, והחתן גרוש; הכלה סימה רוכליה בת שלמה זלמן, בת 22, משומיאץ׳. על המצבה של בנו נכתב: ב״ר מנחם מנדל לייב ז״ל. על מצבת סימא רחל נכתב שהיא אשת מנדל סופר פראסטקוב. ברשימת הבוחרים לדומה של קלימוביץ׳ משנת 1906 נרשם: Простакъ Мендель Еселевичъ, בעל בית בקלימוביץ׳ (שורה 924). ברשימת 1907 נרשם: Проставъ Мендель Еселевичъ, יהודי, שווי נכס 50 רובל, קלימוביץ׳ (עמ׳ 14, שורה 633). הפטרונים Еселевичъ פירושו בן יסל. שם המשפחה הרשמי בקלימוביץ׳ היה Простакъ (פרוסטק); הצורה העברית־יידית פרוסטקוב התפתחה ממנו. הכתיב Проставъ ברשימת 1907 הוא טעות דפוס של Простакъ. התצלום הארכיוני שהתקבל ב־24.12.2026 מראה אותו יושב אל שולחנו וכותב סת״ם.",
    notes="שתי רשימות הדומה הן מקורות ראשוניים בלתי תלויים. הן מאשרות את שם האב יסל ואת שם המשפחה Простакъ, ומסבירות כיצד פרוסטקוב הפך לצורת השם המוכרת במצבה ובכיתוב תדהר. רישום 1893 מוסיף את גיל 25, את היותו גרוש בנישואין אלה, ואת שם אביו יסאל. זהות אשתו הראשונה טרם נמצאה. במשפחה נודע כסופר סת״ם מקלימוביץ׳, מנחם מנדל לייב סופר פרוסטקוב.",
    parentIds=["yesel-prostak"],
    spouseIds=["rivka"],
    portrait=SOFER_PORTRAIT_SRC,
    images=[SOFER_PORTRAIT_IMAGE, MARRIAGE_IMAGE, DUMA_1906_IMAGE, DUMA_1906_NEW_IMAGE, DUMA_1907_IMAGE, SIMA_GRAVESTONE],
    sources=[
        {
            "label": "Wikimedia Commons — רשימת בוחרי הדומה בקלימוביץ׳, 1906",
            "url": DUMA_1906_URL,
        },
        {
            "label": "Wikimedia Commons — רשימת בוחרי הדומה בקלימוביץ׳, 1907",
            "url": DUMA_1907_URL,
        },
        {
            "label": "JewishGen — נישואין וגירושין בבלארוס",
            "url": JEWISHGEN_MARRIAGE_URL,
        },
    ],
)

person(
    id="rivka",
    displayName="סימא רחל בת ר׳ שלמה זלמן",
    shortName="סימא רחל",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="ben-aryeh",
    role="סבתא רבא של סבתא רחל מצד אביה",
    birthYear="בערך 1871",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    deathHebrew="תשרי",
    burial="בית העלמין היהודי בקלימוביץ׳",
    bio="סימא רחל, אמו של הרב צבי מאיר בן-אריה (פרוסטקוב) ושל שלמה זלמן פרוסטקוב, ורעייתו של מנחם מענדל לייב סופר פרוסטקוב. ברישום הנישואין של קלימוביץ׳ מ־26 בפברואר 1893 נרשמה סימה רוכליה בת שלמה זלמן, בת 22, משומיאץ׳. על מצבתה בבית העלמין היהודי בקלימוביץ׳ נכתב: פ״נ האשה היקרה סימא רחל בת ר׳ שלמה זלמן אשת ... מנדל סופר פראסטקוב ... תשרי ... תנצבה. בקטלוג מצבות קלימוביץ׳ נרשמה אבן 152א בשם Простакова (Супер) , בת שלמה זלמן, שנת פטירה 1918; שם הפרטי בקטלוג נקרא שיינא רחל, וייתכן שזו קריאה של סימא רחל על האבן השחוקה.",
    notes="סימא רחל רשומה כבת שלמה זלמן ברישום הנישואין ועל המצבה. רישום חברה קדישא בבית העלמין קריית שאול רושם את שם האם של הרב צבי מאיר כרבקה. לפי מסורת המשפחה ייתכן שרבקה הייתה שמה של אשתו השנייה של מנחם מענדל לייב פרוסטקוב, או שמדובר באי-התאמה ברישום. שם הנעורים של סימא רחל טרם אומת. בכרטיס יצחק ריפקין מ־1947 נרשם שם האם של הירש מאיר כ־Sejne — שאלה פתוחה מול סימא רחל. שנת הפטירה 1918 לקוחה מקטלוג המצבות; על האבן עצמה קריא חודש תשרי, והשנה שחוקה.",
    gravestoneInscription="פ״נ\nהאשה היקרה\nסימא רחל בת ר׳ שלמה זלמן\nאשת ... מנדל סופר פראסטקוב\n... תשרי ...\nתנצבה",
    parentIds=["shlomo-zalman"],
    spouseIds=["menachem-mendel"],
    portrait=SIMA_GRAVE_SRC,
    images=[SIMA_GRAVESTONE, MARRIAGE_IMAGE],
    sources=[
        {
            "label": "JewishGen — נישואין וגירושין בבלארוס",
            "url": JEWISHGEN_MARRIAGE_URL,
        },
        {
            "label": "קטלוג מצבות בית העלמין היהודי בקלימוביץ׳",
            "url": KLIMOVICHI_CEMETERY_URL,
        },
    ],
)

person(
    id="shlomo-prostakov",
    displayName="שלמה זלמן פרוסטקוב",
    shortName="שלמה זלמן פרוסטקוב",
    gender="male",
    status="deceased",
    honorific="ז״ל",
    branch="ben-aryeh",
    role="אחיו של הרב צבי מאיר בן-אריה",
    birthYear="1899",
    birthPlace="בין נישואי ההורים ב־1893 לבין לידת האח צבי מאיר ב־1902",
    deathGregorian="1968",
    deathPlace="לנינגרד",
    burial=f"{LENINGRAD_CEMETERY} — חלקה 49A, מקום 73zG",
    residence="לנינגרד",
    bio="שלמה זלמן פרוסטקוב, אחיו של הרב צבי מאיר בן-אריה (פרוסטקוב) ובנם של מנחם מענדל לייב פרוסטקוב וסימא רחל בת ר׳ שלמה זלמן. נקרא שלמה זלמן על שם סבו מצד האם, ר׳ שלמה זלמן, אביה של סימא רחל. שנת הלידה 1899 עולה ממצבתו, והיא נופלת בין נישואי הוריו ב־26 בפברואר 1893 לבין לידת צבי מאיר ב־1902. ב־16 במרץ 1966 פנה רפאל ורדי מכפר ויתקין אל המדור לחיפוש קרובים בשמו של שלמה, שהיה אז בלנינגרד, וביקש את אחיו צבי מאיר בן־ארי, יליד 1902 בקלימוביץ׳. ב־26 במרץ 1966 השיבה דובה בן־אריה שהיא אלמנתו של צבי מאיר. ב־15 במאי 1966 ביקשה שיפמן בן־אריה, שחתמה ״אני הבת של צבי מאיר ז״ל״, העתק כדי לשלוח אל שלמה ברוסיה. שלמה זלמן היה בחיים בלנינגרד במרץ–מאי 1966, ונפטר ב־1968 בלנינגרד. על מצבתו בבית העלמין קורבנות 9 בינואר בסנט פטרסבורג נכתב: ПРОСТАКОВ / ШЛЕЙМА-ЗАЛМАН / ЛЕЙБОВИЧ / 1899–1968. ЛЕЙБОВИЧ הוא הפטרונים הרוסי ״בן לייב״, על שם אביו מנחם מנדל לייב, ואינו שם משפחה. אשתו זלדה פרוסטקובה בת אייזיק, ובתם סימה פרוסטקובה.",
    notes="השם המלא שלמה זלמן אומת מן המצבה ומן הפטרונים של הבת סימה, שנרשמה Шлеймовна / Соломоновна. אין לפרש את לייבוביץ׳ כשם משפחה. רשימות הפינוי של יד ושם מ־1942 מאשרות את אשתו זלדה ואת בתם סימה כתושבות לנינגרד שפונו לאוסה.",
    gravestoneInscription="ПРОСТАКОВ\nШЛЕЙМА-ЗАЛМАН\nЛЕЙБОВИЧ\n1899–1968",
    parentIds=["menachem-mendel", "rivka"],
    spouseIds=["zelda-prostakova"],
    portrait=SHLOMO_GRAVE_SRC,
    images=[SHLOMO_GRAVESTONE, VARDI_1966_IMAGE, DOBA_1966_IMAGE, SHIFMAN_1966_IMAGE, AGENCY_1966_IMAGE],
    sources=[
        {
            "label": "Gravlov — שלמה זלמן פרוסטקוב",
            "url": GRAVLOV_SHLOMO_URL,
        },
        {
            "label": "הארכיון הציוני המרכזי — המדור לחיפוש קרובים",
            "url": CZA_SEARCH_URL,
        },
        {
            "label": "יד ושם — סימה פרוסטקובה, רשומה 9993230",
            "url": YV_SIMA_URL,
        },
    ],
)

person(
    id="zelda-prostakova",
    displayName="זלדה פרוסטקובה (בת אייזיק)",
    shortName="זלדה פרוסטקובה",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="ben-aryeh",
    role="אשתו של שלמה זלמן פרוסטקוב",
    birthYear="1906",
    deathGregorian="1973",
    deathPlace="לנינגרד",
    burial=f"{LENINGRAD_CEMETERY} — חלקה 49С, מקום w4Q7",
    occupation="מגיהה",
    residence="לנינגרד",
    bio="זלדה פרוסטקובה בת אייזיק (Простакова Зельда Айзиковна), אשתו של שלמה זלמן פרוסטקוב ואמה של סימה. ילידת 1906. מגיהה, תושבת לנינגרד. ברשימת התושבים שפונו לאוסה, שהוכנה ב־1942, נרשמה ביד ושם כמי שפונתה מלנינגרד לאוסה שבמחוז פרם (מולוטוב). נפטרה ב־1973 ונטמנה עם בתה סימה במצבת גרניט משותפת בבית העלמין קורבנות 9 בינואר בסנט פטרסבורג, חלקה 49С, מקום w4Q7.",
    notes="שם האב אייזיק עולה מן הפטרונים Айзиковна ברשימת הפינוי ועל המצבה. מקצוע המגיהה נרשם ברשימת יד ושם כ־Corrector / корректор.",
    gravestoneInscription="ПРОСТАКОВЫ\nЗЕЛЬДА АЙЗИКОВНА 1906–1973\nСИМА ШЛЕЙМОВНА 1931–1989",
    spouseIds=["shlomo-prostakov"],
    portrait=ZELDA_SIMA_GRAVE_SRC,
    images=[ZELDA_SIMA_GRAVESTONE, YV_ZELDA_EVAC_IMAGE],
    yadVashemIds=["9993211"],
    sources=[
        {
            "label": "יד ושם — זלדה פרוסטקובה, רשומה 9993211",
            "url": YV_ZELDA_URL,
        },
        {
            "label": "Gravlov — זלדה פרוסטקובה",
            "url": GRAVLOV_ZELDA_URL,
        },
    ],
)

person(
    id="sima-prostakova",
    displayName="סימה פרוסטקובה (בת שלמה זלמן וזלדה)",
    shortName="סימה פרוסטקובה",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="ben-aryeh",
    role="בתם של שלמה זלמן וזלדה פרוסטקוב; בת דודתה של סבתא רחל",
    birthYear="1931",
    deathGregorian="1989",
    deathPlace="לנינגרד",
    burial=f"{LENINGRAD_CEMETERY} — חלקה 49С, מקום w4Q7",
    occupation="תלמידה (בעת הפינוי ב־1942)",
    residence="לנינגרד",
    bio="סימה פרוסטקובה, בתם של שלמה זלמן פרוסטקוב וזלדה פרוסטקובה. נקראה סימה על שם סבתה מצד האב, סימא רחל. ילידת 1931. ברשימת התושבים שפונו לאוסה ב־1942 נרשמה ביד ושם כתלמידה ותושבת לנינגרד, בת Solomon ו־Zelda, שפונתה עם אמה לאוסה שבמחוז פרם. נפטרה ב־1989 ונטמנה עם אמה במצבת הגרניט המשותפת בבית העלמין קורבנות 9 בינואר בסנט פטרסבורג, חלקה 49С, מקום w4Q7. על האבן נכתב: ПРОСТАКОВЫ / ЗЕЛЬДА АЙЗИКОВНА 1906–1973 / СИМА ШЛЕЙМОВНА 1931–1989.",
    notes="במפתח הטקסט של Gravlov תועתק בטעות הפטרונים השחוק כ־Леймовна. על האבן עצמה קריא ШЛЕЙМОВНА — בת שלמה. רשומת יד ושם מציינת במפורש את האב Solomon ואת האם Zelda.",
    gravestoneInscription="ПРОСТАКОВЫ\nЗЕЛЬДА АЙЗИКОВНА 1906–1973\nСИМА ШЛЕЙМОВНА 1931–1989",
    parentIds=["shlomo-prostakov", "zelda-prostakova"],
    portrait=ZELDA_SIMA_GRAVE_SRC,
    images=[ZELDA_SIMA_GRAVESTONE, YV_SIMA_EVAC_IMAGE],
    yadVashemIds=["9993230"],
    sources=[
        {
            "label": "יד ושם — סימה פרוסטקובה, רשומה 9993230",
            "url": YV_SIMA_URL,
        },
        {
            "label": "Gravlov — סימה פרוסטקובה",
            "url": GRAVLOV_SIMA_URL,
        },
    ],
)

person(
    id="chaya-sara-azimov",
    displayName="חיה שרה אזימוב (בת ר׳ צבי)",
    shortName="חיה שרה אזימוב",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="azimov",
    role="אשת משה ניסן אזימוב; אם שיינא ריבקין לבית אזימוב",
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    deathHebrew="ט״ו באדר ב׳ תרפ״ט",
    deathGregorian="27 במרץ 1929",
    deathPlace="קלימוביץ׳",
    burial="בית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 134",
    residence="קלימוביץ׳",
    bio="חיה שרה אזימוב, אשת משה ניסן אזימוב מקלימוביץ׳ ואמם של שיינא ריבקין לבית אזימוב, פריידא אזימוב, צבי הירש אזימוב ושלמה מנחם מענדל אזימוב. על מצבתה בבית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 134 בסקר 2021, נכתב: חי׳ שרה בת ר׳ צבי. נפטרה בט״ו באדר ב׳ תרפ״ט, הוא שושן פורים, 27 במרץ 1929, בקלימוביץ׳. שם אביה לפי המצבה הוא ר׳ צבי. אמה לפי התשורה ״מיר זיינען פון קלימוביץ׳״ (עמ׳ 17) היא רישא מקלימוביץ׳. זהותו המלאה של ר׳ צבי עדיין אינה ידועה.",
    notes="התשורה אומרת: ברוך צדוק. המצבה אומרת: ר׳ צבי. השערת העבודה, שאינה מוכחת: חיה שרה הייתה בתה של רישא מבעלה הראשון ר׳ צבי (אולי משפחת קזחקוב מחוטימסק — השערה בלבד), ור׳ ברוך צדוק פבזנר היה אביה החורג. כך מוצג בעץ: האם רישא (לפי התשורה), האב ר׳ צבי (לפי המצבה), וברוך צדוק כאב חורג לפי השערה / אב לפי התשורה — ייחוס שנוי במחלוקת. השערה זו מסבירה גם את קריאת בנה צבי הירש בתרמ״ה על שם סב מצד האם. עץ FamilySearch PJFB-Z21 רושם אותה כ־Chaya Sarah POSNER — רישום משתמשים שלא אומת. קטלוג הסקר מתרגם את השורה השחוקה במצבה 134: покоя и отдыха не видела — ומאשר את השלמת הפענוח [מנוחה] לא ראתה.",
    gravestoneInscription=CHAYA_SARA_INSCRIPTION,
    portrait=CHAYA_SARA_GRAVE_SRC,
    images=[CHAYA_SARA_GRAVESTONE, BOOKLET_P17_IMAGE, BOOKLET_P24_IMAGE],
    parentIds=["r-tzvi-chaya-sara", "risha-klimovichi"],
    spouseIds=["moshe-nissan-azimov"],
    stepParentIds=["baruch-tzadok-pevzner"],
    sources=[
        {
            "label": "תמונת מצבה 134 ב־Google Drive",
            "url": CHAYA_SARA_GRAVE_DRIVE_URL,
        },
        {
            "label": "תשורה — עמ׳ 17",
            "url": BOOKLET_PDF_URL + "#page=17",
        },
        {
            "label": "תשורה — עמ׳ 24",
            "url": BOOKLET_PDF_URL + "#page=24",
        },
        {
            "label": "קטלוג בית העלמין בקלימוביץ׳",
            "url": KLIMOVICHI_CEMETERY_URL,
        },
        {
            "label": "FamilySearch — עץ PJFB-Z21 (רישום משתמשים, לא אומת)",
            "url": "https://www.familysearch.org/tree/person/details/PJFB-Z21",
        },
        {
            "label": "חב״דפדיה — צבי הירש אזימוב",
            "url": "https://chabadpedia.co.il/wiki/צבי_הירש_אזימוב",
        },
    ],
)

person(
    id="moshe-nissan-azimov",
    displayName="משה ניסן אזימוב (ב״ר זלמן)",
    shortName="משה ניסן אזימוב",
    gender="male",
    status="deceased",
    honorific="ז״ל",
    branch="azimov",
    role="בעלה של חיה שרה אזימוב; אבי שיינא ריבקין לבית אזימוב",
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    deathHebrew="כסלו תרפ״ד",
    deathGregorian="1923",
    deathPlace="קלימוביץ׳",
    burial="בית העלמין היהודי בקלימוביץ׳, מצבה כפולה מס׳ 244",
    residence="קלימוביץ׳",
    bio="משה ניסן אזימוב, בעלה של חיה שרה אזימוב מקלימוביץ׳ ואביהם של שיינא ריבקין לבית אזימוב, פריידא אזימוב, צבי הירש אזימוב ושלמה מנחם מענדל אזימוב. על המצבה הכפולה מס׳ 244 בבית העלמין היהודי בקלימוביץ׳, בסקר 2021, החצי הימני קריא: פ״נ / איש תם וישר / ה״ה ר׳ משה ניסן / ב״ר זלמן / נ׳ ... כסלו / תרפ״ד תנצב״ה. נפטר בכסלו תרפ״ד, 1923. שם אביו לפי המצבה הוא זלמן בלבד. בקטלוג הסקר נרשם בלי שם משפחה: Моше Нисан | Залман | 1923, והאבן סומנה כמצבה כפולה.",
    notes="כשאין דיוקן, תצלומי המצבה מוצגים בכרטיס. מצבה 244 היא מצבת אב ובן משותפת. החצי השמאלי נושא את ר׳ צבי הירש ב״ר משה, שנפטר בתרע״ח (1918); הכיתוב שחוק בחלקו, ובקטלוג: Цви Гирш | Моше | 1918. לפי התשורה (עמ׳ 24–25) ולפי רשומת הנישואין בגומל מ־1916, זה בנם ר׳ צבי הירש אזימוב, ״הירשל קלימוביצ׳ער״, יליד תרמ״ה, אלמן שנישא לעלקא לוין בגומל ב־27.9.1916 (NHABMinsk/3410/4/32, מס׳ 72), ונפטר בשחפת בכ״ח מנחם אב תרע״ח בן 33. שם האב של משה ניסן על המצבה הוא זלמן, בלי ״שלמה״.",
    gravestoneInscription=MOSHE_NISSAN_INSCRIPTION + "\n\n" + MOSHE_NISSAN_LEFT_INSCRIPTION,
    portrait=MOSHE_NISSAN_GRAVE_SRC,
    images=[MOSHE_NISSAN_GRAVESTONE, MOSHE_NISSAN_GRAVESTONE_2, BOOKLET_P24_IMAGE],
    spouseIds=["chaya-sara-azimov"],
    sources=[
        {
            "label": "קטלוג בית העלמין בקלימוביץ׳",
            "url": KLIMOVICHI_CEMETERY_URL,
        },
        {
            "label": "תמונה 1 ב־Google Drive",
            "url": MOSHE_NISSAN_GRAVE_DRIVE_1_URL,
        },
        {
            "label": "תמונה 2 ב־Google Drive",
            "url": MOSHE_NISSAN_GRAVE_DRIVE_2_URL,
        },
        {
            "label": "חב״דפדיה — צבי הירש אזימוב",
            "url": "https://chabadpedia.co.il/wiki/צבי_הירש_אזימוב",
        },
        {
            "label": "תשורה — עמ׳ 24",
            "url": BOOKLET_PDF_URL + "#page=24",
        },
    ],
)

person(
    id="tzvi-hirsch-azimov",
    displayName="ר׳ צבי הירש אזימוב (הירשל קלימוביצ׳ער)",
    shortName="צבי הירש אזימוב",
    gender="male",
    status="deceased",
    honorific="ז״ל",
    branch="azimov",
    role="בן משה ניסן וחיה שרה אזימוב; החצי השמאלי של מצבה 244",
    birthYear="תרמ״ה (1884/85)",
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    deathHebrew="כ״ח מנחם אב תרע״ח",
    deathGregorian="1918",
    deathPlace="קלימוביץ׳",
    burial="בית העלמין היהודי בקלימוביץ׳, מצבה כפולה מס׳ 244, החצי השמאלי",
    occupation="חוזר מאמרי הרבי הרש״ב; מראשוני תלמידי תומכי תמימים",
    residence="קלימוביץ׳ וליובאוויטש",
    bio="ר׳ צבי הירש אזימוב, ״הירשל קלימוביצ׳ער״, נולד בקלימוביץ׳ בתרמ״ה (1884/85) לר׳ משה ניסן אזימוב ולחיה שרה. היה מראשוני תלמידי תומכי תמימים בליובאוויטש, והגיע לשם בתרנ״ז או בתרנ״ח. היה חוזר של מאמרי הרבי הרש״ב. נפטר בשחפת בכ״ח מנחם אב תרע״ח (1918), בן שלושים ושלוש. בזיווג שני נשא את עלקא בת ר׳ יהושע העשיל לוין.",
    notes="הזיהוי עם החצי השמאלי של מצבה 244 נשען על התאמת השם, שם האב משה, ושנת הפטירה תרע״ח, ועל התשורה עמ׳ 24–25. רשומת הנישואין בגומל מ־27.9.1916 (NHAB 3410/4/32, מס׳ 72) רושמת את גירשא בן מובשא ניסן, אלמן, שנישא לעלקא לוין. בנו ר׳ חיים הלל אזימוב התייתם בילדותו, ובתרצ״ו נישא לרישא בת ר׳ שמואל פבזנר (תשורה עמ׳ 25 ו־45). אין בכרטיס זה שמות צאצאים חיים.",
    gravestoneInscription=MOSHE_NISSAN_LEFT_INSCRIPTION,
    portrait=MOSHE_NISSAN_GRAVE_SRC,
    images=[MOSHE_NISSAN_GRAVESTONE, MOSHE_NISSAN_GRAVESTONE_2, BOOKLET_P24_IMAGE, BOOKLET_P25_IMAGE, BOOKLET_P45_IMAGE],
    parentIds=["moshe-nissan-azimov", "chaya-sara-azimov"],
    spouseIds=["elka-levin"],
    sources=[
        {"label": "תשורה — עמ׳ 24", "url": BOOKLET_PDF_URL + "#page=24"},
        {"label": "תשורה — עמ׳ 25", "url": BOOKLET_PDF_URL + "#page=25"},
        {"label": "תשורה — עמ׳ 45", "url": BOOKLET_PDF_URL + "#page=45"},
        {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
        {"label": "תמונה 1 ב־Google Drive", "url": MOSHE_NISSAN_GRAVE_DRIVE_1_URL},
        {"label": "חב״דפדיה — צבי הירש אזימוב", "url": "https://chabadpedia.co.il/wiki/צבי_הירש_אזימוב"},
    ],
)

person(
    id="elka-levin",
    displayName="עלקא לוין (בת ר׳ יהושע העשיל)",
    shortName="עלקא לוין",
    maidenName="לוין",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="azimov",
    role="אשתו השנייה של ר׳ צבי הירש אזימוב",
    bio="עלקא בת ר׳ יהושע העשיל לוין, אשתו השנייה של ר׳ צבי הירש אזימוב. הנישואין נרשמו בגומל ב־27.9.1916, והתשורה (עמ׳ 25) מציינת את הזיווג השני.",
    notes="רשומת גומל רושמת את החתן כאלמן.",
    spouseIds=["tzvi-hirsch-azimov"],
    sources=[
        {"label": "תשורה — עמ׳ 25", "url": BOOKLET_PDF_URL + "#page=25"},
    ],
)

person(
    id="r-tzvi-chaya-sara",
    displayName="ר׳ צבי (אבי חיה שרה לפי המצבה)",
    shortName="ר׳ צבי",
    gender="male",
    status="unknown",
    branch="pevzner",
    role="אבי חיה שרה לפי מצבה 134; זהות מלאה פתוחה",
    bio="ר׳ צבי הוא אביה של חיה שרה לפי מצבתה בקלימוביץ׳, מצבה 134: חי׳ שרה בת ר׳ צבי. זהותו המלאה עדיין אינה ידועה. השערת העבודה: הוא היה בעלה הראשון של רישא, ואולי משפחת קזחקוב מחוטימסק. זו השערה בלבד.",
    notes="סקר בית הקברות מדצמבר 2026 לא מצא מצבה של ר׳ צבי זה. הכיוון הפתוח: בעלה הראשון של רישא (חוטימסק? קזחקוב?).",
    spouseIds=["risha-klimovichi"],
    sources=[
        {"label": "תמונת מצבה 134 ב־Google Drive", "url": CHAYA_SARA_GRAVE_DRIVE_URL},
        {"label": "תשורה — עמ׳ 17, הערה 15", "url": BOOKLET_PDF_URL + "#page=17"},
    ],
)

person(
    id="risha-klimovichi",
    displayName="רישא מקלימוביץ׳",
    shortName="רישא",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="pevzner",
    role="אם חיה שרה לפי התשורה; אשת ר׳ ברוך צדוק פבזנר",
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    residence="קלימוביץ׳",
    bio="רישא מקלימוביץ׳, אשת ר׳ ברוך צדוק פבזנר. התשורה (עמ׳ 17) רושמת שלהם חמש בנות, ובהן חיה שרה שנישאה לר׳ משה ניסן אזימוב. הערה 15: רישא הייתה נשואה לפני כן, נולדו לה בנות, והיא התגרשה; היה לה בן יהודה לייב קזחקוב מחוטימסק, כנראה מנישואיה הראשונים.",
    notes="לפי השערת העבודה, חיה שרה היא בתה מבעלה הראשון ר׳ צבי, ולא בת ברוך צדוק. האם רישא מקושרת לחיה שרה לפי התשורה.",
    spouseIds=["r-tzvi-chaya-sara", "baruch-tzadok-pevzner"],
    sources=[
        {"label": "תשורה — עמ׳ 17", "url": BOOKLET_PDF_URL + "#page=17"},
    ],
    images=[BOOKLET_P17_IMAGE],
)

person(
    id="baruch-tzadok-pevzner",
    displayName="ר׳ ברוך צדוק פבזנר",
    shortName="ברוך צדוק פבזנר",
    gender="male",
    status="deceased",
    honorific="ז״ל",
    branch="pevzner",
    role="אב חורג לפי השערה / אב לפי התשורה — ייחוס שנוי במחלוקת",
    bio="ר׳ ברוך צדוק פבזנר, בן ר׳ משה דב בער בן ר׳ מרדכי פויזנער, אחי אדמו״ר הזקן. נשא את רישא מקלימוביץ׳. התשורה (עמ׳ 17 ו־24) רושמת את חיה שרה כבתו. מצבה 134 רושמת אותה כבת ר׳ צבי. לכן הוא מוצג כאן כאב חורג לפי השערה, ואב לפי התשורה — ייחוס שנוי במחלוקת.",
    notes="ייחוס חיה שרה אליו שנוי במחלוקת: התשורה רושמת אותו כאב, ומצבה 134 רושמת את ר׳ צבי. השערת העבודה היא שהיה אב חורג. המחלוקת נשארת פתוחה.",
    spouseIds=["risha-klimovichi"],
    sources=[
        {"label": "תשורה — עמ׳ 17", "url": BOOKLET_PDF_URL + "#page=17"},
        {"label": "תשורה — עמ׳ 24", "url": BOOKLET_PDF_URL + "#page=24"},
    ],
    images=[BOOKLET_P17_IMAGE, BOOKLET_P24_IMAGE],
)

person(
    id="masha-mala-pevzner",
    displayName="מאשא מאלה פבזנר",
    shortName="מאשא מאלה",
    maidenName="פבזנר",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="pevzner",
    role="בת רישא וברוך צדוק לפי התשורה; אחות או אחות־למחצה של חיה שרה",
    bio="מאשא מאלה, הבכורה מחמש בנות רישא ור׳ ברוך צדוק לפי התשורה (עמ׳ 17), נישאה לבן דודה ר׳ מרדכי פבזנר בן ר׳ שניאור זלמן. בתם שיינא באשא נישאה לר׳ יהושע זעליג הכהן ריבקין. אם חיה שרה היא בת רישא, מאשא מאלה היא אחותה או אחותה־למחצה, ומכאן ענף ריבקין זה יורד מאחותה של חיה שרה.",
    notes="ענף צדדי. הקשר לחיה שרה עובר דרך האם רישא לפי התשורה.",
    parentIds=["baruch-tzadok-pevzner", "risha-klimovichi"],
    spouseIds=["mordechai-pevzner"],
    sources=[
        {"label": "תשורה — עמ׳ 17", "url": BOOKLET_PDF_URL + "#page=17"},
        {"label": "תשורה — עמ׳ 32", "url": BOOKLET_PDF_URL + "#page=32"},
    ],
    images=[BOOKLET_P17_IMAGE, BOOKLET_P32_IMAGE],
)

person(
    id="mordechai-pevzner",
    displayName="ר׳ מרדכי פבזנר",
    shortName="מרדכי פבזנר",
    gender="male",
    status="deceased",
    honorific="ז״ל",
    branch="pevzner",
    role="בעלה של מאשא מאלה; אבי שיינא באשא",
    bio="ר׳ מרדכי פבזנר, בן ר׳ שניאור זלמן, נשא את בת דודתו מאשא מאלה. בתם שיינא באשא נולדה בקלימוביץ׳ בתרמ״א (תשורה עמ׳ 32).",
    spouseIds=["masha-mala-pevzner"],
    sources=[
        {"label": "תשורה — עמ׳ 17", "url": BOOKLET_PDF_URL + "#page=17"},
        {"label": "תשורה — עמ׳ 32", "url": BOOKLET_PDF_URL + "#page=32"},
    ],
)

person(
    id="sheyna-basha-rivkin",
    displayName="שיינא באשא ריבקין לבית פבזנר",
    shortName="שיינא באשא",
    maidenName="פבזנר",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="pevzner",
    role="בת מאשא מאלה ומרדכי פבזנר; אשת ר׳ יהושע זעליג ריבקין",
    birthYear="תרמ״א",
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    bio="שיינא באשא נולדה בקלימוביץ׳ בתרמ״א, בת שנייה לר׳ מרדכי ומאשא מאלה פבזנר, ונישאה לר׳ יהושע זעליג הכהן ריבקין (תשורה עמ׳ 32–33). בנם ר׳ מרדכי הכהן ריבקין נולד בקלימוביץ׳ בפורים תרע״ז.",
    notes="ענף צדדי. אין בכרטיס זה שמות צאצאים חיים.",
    parentIds=["mordechai-pevzner", "masha-mala-pevzner"],
    spouseIds=["yehoshua-zelig-rivkin"],
    sources=[
        {"label": "תשורה — עמ׳ 32", "url": BOOKLET_PDF_URL + "#page=32"},
        {"label": "תשורה — עמ׳ 33", "url": BOOKLET_PDF_URL + "#page=33"},
    ],
    images=[BOOKLET_P32_IMAGE, BOOKLET_P33_IMAGE],
)

person(
    id="yehoshua-zelig-rivkin",
    displayName="ר׳ יהושע זעליג הכהן ריבקין",
    shortName="יהושע זעליג ריבקין",
    gender="male",
    status="deceased",
    honorific="ז״ל",
    branch="pevzner",
    role="בעלה של שיינא באשא פבזנר; מצבה 325 בקלימוביץ׳",
    deathHebrew="תרפ״ט",
    deathPlace="קלימוביץ׳",
    burial="בית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 325",
    residence="קלימוביץ׳",
    occupation="מומחה לעצים",
    bio="ר׳ יהושע זעליג הכהן ריבקין, בן ר׳ שמעון וגנעשא (איידלה), בעלה של שיינא באשא בת ר׳ מרדכי פבזנר. התשורה (עמ׳ 32–33) מאמתת את שם המשפחה ריבקין. על מצבה 325: יהושע זעליג ב״ר שמעון הכהן. בנם ר׳ מרדכי הכהן ריבקין נולד בקלימוביץ׳ בפורים תרע״ז (עמ׳ 35).",
    notes="בסקר קודם שם המשפחה סומן כלא ודאי. התשורה סוגרת את שם המשפחה: ריבקין. זה ענף צדדי דרך מאשא מאלה, אחותה או אחותה־למחצה של חיה שרה.",
    gravestoneInscription=RIVKIN_325_INSCRIPTION,
    portrait=RIVKIN_325_GRAVE_SRC,
    images=[RIVKIN_325_GRAVESTONE, BOOKLET_P32_IMAGE, BOOKLET_P33_IMAGE],
    spouseIds=["sheyna-basha-rivkin"],
    sources=[
        {"label": "תשורה — עמ׳ 32", "url": BOOKLET_PDF_URL + "#page=32"},
        {"label": "תשורה — עמ׳ 33", "url": BOOKLET_PDF_URL + "#page=33"},
        {"label": "תשורה — עמ׳ 35", "url": BOOKLET_PDF_URL + "#page=35"},
        {"label": "תצלום מצבה 325 ב־Google Drive", "url": RIVKIN_325_DRIVE_URL},
        {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
    ],
)

person(
    id="shlomo-zalman",
    displayName="שלמה זלמן משומיאץ׳",
    shortName="שלמה זלמן",
    gender="male",
    status="unknown",
    branch="ben-aryeh",
    role="אביה של סימא רחל; סבה של הרב צבי מאיר",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    bio="שלמה זלמן, אביה של סימא רחל. שמו עולה מרישום הנישואין של קלימוביץ׳ מ־26.2.1893, שבו הכלה נרשמה סימה רוכליה בת שלמה זלמן משומיאץ׳, וממצבת סימא רחל: בת ר׳ שלמה זלמן. על שמו נקרא נכדו שלמה זלמן פרוסטקוב, אחיו של הרב צבי מאיר. שם משפחתו טרם אומת.",
    notes="שם הנעורים של בית שלמה זלמן נשאר קצה חוט פתוח.",
)

person(
    id="yosel-prostak-elder",
    displayName="יוסל (יוסף) פרוסטק הראשון",
    shortName="יוסל פרוסטק הראשון",
    gender="male",
    status="unknown",
    branch="ben-aryeh",
    role="אבי מאיר וניסן פרוסטק; דור ראשון מתועד בשומיאץ׳",
    birthYear="בערך 1790",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    bio="יוסל (יוסף) פרוסטק הראשון הוא אביהם של מאיר וניסן, לפי רשימות הרביזיה של שומיאץ׳ מ־1851 ומ־1858, שבהן שני האחים נרשמו בני Yosel'. שנת לידתו המשוערת, בערך 1790, נגזרת מגיל בניו: מאיר היה בן 37 ב־1851 וניסן בן 35. יוסל עצמו אינו מופיע במשק הבית של 1851 בסריקה שבארכיון זה.",
    notes="איך הגענו שני דורות אחורה: רשימות 1851 ו־1858 של שומיאץ׳ מתעדות את מאיר בן יוסל כראש משק הבית. עיירת שומיאץ׳ תואמת את עיירת הולדתה של סימא רחל ברישום 1893. השם מאיר עובר אחר כך אל הרב צבי מאיר. רשימת 1834 של שומיאץ׳, שכבר תורגמה ב־JewishGen, היא הקצה הבא לחיפוש יוסל עצמו.",
    images=[REVISION_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        }
    ],
)

person(
    id="meir-prostak",
    displayName="מאיר בן יוסל פרוסטק",
    shortName="מאיר בן יוסל פרוסטק",
    gender="male",
    status="unknown",
    branch="ben-aryeh",
    role="אבי יוסל בן מאיר; ראש משק הבית בשומיאץ׳",
    birthYear="בערך 1814",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    bio="מאיר בן יוסל פרוסטק, ראש משק הבית בשומיאץ׳. ברשימת 2 באפריל 1851 נרשם בן 20 ברביזיה הקודמת ובן 37 ברביזיה זו, כלומר נולד בערך ב־1814. ברשימת 29 במאי 1858 נרשם בן 37 ו־44. אשתו פריידה. ילדיו הידועים: יוסל, שהושמט ב־1851 והיה בן 28 ב־1858, ושיינא, בת 5 ב־1851.",
    notes="השם מאיר עובר אל הרב צבי מאיר בן-אריה. זה אחד העוגנים שמחברים את משק הבית של שומיאץ׳ אל ענף פרוסטקוב.",
    parentIds=["yosel-prostak-elder"],
    spouseIds=["freyda-prostak"],
    images=[REVISION_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        }
    ],
)

person(
    id="freyda-prostak",
    displayName="פריידה בת שכנו",
    shortName="פריידה בת שכנו",
    gender="female",
    status="unknown",
    branch="ben-aryeh",
    role="אשתו של מאיר בן יוסל פרוסטק",
    birthYear="בערך 1816",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    bio="פריידה, אשת מאיר בן יוסל פרוסטק. ברשימת 1851 נרשמה בת 35, ושם אביה תועתק Yokhna עם סימן שאלה. ברשימת 1858 נרשמה בת 42, בת Shakhno — שכנו.",
    notes="הפער בין Yokhna ב־1851 לבין Shakhno ב־1858 נשאר לבדיקה מול הסריקה המקורית בניאב מינסק.",
    spouseIds=["meir-prostak"],
    images=[REVISION_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        }
    ],
)

person(
    id="sheyna-prostak",
    displayName="שיינא בת מאיר פרוסטק",
    shortName="שיינא בת מאיר",
    gender="female",
    status="unknown",
    branch="ben-aryeh",
    role="אחותו של יוסל בן מאיר פרוסטק",
    birthYear="בערך 1846",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    bio="שיינא בת מאיר פרוסטק, בתם של מאיר ופריידה. ברשימת 2 באפריל 1851 נרשמה בת 5.",
    parentIds=["meir-prostak", "freyda-prostak"],
    images=[REVISION_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        }
    ],
)

person(
    id="nison-prostak",
    displayName="ניסן בן יוסל פרוסטק",
    shortName="ניסן בן יוסל פרוסטק",
    gender="male",
    status="deceased",
    honorific="ז״ל",
    branch="ben-aryeh",
    role="אחיו של מאיר בן יוסל פרוסטק",
    birthYear="בערך 1816",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    deathGregorian="1855",
    bio="ניסן בן יוסל פרוסטק, אחיו של מאיר. ברשימת 1851 נרשם בן 18 ו־35. ברשימת 1858 נרשם שנפטר ב־1855. אשתו פסיה בת הירש. בנותיהם שרה וציפה.",
    parentIds=["yosel-prostak-elder"],
    spouseIds=["pesya-prostak"],
    images=[REVISION_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        }
    ],
)

person(
    id="pesya-prostak",
    displayName="פסיה בת הירש",
    shortName="פסיה בת הירש",
    gender="female",
    status="unknown",
    branch="ben-aryeh",
    role="אשתו של ניסן בן יוסל פרוסטק",
    birthYear="בערך 1817",
    bio="פסיה בת הירש (Girsha), אשת ניסן בן יוסל. ברשימת 1851 נרשמה בת 34, אשת האח.",
    spouseIds=["nison-prostak"],
    images=[REVISION_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        }
    ],
)

person(
    id="sora-prostak",
    displayName="שרה בת ניסן פרוסטק",
    shortName="שרה בת ניסן",
    gender="female",
    status="unknown",
    branch="ben-aryeh",
    role="בתם של ניסן ופסיה פרוסטק",
    birthYear="בערך 1841",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    bio="שרה בת ניסן פרוסטק. ברשימת 1851 נרשמה בת 10, אחיינית במשק הבית של מאיר.",
    parentIds=["nison-prostak", "pesya-prostak"],
    images=[REVISION_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        }
    ],
)

person(
    id="tsypa-prostak",
    displayName="ציפה בת ניסן פרוסטק",
    shortName="ציפה בת ניסן",
    gender="female",
    status="unknown",
    branch="ben-aryeh",
    role="בתם של ניסן ופסיה פרוסטק",
    birthYear="בערך 1843",
    birthPlace="שומיאץ׳ (Shumyachi), נפת קלימוביץ׳, פלך מוהילב, בלארוס",
    bio="ציפה בת ניסן פרוסטק. ברשימת 1851 נרשמה בת 8, אחיינית במשק הבית של מאיר.",
    parentIds=["nison-prostak", "pesya-prostak"],
    images=[REVISION_IMAGE],
    sources=[
        {
            "label": "JewishGen — רשימות רביזיה של בלארוס",
            "url": JEWISHGEN_REVISION_URL,
        }
    ],
)

# --- Shapira ---
person(
    id="yitzhak-yosef",
    displayName="יצחק יוסף שפירא",
    shortName="יצחק יוסף שפירא",
    gender="male",
    status="unknown",
    branch="shapira",
    role="סבא של הרבנית דובה; אביו של ישעיהו שפירא",
    birthPlace="קופיל (Kopyl)",
    bio="יצחק יוסף שפירא מקופיל, אביו של ישעיהו שפירא וסבו של הרבנית דובה.",
    spouseIds=["zelda-shapira"],
)

person(
    id="zelda-shapira",
    displayName="זלדה",
    shortName="זלדה",
    gender="female",
    status="unknown",
    branch="shapira",
    role="סבתא של הרבנית דובה; אמו של ישעיהו שפירא",
    birthPlace="קופיל (Kopyl)",
    bio="זלדה, אשת יצחק יוסף שפירא ואמו של ישעיהו שפירא מקופיל.",
    spouseIds=["yitzhak-yosef"],
)

person(
    id="yeshayahu",
    displayName="ישעיהו שפירא הי״ד",
    shortName="ישעיהו שפירא",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="shapira",
    role="אביה של הרבנית דובה",
    birthYear="1880",
    birthPlace="קופיל (Kopyl)",
    occupation="סוחר",
    deathGregorian="1942",
    deathPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    bio="ישעיהו שפירא נולד ב־1880 בקופיל, בן יצחק יוסף שפירא וזלדה. סוחר. אשתו הראשונה הייתה הניה (חניה), אמם הביולוגית של דובה, שולמית, הנדה ומלכה. אשתו השנייה הייתה בלהה לבית שלוסברג הי״ד. נרצח ברוביז׳ביץ׳ בשנת 1942.",
    parentIds=["yitzhak-yosef", "zelda-shapira"],
    spouseIds=["henia", "bella"],
    yadVashemIds=["1094079"],
    images=[
        {
            "src": "images/pot1094079.jpg",
            "caption": "דף העד המקורי שהגישה דובה בן-אריה ביד ושם ב־13.6.1956",
        }
    ],
    sources=[
        {
            "label": "יד ושם — ישעיהו שפירא",
            "url": "https://collections.yadvashem.org/he/names/1094079",
        }
    ],
)

person(
    id="henia",
    displayName="הניה (חניה)",
    shortName="הניה (חניה)",
    gender="female",
    status="unknown",
    branch="shapira",
    role="אמה הביולוגית של הרבנית דובה",
    bio="הניה (חניה), אשתו הראשונה של ישעיהו שפירא ואמם הביולוגית של דובה, שולמית, הנדה ומלכה.",
    notes="שם נעוריה טרם נמצא. ראו מדור קצוות חוט ומחקר פתוח.",
    spouseIds=["yeshayahu"],
)

person(
    id="bella",
    displayName="בלהה (בלה) שפירא לבית שלוסברג הי״ד",
    shortName="בלהה שפירא",
    maidenName="שלוסברג",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="schlossberg",
    role="אמה החורגת של הרבנית דובה",
    birthYear="1890",
    birthPlace="נליבוקי (Naliboki)",
    deathGregorian="1942",
    deathPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    bio="בלהה (בלה) לבית שלוסברג נולדה ב־1890 בנליבוקי, בת יצחק והינדה שלוסברג. אשתו השנייה של ישעיהו שפירא ואמה החורגת של דובה, שרשמה בדף העד: בת חורגת. ייתכן שנישאה קודם לכן לדוד שלוסברג. נרצחה ברוביז׳ביץ׳ בשנת 1942.",
    notes="האפשרות לנישואים קודמים לדוד שלוסברג מצוינת במקור כהשערה פתוחה.",
    parentIds=["yitzhak-schlossberg", "hinda-schlossberg-mother"],
    spouseIds=["yeshayahu"],
    yadVashemIds=["932155"],
    sources=[
        {
            "label": "יד ושם — בלהה שפירא",
            "url": "https://collections.yadvashem.org/he/names/932155",
        }
    ],
)

person(
    id="shulamit",
    displayName="שולמית סולובייצ׳יק לבית שפירא הי״ד",
    shortName="שולמית סולובייצ׳יק",
    maidenName="שפירא",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="shapira",
    role="אחותה של הרבנית דובה",
    birthYear="1907",
    birthPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    deathGregorian="1942",
    deathPlace="רוביז׳ביץ׳ / דבורץ",
    bio="שולמית סולובייצ׳יק לבית שפירא נולדה ב־1907 ברוביז׳ביץ׳, בת ישעיהו והניה. נישאה לדוד סולובייצ׳יק, אחיין של בלהה. נרצחה ברוביז׳ביץ׳/דבורץ בשנת 1942.",
    parentIds=["yeshayahu", "henia"],
    spouseIds=["david-soloveitchik"],
    yadVashemIds=["827612", "1672258"],
    sources=[
        {
            "label": "יד ושם — דף עד מדובה בן-אריה",
            "url": "https://collections.yadvashem.org/he/names/827612",
        },
        {
            "label": "יד ושם — דף עד מאסתר בירנבוים",
            "url": "https://collections.yadvashem.org/he/names/1672258",
        },
    ],
)

person(
    id="hinda-sagalovich",
    displayName="הנדה סגלוביץ לבית שפירא הי״ד",
    shortName="הנדה סגלוביץ",
    maidenName="שפירא",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="sagalovich",
    role="אחותה של הרבנית דובה",
    birthYear="1911",
    birthPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    occupation="מורה",
    deathGregorian="1942",
    deathPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    bio="הנדה סגלוביץ לבית שפירא נולדה ב־1911 ברוביז׳ביץ׳, בת ישעיהו והניה. מורה. נישאה ליהודה ארי סגלוביץ. נרצחה ברוביז׳ביץ׳ בשנת 1942.",
    parentIds=["yeshayahu", "henia"],
    spouseIds=["yehuda-aryeh"],
    yadVashemIds=["384297"],
    sources=[
        {
            "label": "יד ושם — הנדה סגלוביץ",
            "url": "https://collections.yadvashem.org/he/names/384297",
        }
    ],
)

person(
    id="malka-shapira",
    displayName="מלכה שפירא הי״ד",
    shortName="מלכה שפירא",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="shapira",
    role="אחותה של הרבנית דובה",
    birthYear="1913",
    birthPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    deathGregorian="1942",
    deathPlace="דבורץ (Dworzec)",
    bio="מלכה שפירא נולדה ב־1913 ברוביז׳ביץ׳, בת ישעיהו והניה. רווקה. נרצחה בדבורץ בשנת 1942.",
    notes="רווקה.",
    parentIds=["yeshayahu", "henia"],
    yadVashemIds=["1677959"],
    sources=[
        {
            "label": "יד ושם — מלכה שפירא",
            "url": "https://collections.yadvashem.org/he/names/1677959",
        }
    ],
)

person(
    id="tzvi-aryeh",
    displayName="צבי אריה שפירא הי״ד",
    shortName="צבי אריה שפירא",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="shapira",
    role="אח למחצה של הרבנית דובה",
    birthYear="1920",
    birthPlace="דולין / סטולין",
    occupation="תלמיד ישיבה",
    deathGregorian="1942",
    deathPlace="לטביה",
    bio="צבי אריה שפירא נולד ב־1920 בדולין/סטולין, בן ישעיהו ובלהה לבית שלוסברג. תלמיד ישיבה. נרצח בלטביה בשנת 1942.",
    parentIds=["yeshayahu", "bella"],
    yadVashemIds=["464290"],
    sources=[
        {
            "label": "יד ושם — צבי אריה שפירא",
            "url": "https://collections.yadvashem.org/he/names/464290",
        }
    ],
)

person(
    id="yosef-yitzhak",
    displayName="יוסף יצחק שפירא הי״ד",
    shortName="יוסף יצחק שפירא",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="shapira",
    role="אח למחצה של הרבנית דובה",
    deathPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    bio="יוסף יצחק שפירא, בן ישעיהו ובלהה לבית שלוסברג. בן 18 במותו. נרצח ברוביז׳ביץ׳.",
    notes="בן 18 בעת הרצחו.",
    parentIds=["yeshayahu", "bella"],
    yadVashemIds=["13769491"],
    sources=[
        {
            "label": "יד ושם — יוסף יצחק שפירא",
            "url": "https://collections.yadvashem.org/he/names/13769491",
        }
    ],
)

person(
    id="chana-shapira",
    displayName="חנה שפירא הי״ד",
    shortName="חנה שפירא",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="shapira",
    role="אחות למחצה של הרבנית דובה",
    deathPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    bio="חנה שפירא, בת ישעיהו ובלהה לבית שלוסברג. בת 17 במותה. נרצחה ברוביז׳ביץ׳.",
    notes="בת 17 בעת הרצחה.",
    parentIds=["yeshayahu", "bella"],
    yadVashemIds=["13731619"],
    sources=[
        {
            "label": "יד ושם — חנה שפירא",
            "url": "https://collections.yadvashem.org/he/names/13731619",
        }
    ],
)

person(
    id="hinda-schlossberg",
    displayName="הנדה (הינדה) שלוסברג הי״ד",
    shortName="הנדה שלוסברג",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="schlossberg",
    role="אחות חורגת של הרבנית דובה (רשומה כאחות)",
    birthYear="1913",
    birthPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    occupation="תלמידה",
    deathPlace="דבורץ (Dworzec)",
    bio="הנדה (הינדה) שלוסברג נולדה ב־1913 ברוביז׳ביץ׳, בת דוד ובלהה, תלמידה. נרצחה בדבורץ. דובה הגדירה אותה ״אחות״; ככל הנראה הייתה בתה של בלהה מנישואים קודמים.",
    parentIds=["david-schlossberg", "bella"],
    yadVashemIds=["1364615"],
    sources=[
        {
            "label": "יד ושם — הנדה שלוסברג",
            "url": "https://collections.yadvashem.org/he/names/1364615",
        }
    ],
)

person(
    id="david-schlossberg",
    displayName="דוד שלוסברג",
    shortName="דוד שלוסברג",
    gender="male",
    status="unknown",
    branch="schlossberg",
    role="אביה של הנדה שלוסברג",
    bio="דוד שלוסברג נזכר כמי שהנדה (הינדה) שלוסברג הייתה בתו ובתה של בלהה. במקור צוין כי ייתכן שבלהה נישאה לו בנישואים קודמים.",
    notes="הקשר לנישואין עם בלהה מצוין כהשערה.",
    spouseIds=["bella"],
)

# --- Schlossberg parents ---
person(
    id="yitzhak-schlossberg",
    displayName="יצחק שלוסברג",
    shortName="יצחק שלוסברג",
    gender="male",
    status="unknown",
    branch="schlossberg",
    role="אביהן של בלהה ומלכה שלוסברג",
    birthPlace="נליבוקי (Naliboki)",
    bio="יצחק שלוסברג מנליבוקי, אביהן של בלהה (אמה החורגת של דובה) ושל אחותה מלכה.",
    spouseIds=["hinda-schlossberg-mother"],
)

person(
    id="hinda-schlossberg-mother",
    displayName="הינדה שלוסברג",
    shortName="הינדה שלוסברג",
    gender="female",
    status="unknown",
    branch="schlossberg",
    role="אמן של בלהה ומלכה שלוסברג",
    birthPlace="נליבוקי (Naliboki)",
    bio="הינדה שלוסברג מנליבוקי, אשת יצחק שלוסברג ואמן של בלהה ומלכה.",
    spouseIds=["yitzhak-schlossberg"],
)

# --- Sagalovich ---
person(
    id="yehuda-aryeh",
    displayName="יהודה ארי סגלוביץ הי״ד",
    shortName="יהודה ארי סגלוביץ",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="sagalovich",
    role="בעלה של הנדה; גיסה של הרבנית דובה",
    birthYear="1907",
    birthPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    occupation="רואה חשבון",
    deathGregorian="1942",
    deathPlace="דבורץ (Dworzec)",
    bio="יהודה ארי סגלוביץ נולד ב־1907 ברוביז׳ביץ׳, בן בנימין וינטע. רואה חשבון. בעלה של הנדה לבית שפירא. נרצח בדבורץ בשנת 1942.",
    parentIds=["binyamin-father", "yenta"],
    spouseIds=["hinda-sagalovich"],
    yadVashemIds=["819004"],
    sources=[
        {
            "label": "יד ושם — יהודה ארי סגלוביץ",
            "url": "https://collections.yadvashem.org/he/names/819004",
        }
    ],
)

person(
    id="zelda-heni",
    displayName="זלדה הני סגלוביץ הי״ד",
    shortName="זלדה הני סגלוביץ",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="sagalovich",
    role="בתם של הנדה ויהודה ארי; אחייניתה של דובה",
    bio="זלדה הני סגלוביץ, בתם של הנדה ויהודה ארי סגלוביץ. בת 3 במותה.",
    notes="בת 3 בעת הרצחה.",
    parentIds=["yehuda-aryeh", "hinda-sagalovich"],
    yadVashemIds=["8900276"],
    sources=[
        {
            "label": "יד ושם — זלדה הני סגלוביץ",
            "url": "https://collections.yadvashem.org/he/names/8900276",
        }
    ],
)

person(
    id="binyamin-child",
    displayName="בנימין סגלוביץ הי״ד",
    shortName="בנימין סגלוביץ",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="sagalovich",
    role="בנם של הנדה ויהודה ארי; אחיינה של דובה",
    bio="בנימין סגלוביץ, בנם של הנדה ויהודה ארי סגלוביץ. בן שנה במותו.",
    notes="בן שנה בעת הרצחו.",
    parentIds=["yehuda-aryeh", "hinda-sagalovich"],
    yadVashemIds=["8900277"],
    sources=[
        {
            "label": "יד ושם — בנימין סגלוביץ",
            "url": "https://collections.yadvashem.org/he/names/8900277",
        }
    ],
)

person(
    id="binyamin-father",
    displayName="בנימין סגלוביץ",
    shortName="בנימין סגלוביץ (האב)",
    gender="male",
    status="unknown",
    branch="sagalovich",
    role="אביו של יהודה ארי סגלוביץ",
    bio="בנימין סגלוביץ, אביו של יהודה ארי סגלוביץ.",
    spouseIds=["yenta"],
)

person(
    id="yenta",
    displayName="ינטע",
    shortName="ינטע",
    gender="female",
    status="unknown",
    branch="sagalovich",
    role="אמו של יהודה ארי סגלוביץ",
    bio="ינטע, אשת בנימין סגלוביץ ואמו של יהודה ארי סגלוביץ.",
    spouseIds=["binyamin-father"],
)

# --- Soloveitchik / Berman ---
person(
    id="malka-soloveitchik",
    displayName="מלכה סולובייצ׳יק לבית שלוסברג הי״ד",
    shortName="מלכה סולובייצ׳יק",
    maidenName="שלוסברג",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="soloveitchik",
    role="אחותה של בלהה; דודתה החורגת של דובה",
    birthYear="1870",
    birthPlace="נליבוקי (Naliboki)",
    deathGregorian="1942",
    deathPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    bio="מלכה סולובייצ׳יק לבית שלוסברג נולדה ב־1870 בנליבוקי, אחותה של בלהה. נישאה לאברהם סולובייצ׳יק. נרצחה ברוביז׳ביץ׳ בשנת 1942.",
    parentIds=["yitzhak-schlossberg", "hinda-schlossberg-mother"],
    spouseIds=["avraham-soloveitchik"],
    yadVashemIds=["851840", "3571449"],
    sources=[
        {
            "label": "יד ושם — דף עד מדובה בן-אריה",
            "url": "https://collections.yadvashem.org/he/names/851840",
        },
        {
            "label": "יד ושם — דף עד מאסתר בירנבוים",
            "url": "https://collections.yadvashem.org/he/names/3571449",
        },
    ],
)

person(
    id="avraham-soloveitchik",
    displayName="אברהם סולובייצ׳יק הי״ד",
    shortName="אברהם סולובייצ׳יק",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="soloveitchik",
    role="בעלה של מלכה לבית שלוסברג",
    birthYear="1868",
    birthPlace="נליבוקי (Naliboki)",
    occupation="סוחר ביצים / חוכר אחוזה",
    deathGregorian="1942",
    deathPlace="רוביז׳ביץ׳ (Rubiezewicze)",
    bio="אברהם סולובייצ׳יק נולד ב־1868 בנליבוקי, בן דוד ומוסיוה. סוחר ביצים וחוכר אחוזה. בעלה של מלכה לבית שלוסברג. נרצח ברוביז׳ביץ׳ בשנת 1942.",
    parentIds=["david-elder", "musia-elder"],
    spouseIds=["malka-soloveitchik"],
    yadVashemIds=["1522014", "401121"],
    sources=[
        {
            "label": "יד ושם — דף עד מדובה בן-אריה",
            "url": "https://collections.yadvashem.org/he/names/1522014",
        },
        {
            "label": "יד ושם — דף עד מאסתר בירנבוים",
            "url": "https://collections.yadvashem.org/he/names/401121",
        },
    ],
)

person(
    id="david-elder",
    displayName="דוד",
    shortName="דוד",
    gender="male",
    status="unknown",
    branch="soloveitchik",
    role="אביו של אברהם סולובייצ׳יק",
    bio="דוד, אביו של אברהם סולובייצ׳יק מנליבוקי, כפי שנרשם בדפי העד.",
    spouseIds=["musia-elder"],
)

person(
    id="musia-elder",
    displayName="מוסיוה",
    shortName="מוסיוה",
    gender="female",
    status="unknown",
    branch="soloveitchik",
    role="אמו של אברהם סולובייצ׳יק",
    bio="מוסיוה, אמו של אברהם סולובייצ׳יק מנליבוקי, כפי שנרשם בדפי העד.",
    spouseIds=["david-elder"],
)

person(
    id="david-soloveitchik",
    displayName="דוד סולובייצ׳יק הי״ד",
    shortName="דוד סולובייצ׳יק",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="soloveitchik",
    role="בעלה של שולמית; אחיין של בלהה",
    birthYear="1902",
    birthPlace="נליבוקי (Naliboki)",
    occupation="סוחר אריגים",
    bio="דוד סולובייצ׳יק, בנם של אברהם ומלכה, נולד ב־1902 בנליבוקי. סוחר אריגים. בעלה של שולמית לבית שפירא. אחיין של בלהה.",
    parentIds=["avraham-soloveitchik", "malka-soloveitchik"],
    spouseIds=["shulamit"],
    yadVashemIds=["14865917", "682570"],
    sources=[
        {
            "label": "יד ושם — דף עד מדובה בן-אריה",
            "url": "https://collections.yadvashem.org/he/names/14865917",
        },
        {
            "label": "יד ושם — דף עד מאסתר בירנבוים",
            "url": "https://collections.yadvashem.org/he/names/682570",
        },
    ],
)

person(
    id="heniu-zelda",
    displayName="הניו זלדה (העניה) סולובייצ׳יק הי״ד",
    shortName="הניו זלדה סולובייצ׳יק",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="soloveitchik",
    role="בתם של דוד ושולמית",
    bio="הניו זלדה (העניה), בתם של דוד ושולמית סולובייצ׳יק. בת 10 במותה.",
    notes="בת 10 בעת הרצחה.",
    parentIds=["david-soloveitchik", "shulamit"],
    yadVashemIds=["13744442", "8659747"],
    sources=[
        {
            "label": "יד ושם — דף עד מדובה בן-אריה",
            "url": "https://collections.yadvashem.org/he/names/13744442",
        },
        {
            "label": "יד ושם — דף עד מאסתר בירנבוים",
            "url": "https://collections.yadvashem.org/he/names/8659747",
        },
    ],
)

person(
    id="aryu",
    displayName="אריו סולובייצ׳יק הי״ד",
    shortName="אריו סולובייצ׳יק",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="soloveitchik",
    role="בנם של דוד ושולמית",
    bio="אריו, בנם של דוד ושולמית סולובייצ׳יק. בן 8 במותו.",
    notes="בן 8 בעת הרצחו.",
    parentIds=["david-soloveitchik", "shulamit"],
    yadVashemIds=["14313637"],
    sources=[
        {
            "label": "יד ושם — אריו סולובייצ׳יק",
            "url": "https://collections.yadvashem.org/he/names/14313637",
        }
    ],
)

person(
    id="sima-soloveitchik",
    displayName="סימה סולובייצ׳יק הי״ד",
    shortName="סימה סולובייצ׳יק",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="soloveitchik",
    role="בתם של דוד ושולמית",
    bio="סימה, בתם של דוד ושולמית סולובייצ׳יק. בת 6 במותה.",
    notes="בת 6 בעת הרצחה.",
    parentIds=["david-soloveitchik", "shulamit"],
    yadVashemIds=["13739599"],
    sources=[
        {
            "label": "יד ושם — סימה סולובייצ׳יק",
            "url": "https://collections.yadvashem.org/he/names/13739599",
        }
    ],
)

person(
    id="rivka-soloveitchik",
    displayName="רבקה סולובייצ׳יק הי״ד",
    shortName="רבקה סולובייצ׳יק",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="soloveitchik",
    role="בתם של דוד ושולמית",
    bio="רבקה, בתם של דוד ושולמית סולובייצ׳יק. בת שנתיים במותה.",
    notes="בת 2 בעת הרצחה.",
    parentIds=["david-soloveitchik", "shulamit"],
    yadVashemIds=["13732331"],
    sources=[
        {
            "label": "יד ושם — רבקה סולובייצ׳יק",
            "url": "https://collections.yadvashem.org/he/names/13732331",
        }
    ],
)

person(
    id="musia-berman",
    displayName="מוסיה ברמן לבית סולובייצ׳יק הי״ד",
    shortName="מוסיה ברמן",
    maidenName="סולובייצ׳יק",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="berman",
    role="אחותו של דוד סולובייצ׳יק",
    deathPlace="דבורץ (Dworzec)",
    bio="מוסיה ברמן לבית סולובייצ׳יק, אחותו של דוד סולובייצ׳יק ובתם של אברהם ומלכה מנליבוקי. תועדה בידי אסתר בירנבוים. נרצחה בדבורץ.",
    parentIds=["avraham-soloveitchik", "malka-soloveitchik"],
    spouseIds=["leizer-berman"],
    yadVashemIds=["898441"],
    sources=[
        {
            "label": "יד ושם — מוסיה ברמן (אסתר בירנבוים)",
            "url": "https://collections.yadvashem.org/he/names/898441",
        }
    ],
)

person(
    id="leizer-berman",
    displayName="לייזר (אליעזר) ברמן הי״ד",
    shortName="לייזר ברמן",
    gender="male",
    status="martyr",
    honorific="הי״ד",
    branch="berman",
    role="בעלה של מוסיה ברמן",
    birthPlace="מולצ׳דז",
    bio="לייזר (אליעזר) ברמן ממולצ׳דז, בעלה של מוסיה לבית סולובייצ׳יק.",
    spouseIds=["musia-berman"],
    yadVashemIds=["349986"],
    sources=[
        {
            "label": "יד ושם — לייזר ברמן",
            "url": "https://collections.yadvashem.org/he/names/349986",
        }
    ],
)

person(
    id="sima-berman",
    displayName="סימה ברמן הי״ד",
    shortName="סימה ברמן",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="berman",
    role="בתם של מוסיה ולייזר ברמן",
    birthYear="1921",
    bio="סימה ברמן, בתם של מוסיה ולייזר ברמן, נולדה ב־1921.",
    parentIds=["leizer-berman", "musia-berman"],
    yadVashemIds=["372871"],
    sources=[
        {
            "label": "יד ושם — סימה ברמן",
            "url": "https://collections.yadvashem.org/he/names/372871",
        }
    ],
)

person(
    id="rivka-berman",
    displayName="רבקה ברמן הי״ד",
    shortName="רבקה ברמן",
    gender="female",
    status="martyr",
    honorific="הי״ד",
    branch="berman",
    role="בתם של מוסיה ולייזר ברמן",
    birthYear="1923",
    bio="רבקה ברמן, בתם של מוסיה ולייזר ברמן, נולדה ב־1923.",
    parentIds=["leizer-berman", "musia-berman"],
    yadVashemIds=["300586"],
    sources=[
        {
            "label": "יד ושם — רבקה ברמן",
            "url": "https://collections.yadvashem.org/he/names/300586",
        }
    ],
)

# Stepmother Bella's side: her birth family, half/step-siblings, and that
# branch's spouses and descendants. Doba, her biological parents, full
# siblings, and those siblings' own families stay untagged and visible.
DOBA_STEP_SIDE_IDS = {
    "bella",
    "tzvi-aryeh",
    "yosef-yitzhak",
    "chana-shapira",
    "hinda-schlossberg",
    "david-schlossberg",
    "yitzhak-schlossberg",
    "hinda-schlossberg-mother",
    "malka-soloveitchik",
    "avraham-soloveitchik",
    "david-elder",
    "musia-elder",
    "musia-berman",
    "leizer-berman",
    "sima-berman",
    "rivka-berman",
}
CORE_VISIBLE_IDS = {
    "doba",
    "yeshayahu",
    "henia",
    "shulamit",
    "hinda-sagalovich",
    "malka-shapira",
    "david-soloveitchik",
    "heniu-zelda",
    "aryu",
    "sima-soloveitchik",
    "rivka-soloveitchik",
}
for p in PEOPLE:
    if p["id"] in DOBA_STEP_SIDE_IDS:
        p["dobaStepSide"] = True
assert DOBA_STEP_SIDE_IDS.isdisjoint(CORE_VISIBLE_IDS)
assert DOBA_STEP_SIDE_IDS <= {p["id"] for p in PEOPLE}

# Relationships from parent/spouse/step fields
seen_spouse = set()
for p in PEOPLE:
    for parent in p["parentIds"]:
        rel("parent", parent, p["id"])
    for step in p["stepParentIds"]:
        rel("step-parent", step, p["id"], "אם חורגת")
    for spouse in p["spouseIds"]:
        key = tuple(sorted([p["id"], spouse]))
        if key not in seen_spouse:
            seen_spouse.add(key)
            rel("spouse", p["id"], spouse)

YV_DOBA = [
    {"id": "1094079", "name": "ישעיהו שפירא", "relation": "אב", "birth": "1880, קופיל", "death": "נרצח ברוביז׳ביץ׳, 1942", "personId": "yeshayahu", "url": "https://collections.yadvashem.org/he/names/1094079"},
    {"id": "932155", "name": "בלהה שפירא לבית שלוסברג", "relation": "אם חורגת", "birth": "1890, נליבוקי", "death": "נרצחה ברוביז׳ביץ׳, 1942", "personId": "bella", "url": "https://collections.yadvashem.org/he/names/932155"},
    {"id": "827612", "name": "שולמית סולובייצ׳יק לבית שפירא", "relation": "אחות", "birth": "1907, רוביז׳ביץ׳", "death": "נרצחה ברוביז׳ביץ׳/דבורץ, 1942", "personId": "shulamit", "url": "https://collections.yadvashem.org/he/names/827612"},
    {"id": "384297", "name": "הנדה סגלוביץ לבית שפירא", "relation": "אחות", "birth": "1911, רוביז׳ביץ׳", "death": "נרצחה ברוביז׳ביץ׳, 1942", "personId": "hinda-sagalovich", "url": "https://collections.yadvashem.org/he/names/384297"},
    {"id": "1677959", "name": "מלכה שפירא", "relation": "אחות", "birth": "1913, רוביז׳ביץ׳", "death": "נרצחה בדבורץ, 1942", "personId": "malka-shapira", "url": "https://collections.yadvashem.org/he/names/1677959"},
    {"id": "464290", "name": "צבי אריה שפירא", "relation": "אח למחצה", "birth": "1920, דולין/סטולין", "death": "נרצח בלטביה, 1942", "personId": "tzvi-aryeh", "url": "https://collections.yadvashem.org/he/names/464290"},
    {"id": "13769491", "name": "יוסף יצחק שפירא", "relation": "אח למחצה", "birth": "בן 18 במותו", "death": "נרצח ברוביז׳ביץ׳", "personId": "yosef-yitzhak", "url": "https://collections.yadvashem.org/he/names/13769491"},
    {"id": "13731619", "name": "חנה שפירא", "relation": "אחות למחצה", "birth": "בת 17 במותה", "death": "נרצחה ברוביז׳ביץ׳", "personId": "chana-shapira", "url": "https://collections.yadvashem.org/he/names/13731619"},
    {"id": "1364615", "name": "הנדה (הינדה) שלוסברג", "relation": "אחות חורגת (רשומה כאחות)", "birth": "1913, רוביז׳ביץ׳", "death": "נרצחה בדבורץ", "personId": "hinda-schlossberg", "url": "https://collections.yadvashem.org/he/names/1364615"},
    {"id": "819004", "name": "יהודה ארי סגלוביץ", "relation": "גיס", "birth": "1907, רוביז׳ביץ׳", "death": "נרצח בדבורץ, 1942", "personId": "yehuda-aryeh", "url": "https://collections.yadvashem.org/he/names/819004"},
    {"id": "8900276", "name": "זלדה הני סגלוביץ", "relation": "אחיינית", "birth": "בת 3 במותה", "death": "נרצחה", "personId": "zelda-heni", "url": "https://collections.yadvashem.org/he/names/8900276"},
    {"id": "8900277", "name": "בנימין סגלוביץ", "relation": "אחיין", "birth": "בן שנה במותו", "death": "נרצח", "personId": "binyamin-child", "url": "https://collections.yadvashem.org/he/names/8900277"},
    {"id": "851840", "name": "מלכה סולובייצ׳יק לבית שלוסברג", "relation": "אחות בלהה", "birth": "1870, נליבוקי", "death": "נרצחה ברוביז׳ביץ׳, 1942", "personId": "malka-soloveitchik", "url": "https://collections.yadvashem.org/he/names/851840"},
    {"id": "1522014", "name": "אברהם סולובייצ׳יק", "relation": "בעלה של מלכה שלוסברג", "birth": "1868, נליבוקי", "death": "נרצח ברוביז׳ביץ׳, 1942", "personId": "avraham-soloveitchik", "url": "https://collections.yadvashem.org/he/names/1522014"},
    {"id": "14865917", "name": "דוד סולובייצ׳יק", "relation": "גיס (בעל שולמית)", "birth": "1902, נליבוקי", "death": "הי״ד", "personId": "david-soloveitchik", "url": "https://collections.yadvashem.org/he/names/14865917"},
    {"id": "13744442", "name": "הניו זלדה (העניה) סולובייצ׳יק", "relation": "אחיינית", "birth": "בת 10 במותה", "death": "נרצחה", "personId": "heniu-zelda", "url": "https://collections.yadvashem.org/he/names/13744442"},
    {"id": "14313637", "name": "אריו סולובייצ׳יק", "relation": "אחיין", "birth": "בן 8 במותו", "death": "נרצח", "personId": "aryu", "url": "https://collections.yadvashem.org/he/names/14313637"},
    {"id": "13739599", "name": "סימה סולובייצ׳יק", "relation": "אחיינית", "birth": "בת 6 במותה", "death": "נרצחה", "personId": "sima-soloveitchik", "url": "https://collections.yadvashem.org/he/names/13739599"},
    {"id": "13732331", "name": "רבקה סולובייצ׳יק", "relation": "אחיינית", "birth": "בת 2 במותה", "death": "נרצחה", "personId": "rivka-soloveitchik", "url": "https://collections.yadvashem.org/he/names/13732331"},
]

YV_BIRNBAUM = [
    {"id": "1672258", "name": "שולמית סולובייצ׳יק לבית שפירא", "personId": "shulamit", "url": "https://collections.yadvashem.org/he/names/1672258"},
    {"id": "3571449", "name": "מלכה סולובייצ׳יק לבית שלוסברג", "personId": "malka-soloveitchik", "url": "https://collections.yadvashem.org/he/names/3571449"},
    {"id": "401121", "name": "אברהם סולובייצ׳יק", "personId": "avraham-soloveitchik", "url": "https://collections.yadvashem.org/he/names/401121"},
    {"id": "682570", "name": "דוד סולובייצ׳יק", "personId": "david-soloveitchik", "url": "https://collections.yadvashem.org/he/names/682570"},
    {"id": "8659747", "name": "הניו זלדה (העניה) סולובייצ׳יק", "personId": "heniu-zelda", "url": "https://collections.yadvashem.org/he/names/8659747"},
    {"id": "898441", "name": "מוסיה ברמן לבית סולובייצ׳יק", "personId": "musia-berman", "url": "https://collections.yadvashem.org/he/names/898441", "note": "אחותו של דוד סולובייצ׳יק; נרצחה בדבורץ"},
]

YIZKOR = [
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "סולובייצ׳יק", "name": "אברהם", "id": "5059862"},
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "סולובייצ׳יק", "name": "מלכה", "id": "5059863"},
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "סולובייצ׳יק", "name": "דוד יצחק", "id": "5059864"},
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "סולובייצ׳יק", "name": "לייב מאשע", "id": "5059865"},
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "ברמן", "name": "אליעזר", "id": "5059800"},
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "ברמן", "name": "מושע", "id": "5059801"},
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "ברמן", "name": "סימה", "id": "5059802"},
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "ברמן", "name": "רבקה", "id": "5059803"},
    {"book": "עיירתנו נליבוק, חייה וחורבנה (1967)", "group": "שלוסברג", "name": "רשימה נרחבת", "id": "5059939–5059961"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת ישעיהו שפירא", "name": "ישעיהו", "id": "5954578"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת ישעיהו שפירא", "name": "ביילע", "id": "5954579"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת ישעיהו שפירא", "name": "מלכה", "id": "5954580"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת ישעיהו שפירא", "name": "חנה", "id": "5954581"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת ישעיהו שפירא", "name": "יצחק יוסף", "id": "5954582"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת שוליע סולובייצ׳יק", "name": "שוליע", "id": "5954678"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת שוליע סולובייצ׳יק", "name": "העניע", "id": "5954679"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת שוליע סולובייצ׳יק", "name": "אריה", "id": "5954680"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "קבוצת שוליע סולובייצ׳יק", "name": "סימע", "id": "5954681"},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "סמוך אליהם (קצה חוט)", "name": "הירשל לייב", "id": "5954674", "lead": True},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "סמוך אליהם (קצה חוט)", "name": "הינדע שאפירא אסנעס", "id": "5954675", "lead": True},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "סמוך אליהם (קצה חוט)", "name": "העניע", "id": "5954676", "lead": True},
    {"book": "ספר רוביז׳ביץ׳, דרבנה והסביבה (1968)", "group": "סמוך אליהם (קצה חוט)", "name": "בנימין", "id": "5954677", "lead": True},
]

for row in YIZKOR:
    if "–" in row["id"] or "-" in row["id"]:
        row["url"] = "https://collections.yadvashem.org/he/names"
    else:
        row["url"] = f"https://collections.yadvashem.org/he/names/{row['id']}"

DATA = {
    "meta": {
        "title": "משפחת סגל — עץ שורשים וארכיון",
        "rootId": "rachel",
        "locale": "he",
        "updated": "2026-12-30",
        "sourceNote": "כל הפרטים באתר מבוססים על מקורות מאומתים שנאספו לארכיון המשפחתי. השערות פתוחות מסומנות במדור קצוות החוט.",
        "repo": "shmuelse/family-roots-archive",
        "dataPath": "public/data/family-tree.json",
    },
    "branches": [
        {"id": "ben-aryeh", "label": "בן-אריה / פרוסטקוב", "color": "#2c3d55"},
        {"id": "shapira", "label": "שפירא", "color": "#7a3e3e"},
        {"id": "schlossberg", "label": "שלוסברג", "color": "#4d5c3d"},
        {"id": "soloveitchik", "label": "סולובייצ׳יק", "color": "#2f5d62"},
        {"id": "sagalovich", "label": "סגלוביץ", "color": "#5c4566"},
        {"id": "berman", "label": "ברמן", "color": "#7a5a32"},
        {"id": "azimov", "label": "אזימוב", "color": "#3d4f6f"},
        {"id": "pevzner", "label": "פבזנר / ריבקין", "color": "#4a3f6b"},
    ],
    "people": PEOPLE,
    "relationships": RELS,
    "yadVashem": {
        "submitter": {
            "name": "דובה בן-אריה לבית שפירא",
            "date": "13 ביוני 1956",
            "address": "רחוב רבי עקיבא 112, בני ברק",
            "spellings": ["דובה בן אריו", "דובה בן אריה", "דובה בן ארי", "דובה בן אריי"],
            "clusterUrl": "https://collections.yadvashem.org/he/names/16989611",
            "recordCount": 19,
        },
        "dobaRecords": YV_DOBA,
        "birnbaumRecords": YV_BIRNBAUM,
        "yizkor": YIZKOR,
        "testimonyScan": {
            "src": "images/pot1094079.jpg",
            "caption": "דף העד המקורי בכתב ידה של דובה בן-אריה, 13.6.1956, על ישעיהו שפירא",
            "url": "https://collections.yadvashem.org/he/names/1094079",
        },
    },
    "archive": {
        "graves": [
            {
                "personId": "rachel",
                "name": "רחל סגל (לבית בן-אריה / פרוסטקוב)",
                "place": "הר המנוחות, ירושלים",
                "details": "חברה קדישא ראשית כללית, גוש פרושים 31 / לא, חלקה 1, שורה 7, מקום 5 — לצד אמה הרבנית דובה",
                "death": "י׳ בסיון תשנ״ח (4 ביוני 1998)",
                "url": "https://gravez.me/deceased/1457B5DA-367E-4BCE-9C5D-6B7739D9130F",
                "image": RACHEL_GRAVESTONE,
            },
            {
                "personId": "doba",
                "name": "הרבנית דובה בן-אריה לבית שפירא",
                "place": "הר המנוחות, ירושלים",
                "details": "גוש פרושים 31, חלקה 1, שורה 7, מקום 4 — לצד בתה רחל",
                "death": "א׳ באלול תשנ״ט (13 באוגוסט 1999)",
                "url": "https://gravez.me/deceased/CA1A4D35-2D23-4E5C-8C46-81AA308C7568",
                "image": DOBA_GRAVESTONE,
            },
            {
                "personId": "tzvi-meir",
                "name": "הרב צבי מאיר בן-אריה (פרוסטקוב)",
                "place": "בית העלמין קריית שאול, תל אביב",
                "details": "גוש 5, אזור 3, שורה 14, מקום 16",
                "death": "י״ג בתמוז תשי״ב (6 ביולי 1952)",
                "inscription": "פ״נ\nהרב ר׳ צבי מאיר\nב״ר מנחם מנדל לייב ז״ל\nבן – אריה\n(פרוסטקוב)\nישב באהלה של תורה\nכל ימיו\nביסורים ובסבל\nנפטר י״ג תמוז תשי״ב\nת.נ.צ.ב.ה.",
                "url": "https://gravez.me/deceased/69CE7413-0D2A-4258-BFF9-8C1245F011A8",
                "image": TZVI_MEIR_GRAVESTONE,
            },
            {
                "personId": "rivka",
                "name": "סימא רחל בת ר׳ שלמה זלמן, אשת מנדל סופר פראסטקוב",
                "place": "בית העלמין היהודי בקלימוביץ׳",
                "details": "מצבת גרניט. בקטלוג מצבות קלימוביץ׳ נרשמה אבן 152א: Простакова (Супер), בת שלמה זלמן, 1918. שם הפרטי בקטלוג נקרא שיינא רחל; על האבן קריא סימא רחל בת ר׳ שלמה זלמן.",
                "death": "תשרי; שנת 1918 לפי קטלוג המצבות, והשנה על האבן שחוקה",
                "inscription": "פ״נ\nהאשה היקרה\nסימא רחל בת ר׳ שלמה זלמן\nאשת ... מנדל סופר פראסטקוב\n... תשרי ...\nתנצבה",
                "url": KLIMOVICHI_CEMETERY_URL,
                "urlLabel": "קטלוג מצבות קלימוביץ׳",
                "image": SIMA_GRAVESTONE,
            },
            {
                "personId": "shlomo-prostakov",
                "name": "שלמה זלמן פרוסטקוב",
                "place": LENINGRAD_CEMETERY,
                "details": "חלקה 49A, מקום 73zG. הכיתוב כולל את הפטרונים ЛЕЙБОВИЧ — בן לייב — ואינו שם משפחה.",
                "death": "1968, לנינגרד",
                "inscription": "ПРОСТАКОВ\nШЛЕЙМА-ЗАЛМАН\nЛЕЙБОВИЧ\n1899–1968",
                "url": GRAVLOV_SHLOMO_URL,
                "urlLabel": "Gravlov",
                "image": SHLOMO_GRAVESTONE,
            },
            {
                "personId": "zelda-prostakova",
                "name": "זלדה פרוסטקובה (בת אייזיק) וסימה פרוסטקובה (בת שלמה זלמן וזלדה)",
                "place": LENINGRAD_CEMETERY,
                "details": "מצבת גרניט משותפת, חלקה 49С, מקום w4Q7. על האבן קריא СИМА ШЛЕЙМОВНА; במפתח Gravlov תועתק בטעות Леймовна.",
                "death": "זלדה: 1973, לנינגרד · סימה: 1989, לנינגרד",
                "inscription": "ПРОСТАКОВЫ\nЗЕЛЬДА АЙЗИКОВНА 1906–1973\nСИМА ШЛЕЙМОВНА 1931–1989",
                "url": GRAVLOV_ZELDA_URL,
                "urlLabel": "Gravlov",
                "image": ZELDA_SIMA_GRAVESTONE,
            },
            {
                "personId": "sima-prostakova",
                "name": "סימה פרוסטקובה (בת שלמה זלמן וזלדה)",
                "place": LENINGRAD_CEMETERY,
                "details": "נטמנה עם אמה זלדה במצבת הגרניט המשותפת, חלקה 49С, מקום w4Q7. על האבן: СИМА ШЛЕЙМОВНА 1931–1989.",
                "death": "1989, לנינגרד",
                "inscription": "ПРОСТАКОВЫ\nЗЕЛЬДА АЙЗИКОВНА 1906–1973\nСИМА ШЛЕЙМОВНА 1931–1989",
                "url": GRAVLOV_SIMA_URL,
                "urlLabel": "Gravlov",
                "image": ZELDA_SIMA_GRAVESTONE,
            },
            {
                "personId": "chaya-sara-azimov",
                "name": "חיה שרה אזימוב (בת ר׳ צבי)",
                "place": "בית העלמין היהודי בקלימוביץ׳",
                "details": "מצבה מס׳ 134 בסקר בית העלמין בקלימוביץ׳ 2021. על כרטיס קנה המידה בתצלום: KLIMOVICHI-21 / 134. על האבן: חי׳ שרה בת ר׳ צבי. קטלוג הסקר מתרגם את השורה השחוקה: покоя и отдыха не видела — ומאשר את ההשלמה [מנוחה] לא ראתה.",
                "death": "ט״ו באדר ב׳ תרפ״ט (27 במרץ 1929), קלימוביץ׳",
                "inscription": CHAYA_SARA_INSCRIPTION,
                "url": CHAYA_SARA_GRAVE_DRIVE_URL,
                "urlLabel": "תמונת מצבה 134 ב־Google Drive",
                "links": [
                    {"label": "תמונת מצבה 134 ב־Google Drive", "url": CHAYA_SARA_GRAVE_DRIVE_URL},
                    {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
                ],
                "image": CHAYA_SARA_GRAVESTONE,
            },
            {
                "personId": "moshe-nissan-azimov",
                "name": "משה ניסן אזימוב (ב״ר זלמן)",
                "place": "בית העלמין היהודי בקלימוביץ׳, מצבה כפולה מס׳ 244",
                "details": "מצבה כפולה מס׳ 244 בסקר בית העלמין בקלימוביץ׳ 2021 — מצבת אב ובן משותפת. החצי הימני: משה ניסן ב״ר זלמן, נפטר בכסלו תרפ״ד (1923). החצי השמאלי: ר׳ צבי הירש ב״ר משה, נפטר בתרע״ח (1918); הכיתוב שחוק בחלקו, ובקטלוג: Цви Гирш | Моше | 1918. לפי התשורה עמ׳ 24–25 זה בנם ר׳ צבי הירש אזימוב, ״הירשל קלימוביצ׳ער״.",
                "death": "כסלו תרפ״ד (1923), קלימוביץ׳",
                "inscription": MOSHE_NISSAN_INSCRIPTION + "\n\n" + MOSHE_NISSAN_LEFT_INSCRIPTION,
                "url": MOSHE_NISSAN_GRAVE_DRIVE_1_URL,
                "urlLabel": "תמונה 1 ב־Google Drive",
                "links": [
                    {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
                    {"label": "תמונה 1 ב־Google Drive", "url": MOSHE_NISSAN_GRAVE_DRIVE_1_URL},
                    {"label": "תמונה 2 ב־Google Drive", "url": MOSHE_NISSAN_GRAVE_DRIVE_2_URL},
                ],
                "image": MOSHE_NISSAN_GRAVESTONE,
                "images": [MOSHE_NISSAN_GRAVESTONE, MOSHE_NISSAN_GRAVESTONE_2],
            },
            {
                "personId": "tzvi-hirsch-azimov",
                "name": "ר׳ צבי הירש אזימוב (הירשל קלימוביצ׳ער)",
                "place": "בית העלמין היהודי בקלימוביץ׳, מצבה כפולה מס׳ 244, החצי השמאלי",
                "details": "החצי השמאלי של מצבת האב והבן המשותפת עם משה ניסן ב״ר זלמן. על האבן: ר׳ צבי הירש ב״ר משה, תרע״ח. התשורה עמ׳ 24–25 מתעדת את פטירתו בשחפת בכ״ח מנחם אב תרע״ח, בן 33.",
                "death": "כ״ח מנחם אב תרע״ח (1918), קלימוביץ׳",
                "inscription": MOSHE_NISSAN_LEFT_INSCRIPTION,
                "url": MOSHE_NISSAN_GRAVE_DRIVE_1_URL,
                "urlLabel": "תמונה 1 ב־Google Drive",
                "links": [
                    {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
                    {"label": "תמונה 1 ב־Google Drive", "url": MOSHE_NISSAN_GRAVE_DRIVE_1_URL},
                    {"label": "תשורה — עמ׳ 25", "url": BOOKLET_PDF_URL + "#page=25"},
                ],
                "image": MOSHE_NISSAN_GRAVESTONE,
                "images": [MOSHE_NISSAN_GRAVESTONE, MOSHE_NISSAN_GRAVESTONE_2],
            },
            {
                "personId": "yehoshua-zelig-rivkin",
                "name": "ר׳ יהושע זעליג הכהן ריבקין",
                "place": "בית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 325",
                "details": "מצבה מס׳ 325 בסקר 2021. על האבן: יהושע זעליג ב״ר שמעון הכהן. שם המשפחה ריבקין אומת בתשורה עמ׳ 32–33. בעלה של שיינא באשא בת ר׳ מרדכי ומאשא מאלה פבזנר.",
                "death": "תרפ״ט, קלימוביץ׳",
                "inscription": RIVKIN_325_INSCRIPTION,
                "url": RIVKIN_325_DRIVE_URL,
                "urlLabel": "תצלום מצבה 325 ב־Google Drive",
                "links": [
                    {"label": "תצלום מצבה 325 ב־Google Drive", "url": RIVKIN_325_DRIVE_URL},
                    {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
                    {"label": "תשורה — עמ׳ 33", "url": BOOKLET_PDF_URL + "#page=33"},
                ],
                "image": RIVKIN_325_GRAVESTONE,
            },
        ],
        "tidhar": {
            "title": "ארכיון דוד תדהר — הספרייה הלאומית",
            "shelfmark": "ARC. 4* 1489 03 6886",
            "record": "997014373140905171",
            "barcode": "NLI1378678",
            "url": "https://www.nli.org.il/he/archives/NNL_ARCHIVE_AL997014373140905171",
            "note": "ב־24.12.2026 התקבל מהספרייה הלאומית תצלום הדיוקן הרשמי של הרב צבי מאיר בן-אריה (פרוסטקוב), יחד עם סריקות נקיות של מעטפת התצלום ושל תיק הארכיון. קטלוג הספרייה הלאומית עדיין רושם בטעות את שנת הפטירה 1942 במקום 1952; התיקון הועבר לצוות הקטלוג (פנייה 00293045).",
            "credit": "מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית",
            "transcription": "הרב צבי מאיר בן-אריה נ\"י (פרוסטקוב) (ב\"ר מנדיל ליב שי', קלימביץ פלך מוהליב, רוסיא). למד בישיבות מיר, סלובודקא וחברון.",
            "pencilNote": "היכל התלמוד, ת\"א",
            "images": [
                {
                    "src": "images/tzvi-meir-portrait-nli.jpg",
                    "caption": "תצלום דיוקן רשמי של הרב צבי מאיר בן-אריה (פרוסטקוב) מארכיון דוד תדהר",
                    "credit": "מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית",
                    "transcription": "הרב צבי מאיר בן-אריה נ\"י (פרוסטקוב) (ב\"ר מנדיל ליב שי', קלימביץ פלך מוהליב, רוסיא). למד בישיבות מיר, סלובודקא וחברון.",
                    "pencilNote": "היכל התלמוד, ת\"א",
                },
                {
                    "src": "images/tidhar-envelope-nli.jpg",
                    "caption": "מעטפת התצלום: ״בן-אריה, הרב צבי מאיר (פרוסטקוב)״ ו״תמונה״",
                    "credit": "מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית",
                },
                {
                    "src": "images/tidhar-folder-nli.jpg",
                    "caption": "תיק ארכיון דוד תדהר בספרייה הלאומית, ARC. 4* 1489 03 6886, ברקוד NLI1378678",
                    "credit": "מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית",
                },
            ],
        },
        "haaretz": {
            "title": "הארץ, 7 ביולי 1938",
            "summary": "דיווח על שיעור תלמוד שמסר הרב צבי מאיר בן-אריה בהיכל התלמוד, רחוב יהודה הלוי 13, תל אביב.",
            "url": "https://www.nli.org.il/he/newspapers/?a=d&d=haretz19380707-01.2.64",
        },
        "duma": {
            "title": "רשימות הבוחרים לדומה — קלימוביץ׳ וחוטימסק, 1906–1907",
            "credit": DUMA_CREDIT,
            "note": "סריקות מקוריות מרשימות הבוחרים לדומה של האימפריה הרוסית, שפורסמו במוהילבסקיה גוברנסקיה ודומוסטי. רשימות 1906 ו־1907 של קלימוביץ׳ מזהות את מנחם מענדל לייב כבן יסל ומוכיחות את שם המשפחה Простакъ. הסריקה החדשה של 1906 מציגה את עמ׳ 18 ושורה 924; הסריקה הקודמת בארכיון היא מעמ׳ 13. רשימת 1907 של מחוז קלימוביץ׳ מתעדת את בני משפחת ריבקין בחוטימסק.",
            "images": [
                {
                    **DUMA_1906_IMAGE,
                    "title": "קלימוביץ׳ 1906 — Простакъ Мендель Еселевичъ",
                    "date": "1906",
                    "description": "מוהילבסקיה גוברנסקיה ודומוסטי, גיליון 90, 18 בנובמבר 1906, עמ׳ 13, שורה 924. מנחם מענדל בן יסל נרשם כבעל בית בקלימוביץ׳, בשם המשפחה Простакъ.",
                    "url": DUMA_1906_URL,
                },
                DUMA_1906_NEW_IMAGE,
                {
                    **DUMA_1907_IMAGE,
                    "title": "קלימוביץ׳ 1907 — Проставъ Мендель Еселевичъ",
                    "date": "1907",
                    "description": "רשימת הבוחרים לדומה של קלימוביץ׳, 1907, עמ׳ 14, שורה 633. נרשם יהודי, שווי נכס 50 רובל, קלימוביץ׳. הכתיב Проставъ הוא טעות דפוס של Простакъ; הפטרונים Еселевичъ חוזר ומאשר את שם האב יסל.",
                    "url": DUMA_1907_URL,
                },
                {
                    **DUMA_KHOTIMSK_IMAGE,
                    "title": "חוטימסק 1907 — בני משפחת ריבקין",
                    "date": "1907",
                    "description": "רשימת הבוחרים לדומה של מחוז קלימוביץ׳, 1907, עמ׳ 15. בחוטימסק נרשמו Рывкинъ Нахманъ Неуховъ (שורה 712), Рывкинъ Моисей Нахмановъ (שורה 713) ו־Рывкинъ Мееръ-Носонъ Ицковъ (שורה 722).",
                    "url": DUMA_1907_URL,
                },
            ],
        },
        "soferPortrait": {
            "title": "מנחם מענדל לייב סופר פרוסטקוב",
            "note": "תצלום ארכיוני מקורי של מנחם מענדל לייב סופר פרוסטקוב מקלימוביץ׳, אביו של הרב צבי מאיר בן-אריה (פרוסטקוב). הוא יושב אל שולחנו וכותב סת״ם. במשפחה נודע כסופר סת״ם, ובשמו הרשמי ברשימות הדומה של 1906–1907: Простакъ Мендель Еселевичъ.",
            "credit": FAMILY_PHOTO_CREDIT,
            "personId": "menachem-mendel",
            "images": [SOFER_PORTRAIT_IMAGE],
        },
        "palestineGazette": {
            "title": "העתון הרשמי — שינוי השם, 30 באפריל 1936, עמ׳ 512",
            "note": "סריקה רשמית של The Palestine Gazette מ־30 באפריל 1936, עמ׳ 512. בשורת שינוי השם נרשם השם הישן Prostakow Girsas והשם החדש Benarje Zwi Meir, בנתינות Palestinian ובכתובת Jerusalem. Girsas הוא הכתיב הליטאי לשם הירש / צבי, מתקופת לימודיו בישיבת סלבודקה בליטא. השם בן-אריה נבחר על שם אביו מנחם מנדל לייב — לייב הוא אריה.",
            "credit": GAZETTE_CREDIT,
            "transcription": "Old Name: Prostakow | Girsas\nNew Name: Benarje | Zwi Meir\nNationality: Palestinian\nAddress: Jerusalem",
            "url": GAZETTE_URL,
            "personId": "tzvi-meir",
            "images": [GAZETTE_IMAGE],
        },
        "rivkinWedding": {
            "title": "חתונה בכפר חב״ד — הכל התחיל משתי התמונות האלה",
            "note": "שתי תמונות היסטוריות מחתונה בכפר חב״ד פתחו את החקירה הגנאלוגית על הקשר ריבקין–בן-אריה. ב־28.12.2026 זוהתה התמונה הצבעונית כחתונת מרדכי (מוטקה) ציבין. סבתא דובה וסבתא רחל עומדות בה בתמונת המשפחה המרכזית, לצד שיינה ריבקין לבית אזימוב, משפחת ציבין, ופסיה ורישא וולובסקי — עדות חזותית לקשר משפחתי פעיל ורב־דורי. באותו יום זוהתה גם התמונה בשחור־לבן: במרכז עומד ר' שלמה מנחם מענדל אזימוב מלוד, אחיה של שיינא; לימינו (משמאל בתמונה) אחותו שיינא ריבקין לבית אזימוב; בשורה התחתונה מימין לשמאל סבתא דובה בן-אריה, סבתא רחל סגל, ובשמאל למטה דודה זלדה (זיווה) בזיהוי משוער. האישה העומדת מימין למעלה טרם זוהתה. לפי עדותה של זלדה (זיווה), תבדלח״א, בנות בן-אריה היו סועדות חינם במסעדת ״ישורון״ של זושא ריבקין בתל אביב, בתור בנות דודות.",
            "credit": FAMILY_PHOTO_CREDIT,
            "images": [WEDDING_1_IMAGE, WEDDING_2_IMAGE],
        },
        "primaryRecords": [
            {
                "id": "revision-lists",
                "title": "רשימות הרביזיה של שומיאץ׳ — 1851 ו־1858",
                "note": "סריקת תוצאות JewishGen מרשימות הרביזיה של שומיאץ׳, נפת קלימוביץ׳, פלך מוהילב. ב־2 באפריל 1851, NHAB Minsk 2151/1/113 עמ׳ 411ב–412, נרשם משק הבית של מאיר בן יוסל פרוסטק. ב־29 במאי 1858, NHAB Minsk 2151/1/114 עמ׳ 424ב–425, נרשם הבן יוסל, שהושמט ב־1851, בן 28. מכאן עולים שני דורות: יוסל הראשון, בערך 1790, ומאיר, בערך 1814. עיירת שומיאץ׳ תואמת את עיירת סימא רחל ברישום הנישואין של 1893, והשם מאיר עובר אל הרב צבי מאיר.",
                "credit": JEWISHGEN_REVISION_CREDIT,
                "transcription": REVISION_IMAGE["transcription"],
                "url": JEWISHGEN_REVISION_URL,
                "urlLabel": "JewishGen — רשימות רביזיה של בלארוס",
                "personId": "meir-prostak",
                "images": [REVISION_IMAGE],
            },
            {
                "id": "marriage-1893",
                "title": "רישום נישואין — קלימוביץ׳, 26 בפברואר 1893",
                "note": "רישום JewishGen מתוך NHAB 2406/1/61, ספר נישואי החברה היהודית בקלימוביץ׳ לשנת 1893, מספר 5. החתן לייב פרוסטק בן יסאל, בן 25, גרוש. הכלה סימה רוכליה בת שלמה זלמן, בת 22, משומיאץ׳.",
                "credit": JEWISHGEN_MARRIAGE_CREDIT,
                "transcription": MARRIAGE_IMAGE["transcription"],
                "url": JEWISHGEN_MARRIAGE_URL,
                "urlLabel": "JewishGen — נישואין וגירושין בבלארוס",
                "personId": "menachem-mendel",
                "images": [MARRIAGE_IMAGE],
            },
            {
                "id": "cza-96403",
                "title": "תיק 96403 — המדור לחיפוש קרובים, הארכיון הציוני המרכזי",
                "note": "חמש סריקות מתיק 96403. ב־9.6.1947 חיפש יצחק ריפקין ממחנה פוך־אובראלם ליד זלצבורג את בן דודו הירש מאיר פרוסטקוב. אחרי 28.12.2026 הוא תואם קרוב מאוד ליצחק, בן זוסמן ופריידא (אזימוב) ריבקין; הזיהוי הסופי ושם האם Sejne בטופס עדיין טעונים בדיקה. ב־16.3.1966 כתב רפאל ורדי מכפר ויתקין בשם שלמה פרוסטקוב מלנינגרד, שחיפש את אחיו צבי מאיר. ב־26.3.1966 השיבה דובה בן־אריה בכתב ידה. ב־31.3.1966 השיב המדור לדובה. ב־15.5.1966 ביקשה שיפמן בן־אריה העתק.",
                "credit": CZA_CREDIT,
                "url": CZA_SEARCH_URL,
                "urlLabel": "הארכיון הציוני המרכזי — המדור לחיפוש קרובים",
                "personId": "tzvi-meir",
                "images": [
                    RIFKIN_1947_IMAGE,
                    VARDI_1966_IMAGE,
                    DOBA_1966_IMAGE,
                    AGENCY_1966_IMAGE,
                    SHIFMAN_1966_IMAGE,
                ],
            },
            {
                "id": "leningrad-prostakov-graves",
                "title": "מצבות ענף לנינגרד — שלמה זלמן, זלדה וסימה פרוסטקוב",
                "note": "שני תצלומי מצבה מבית העלמין קורבנות 9 בינואר בסנט פטרסבורג, כפי שפורסמו ב־Gravlov. מצבת שלמה זלמן מאשרת את השם המלא, את השנים 1899–1968, ואת הפטרונים ЛЕЙБОВИЧ — בן לייב — שאינו שם משפחה. מצבת הגרניט המשותפת מאשרת את זלדה בת אייזיק, 1906–1973, ואת בתה סימה בת שלמה, 1931–1989. על האבן קריא ШЛЕЙМОВНА; במפתח Gravlov תועתק בטעות Леймовна.",
                "credit": GRAVLOV_CREDIT,
                "transcription": "ПРОСТАКОВ / ШЛЕЙМА-ЗАЛМАН / ЛЕЙБОВИЧ / 1899–1968\nПРОСТАКОВЫ / ЗЕЛЬДА АЙЗИКОВНА 1906–1973 / СИМА ШЛЕЙМОВНА 1931–1989",
                "url": GRAVLOV_SHLOMO_URL,
                "urlLabel": "Gravlov — שלמה זלמן פרוסטקוב",
                "personId": "shlomo-prostakov",
                "images": [SHLOMO_GRAVESTONE, ZELDA_SIMA_GRAVESTONE],
            },
            {
                "id": "leningrad-evacuation-1942",
                "title": "רשימות הפינוי לאוסה — יד ושם, 1942",
                "note": "שתי רשומות מרשימת התושבים שפונו לאוסה שבמחוז פרם (מולוטוב), שהוכנה ב־1942. זלדה פרוסטקובה בת אייזיק, ילידת 1906, מגיהה מלנינגרד, רשומה 9993211. בתה סימה, ילידת 1931, תלמידה, נרשמה כבת Solomon ו־Zelda, רשומה 9993230. הרשימות מחברות את ענף לנינגרד אל שלמה זלמן פרוסטקוב, שחיפש ב־1966 את אחיו צבי מאיר.",
                "credit": YADVASHEM_EVAC_CREDIT,
                "url": YV_ZELDA_URL,
                "urlLabel": "יד ושם — זלדה פרוסטקובה, רשומה 9993211",
                "personId": "zelda-prostakova",
                "images": [YV_ZELDA_EVAC_IMAGE, YV_SIMA_EVAC_IMAGE],
            },
            {
                "id": "klimovichi-booklet-2023",
                "title": "תשורה ״מיר זיינען פון קלימוביץ׳״ — קמינצקי, 2023",
                "note": "סריקות מעמודי התשורה ״מיר זיינען פון קלימוביץ׳״, תשורה מנישואי ראובן ואסתר הדסה קמינצקי (2023). עמ׳ 17 מתעד את ר׳ ברוך צדוק פבזנר ורישא ואת חמש בנותיהם, ובהן חיה שרה אשת ר׳ משה ניסן אזימוב; הערה 15 מתעדת את נישואיה הקודמים של רישא ואת בנה יהודה לייב קזחקוב מחוטימסק. עמ׳ 24–25 מתעדים את ר׳ צבי הירש אזימוב, ״הירשל קלימוביצ׳ער״. עמ׳ 32–33 מתעדים את ר׳ יהושע זעליג הכהן ריבקין ואת שיינא באשא. עמ׳ 45 מתעד את נישואי ר׳ חיים הלל אזימוב. התשורה אומרת שחיה שרה היא בת ברוך צדוק; מצבה 134 אומרת בת ר׳ צבי. השערת העבודה: ברוך צדוק היה אב חורג.",
                "credit": BOOKLET_CREDIT,
                "url": BOOKLET_PDF_URL,
                "urlLabel": "התשורה המלאה (PDF)",
                "personId": "tzvi-hirsch-azimov",
                "images": [
                    BOOKLET_P17_IMAGE,
                    BOOKLET_P24_IMAGE,
                    BOOKLET_P25_IMAGE,
                    BOOKLET_P32_IMAGE,
                    BOOKLET_P33_IMAGE,
                    BOOKLET_P45_IMAGE,
                ],
            },
        ],
    },
    "researchLeads": [
        {
            "id": "methodology",
            "title": "איך הגענו למסקנות",
            "badge": "שרשרת הסקה ארכיונית",
            "body": "המסקנות באתר נשענות על שרשרת של מקורות ראשוניים, ולא על השערות משפחתיות בלבד. כל שלב מוסיף פרט שניתן לבדוק מול הסריקה או מול הרישום. הקפיצה של שני דורות בבית פרוסטק נשענת על רשימות הרביזיה של שומיאץ׳ מ־1851 ומ־1858.",
            "points": [
                "רשימות הבוחרים לדומה של קלימוביץ׳ מ־1906 ומ־1907 מציגות את הבן כ־Еселевичъ ואת שם המשפחה כ־Простакъ. מכאן עולה שם האב יסל (יוסף) פרוסטק, ושם המשפחה הרשמי פרוסטק. הכתיב Проставъ ב־1907 הוא טעות דפוס של Простакъ. הצורה פרוסטקוב, המופיעה במצבה ובכיתוב תדהר, התפתחה משם זה.",
                "רשימת הרביזיה של שומיאץ׳ מ־29 במאי 1858 מזהה את יוסל עצמו: Yesel' בן Meer, בן 28, שהושמט ברשימת 2 באפריל 1851. מאיר בן יוסל היה ראש משק הבית, בן 37 ב־1851 ובן 44 ב־1858. אביו של מאיר נרשם Yosel' — יוסל פרוסטק הראשון, בערך 1790.",
                "החיבור לשאר העץ: סימא רחל נרשמה ב־1893 כבת שומיאץ׳, אותה עיירה של משק בית פרוסטק. השם מאיר עובר ממאיר בן יוסל אל הרב צבי מאיר בן-אריה.",
                "רשימת הדומה של מחוז קלימוביץ׳ מ־1907, חוטימסק, מתעדת את Рывкинъ Нахманъ Неуховъ, את בנו Рывкинъ Моисей Нахмановъ, ואת Рывкинъ Мееръ-Носонъ Ицковъ. אלה עוגנים ראשוניים לענף ריבקין בחוטימסק.",
                "כרטיס ״ספר החסידים״ בכתב ידו של מאיר ריבקין, כרטיסייה מספר 20087, יחד עם בית משיח גיליון 473, מזהים את אם מאיר כרישא רחל, אשת נחמן יהושע ריבקין.",
                "עץ המשפחה של סנטרופה, הקובץ RURivkina_tree_final.doc, עמודים 1, 12 ו־18, שחובר לפי צאצאית רחל ריבקינה מסנט פטרבורג, מתעד שרישא רחל ריבקין נפטרה ב־1920 בחוטימסק. ההנחה המוקדמת על השנים 1909 עד 1910 התייחסה לסושה סלוצקר, שנפטרה ב־1909, ולא לרישא רחל.",
                "נחמן יהושע ריבקין נרשם בדומה כ־Рывкинъ Нахманъ Неуховъ. הוא יליד מסטיסלב ונפטר בגומל ב־1933. שבעת ילדיו ושל רישא רחל מפורטים בכרטיס נפרד במדור זה.",
                "סימא רחל רשומה כבת שלמה זלמן. לכן ההשערה שהיא הייתה אחותו של נחמן יהושע ריבקין נשללת. שם הנעורים של רישא רחל טרם אומת במסמך ארכיוני ראשוני. אחרי 28.12.2026 ההשערה שרישא רחל הייתה הקשר לבית פרוסטק אינה עוד הכיוון המוביל. הכיוון המוביל הוא הקשר מצד משפחת משה ניסן וחיה שרה אזימוב מקלימוביץ׳.",
                "העתון הרשמי של ממשלת פלשתינה מ־30 באפריל 1936, עמ׳ 512, מתעד את שינוי השם של הרב צבי מאיר: משם הישן Prostakow Girsas לשם החדש Benarje Zwi Meir, בנתינות פלסטינית ובכתובת ירושלים. Girsas הוא הכתיב הליטאי להירש / צבי מתקופת סלבודקה; בן-אריה נבחר על שם האב מנחם מנדל לייב.",
                "רישום הנישואין של קלימוביץ׳ מ־26.2.1893 מאשר את לייב בן יסאל ואת סימה רוכליה בת שלמה זלמן משומיאץ׳. מצבת סימא רחל בקלימוביץ׳ חוזרת על בת ר׳ שלמה זלמן ועל אשת מנדל סופר פראסטקוב.",
                "מצבת שלמה זלמן פרוסטקוב בבית העלמין קורבנות 9 בינואר בסנט פטרסבורג מאשרת את השם המלא, את השנים 1899–1968, ואת הפטרונים ЛЕЙБОВИЧ — בן לייב — על שם האב מנחם מנדל לייב. לייבוביץ׳ אינו שם משפחה.",
                "רשימות הפינוי של יד ושם מ־1942 מאשרות את זלדה בת אייזיק, מגיהה מלנינגרד, ואת בתה סימה, תלמידה, בת Solomon ו־Zelda, שפונו לאוסה. מצבת הגרניט המשותפת בסנט פטרסבורג סוגרת את הענף: זלדה 1906–1973 וסימה 1931–1989.",
            ],
            "links": [
                {"label": "Wikimedia Commons — בוחרי קלימוביץ׳ 1906", "url": DUMA_1906_URL},
                {"label": "Wikimedia Commons — בוחרי קלימוביץ׳ 1907", "url": DUMA_1907_URL},
                {"label": "JewishGen — רשימות רביזיה של בלארוס", "url": JEWISHGEN_REVISION_URL},
                {"label": "JewishGen — נישואין וגירושין בבלארוס", "url": JEWISHGEN_MARRIAGE_URL},
            ],
        },
        {
            "id": "prostak-leap",
            "title": "איך הגענו שני דורות אחורה — עד בערך 1790",
            "badge": "מאומת ברשימות רביזיה",
            "body": "עד כה עצר העץ אצל יסל, אביו של מנחם מענדל לייב, ששמו נגזר רק מן הפטרונים ברשימות הדומה. רשימות הרביזיה של שומיאץ׳ סוגרות את הפער: יסל הוא יוסל בן מאיר, ומאיר הוא בן יוסל הראשון. כך מגיע ענף פרוסטק אל סוף המאה ה־18.",
            "points": [
                "2 באפריל 1851, NHAB Minsk 2151/1/113 עמ׳ 411ב–412: מאיר בן יוסל, ראש משק הבית, בן 20 ברביזיה הקודמת ובן 37 ברביזיה זו. אחיו ניסן בן יוסל, בן 18 ו־35. אשת מאיר פריידה, בת 35. בתם שיינא, בת 5. אשת ניסן פסיה בת הירש, בת 34. בנות ניסן: שרה בת 10 וציפה בת 8.",
                "29 במאי 1858, NHAB Minsk 2151/1/114 עמ׳ 424ב–425: מאיר בן 37 ו־44. יוסל בן מאיר נרשם בן, והושמט ברשימה הקודמת, בן 28. ניסן נפטר ב־1855. פריידה בת שכנו, בת 42.",
                "יוסל בן מאיר הוא אביו של מנחם מענדל לייב, לפי הפטרונים Еселевичъ בדומה ולפי רישום הנישואין של 1893: לייב בן יסאל.",
                "שומיאץ׳ היא גם עיירת סימא רחל ברישום 1893. השם מאיר חוזר אצל הרב צבי מאיר.",
                "הסריקה שבארכיון מציגה את משק הבית הזה מתוך 71 התאמות פונטיות לשם PROSTAK בחיפוש JewishGen. יתר הרשומות, ורשימת 1834 של שומיאץ׳ שכבר תורגמה, הם הקצה הבא.",
            ],
            "links": [
                {"label": "JewishGen — רשימות רביזיה של בלארוס", "url": JEWISHGEN_REVISION_URL},
                {"label": "JewishGen — מפקדי שומיאץ׳", "url": "https://www.jewishgen.org/Belarus/misc/BRIsearchForm/BRIpublic.php?TownKind=exact&TownMax=Shumyachi&TypeofrecordKind=exact&TypeofrecordMax=census"},
            ],
        },
        {
            "id": "rivkin",
            "title": "קשר ריבקין – פרוסטקוב",
            "badge": "תפנית 28.12.2026 / הכיוון המוביל מצד אזימוב",
            "body": "הכל התחיל משתי התמונות האלה מחתונה בכפר חב״ד. ב־28.12.2026 זוהתה התמונה הצבעונית כחתונת מרדכי (מוטקה) ציבין: סבתא דובה וסבתא רחל עומדות בתמונת המשפחה המרכזית לצד שיינה ריבקין לבית אזימוב, משפחת ציבין, ופסיה ורישא וולובסקי. באותו יום זוהתה גם התמונה בשחור־לבן: במרכז ר' שלמה מנחם מענדל אזימוב, לימינו אחותו שיינא ריבקין לבית אזימוב, ובשורה התחתונה סבתא דובה, סבתא רחל, ודודה זלדה (זיווה) בזיהוי משוער. מסורת משפחתית, וגם עדותה החיה של זלדה (זיווה), תבדלח״א: סבתא רחל, אחותה זלדה (זיווה) ואמן דובה נחשבו קרובות של משפחת ריבקין בכפר חב״ד, ובנות בן-אריה היו סועדות חינם במסעדת ״ישורון״ של זושא ריבקין בתל אביב, בתור בנות דודות. כעת יש גם מסמך ראשוני: ב־9.6.1947 חיפש יצחק ריפקין (Izchok Rifkin) ממחנה פוך־אובראלם ליד זלצבורג את בן דודו (Kousin) הירש מאיר פרוסטקוב, יליד 1902 בקלימוביץ׳, בן מנדל־לייב, תל אביב, קשר אחרון 1926–1927. באותו כרטיס נרשם גם בן דוד נוסף, Alexander-Siskind Brumin, יליד 1909. שם האם בכרטיס נכתב Sejne — שאלה פתוחה. אחרי עדות פריידא לוין מ־28.12.2026, הקשר אינו מצד הורי יחיאל יוסף ריבקין — נחמן יהושע ורישא רחל ריבקין — אלא מצד משפחת משה ניסן וחיה שרה אזימוב מקלימוביץ׳. ההשערה הישנה של רישא רחל אינה עוד הכיוון המוביל.",
            "points": [
                "פטירה מתוקנת: רישא רחל ריבקין נפטרה ב־1920 בחוטימסק, לפי עץ סנטרופה, הקובץ RURivkina_tree_final.doc, עמודים 1, 12 ו־18. התאריכים 1909 עד 1910 שייכים לסושה סלוצקר, שנפטרה ב־1909.",
                "שם נעורים: חב״דפדיה ו־FamilySearch GDM2-SWS רושמים קרסיק (Karasik). אין עדיין מסמך ארכיוני ראשוני שמאשר שם זה, ולכן הוא נשאר טענה משנית לא מאומתת.",
                "השערה שאינה עוד הכיוון המוביל: רישא רחל הייתה אחותו של מנחם מענדל לייב פרוסטק, בת יסל פרוסטק, או קרובה אחרת מקלימוביץ׳ או מחוטימסק. עדות פריידא לוין מ־28.12.2026 מסיטה את הקשר מצד הורי יחיאל יוסף ריבקין אל משפחת אזימוב מקלימוביץ׳.",
                "השערה שנשללה: סימא רחל (סימא רחל בת שלמה זלמן) הייתה אחותו של נחמן יהושע ריבקין. היא נשללת משום שסימא רחל רשומה כבת שלמה זלמן.",
                "עדות חיה: זלדה (זיווה), תבדלח״א, מספרת שבנות בן-אריה אכלו חינם במסעדת ישורון של זושא ריבקין בתל אביב, בתור בנות דודות. שתי תמונות החתונה בכפר חב״ד שמורות במדור הארכיון.",
                "זיהוי 28.12.2026: התמונה הצבעונית היא חתונת מרדכי (מוטקה) ציבין. סבתא דובה וסבתא רחל עומדות בתמונת המשפחה המרכזית לצד שיינה ריבקין לבית אזימוב, משפחת ציבין, ופסיה ורישא וולובסקי — קשר משפחתי פעיל ורב־דורי.",
                "זיהוי 28.12.2026: בתמונה בשחור־לבן עומד במרכז ר' שלמה מנחם מענדל אזימוב מלוד, אחיה של שיינא. לימינו (משמאל בתמונה) אחותו שיינא ריבקין לבית אזימוב. בשורה התחתונה מימין לשמאל: סבתא דובה בן-אריה, סבתא רחל סגל, ובשמאל למטה דודה זלדה (זיווה) בזיהוי משוער. האישה העומדת מימין למעלה טרם זוהתה.",
                "מאומת מתיק 96403: יצחק ריפקין, מחנה פוך־זלצבורג, 9.6.1947, רשם את הירש מאיר פרוסטקוב כבן דוד, ואת Alexander-Siskind Brumin יליד 1909 כבן דוד נוסף. שם האם Sejne טרם יושב.",
                "כיוון מוביל אחרי 28.12.2026: לזוסמן ופריידא (אזימוב) ריבקין היה בן בשם יצחק, תואם קרוב מאוד ל־Izchok Rifkin מזלצבורג. הזיהוי הסופי ושם האם Sejne בטופס עדיין טעונים בדיקה.",
            ],
            "links": [
                {"label": "יד ושם — רודה לבית פרוסטקובה", "url": "https://collections.yadvashem.org/en/names/13184919"},
                {"label": "FamilySearch — פרופיל GDM2-SWS (לא ממוקר)", "url": "https://www.familysearch.org/tree/person/details/GDM2-SWS"},
                {"label": "חב״דפדיה — יחיאל יוסף ריבקין", "url": "https://chabadpedia.co.il/wiki/יחיאל_יוסף_ריבקין"},
                {"label": "חב״דפדיה — מרדכי ציבין", "url": "https://chabadpedia.co.il/wiki/מרדכי_ציבין"},
            ],
        },
        {
            "id": "tzivin-wedding-photo",
            "title": "התמונה הצבעונית — חתונת מרדכי (מוטקה) ציבין",
            "badge": "זיהוי משפחתי 28.12.2026 / מקורות חב״ד משניים",
            "body": "ב־28.12.2026 זוהו בתמונה הצבעונית מחתונת מרדכי (מוטקה) ציבין בכפר חב״ד: הסבתא שיינה ריבקין לבית אזימוב, מנוחה ציבין, הכלה אשתו של מוטקה, נעמי אריאלי לבית ציבין, סבתא רחל סגל לבית בן-אריה, סבתא דובה בן-אריה, רישא וולובסקי ופסיה וולובסקי. סבתא דובה וסבתא רחל עומדות בתמונת המשפחה המרכזית לצד שיינה ריבקין, משפחת ציבין ופסיה ורישא וולובסקי — קשר משפחתי פעיל ורב־דורי. הזיהוי עצמו הוא עדות משפחתית. הפרטים שלהלן ממקורות חב״ד שפורסמו הם משניים, ואינם מחליפים מסמך ארכיוני ראשוני על קרבת הדם בין בית בן-אריה לבית ריבקין.",
            "points": [
                "שיינה ריבקין לבית אזימוב, לפי חב״דפדיה: אשת יחיאל יוסף ריבקין מחוטימסק, בן נחמן יהושע ורישא רחל; בת משה ניסן וחיה שרה אזימוב מקלימוביץ׳; אם זושא, חיים וצבי הירש ריבקין. נפטרה בי״ג בחשוון תשמ״ג. זיהוי זה מחבר את עדות מסעדת ״ישורון״ של זושא אל בית יוסף ושיינה שבתיקי פריז 1949.",
                "יחיאל יוסף ריבקין, לפי חב״דפדיה: יליד תרנ״ד בחוטימסק, נפטר א׳ במנחם־אב תשכ״א. אחרי החתונה התגורר בקלימוביץ׳ סמוך לחמיו וחמותו, ואחר כך בהומיל. בנו צבי הירש נולד בקלימוביץ׳ בתרפ״א — תואם את כרטיס פריז L10/4706.",
                "מרדכי (מוטי) ציבין, לפי חב״דפדיה: יליד תשי״ג, בן צבי הירש ומנוחה ברכה ציבין. אחותו נשואה לקובי אריאלי. אשתו, לפי אותו מקור, נחמה בת שמואל גורביץ׳ — שם הכלה לא נמסר בזיהוי המשפחתי של התמונה.",
                "פסיה וולובסקי (במקורות חב״ד: וולבובסקי), לפי חב״דפדיה והספדים מ־2023: בת מרדכי ציבין ורישא, אשת יצחק וולבובסקי. הערה בהספד COL מתארת אותה כאחות צבי הירש ציבין, אביו של מוטי.",
                "רישא אם פסיה נרשמה בהספד COL כרישא ציבין, אחות החסיד הירשל קלימוביצ׳ער. חב״דפדיה מזהה את הירשל קלימוביצ׳ער כצבי הירש אזימוב, בן משה ניסן וחיה שרה — אחיה של שיינה. אם קריאה זו נכונה, שיינה ריבקין ורישא ציבין היו אחיות. בתמונה זוהתה ״רישא וולובסקי״; האם זו אותה רישא, או רישא אחרת מבית וולובסקי, עדיין פתוח.",
                "אחרי תפנית 28.12.2026 הכיוון המוביל הוא הקשר מצד משפחת אזימוב מקלימוביץ׳, ולא מצד הורי יחיאל יוסף ריבקין. התמונה מוכיחה קרבה חברתית ומשפחתית פעילה; דרגת הקרבה המדויקת עדיין טעונה בדיקה ארכיונית.",
            ],
            "links": [
                {"label": "חב״דפדיה — יחיאל יוסף ריבקין", "url": "https://chabadpedia.co.il/wiki/יחיאל_יוסף_ריבקין"},
                {"label": "חב״דפדיה — צבי הירש ריבקין", "url": "https://chabadpedia.co.il/wiki/צבי_הירש_ריבקין"},
                {"label": "חב״דפדיה — מרדכי ציבין", "url": "https://chabadpedia.co.il/wiki/מרדכי_ציבין"},
                {"label": "חב״דפדיה — יצחק וולבובסקי", "url": "https://chabadpedia.co.il/wiki/יצחק_וולבובסקי"},
                {"label": "חב״דפדיה — צבי הירש אזימוב", "url": "https://chabadpedia.co.il/wiki/צבי_הירש_אזימוב"},
                {"label": "COL — הספד פסיה וולבובסקי", "url": "https://col.org.il/news/147063"},
            ],
        },
        {
            "id": "kfar-chabad-bw-photo",
            "title": "התמונה בשחור־לבן — ר' שלמה מנחם מענדל אזימוב ושיינא ריבקין",
            "badge": "זיהוי משפחתי 28.12.2026",
            "body": "ב־28.12.2026 זוהתה התמונה בשחור־לבן מחתונה בכפר חב״ד. במרכז עומד ר' שלמה מנחם מענדל אזימוב מלוד, אחיה של שיינא. לימינו (משמאל בתמונה) עומדת אחותו שיינא ריבקין לבית אזימוב. בשורה התחתונה מימין לשמאל: סבתא דובה בן-אריה, סבתא רחל סגל, ובשמאל למטה דודה זלדה (זיווה) בזיהוי משוער. האישה העומדת מימין למעלה טרם זוהתה. הזיהוי הוא עדות משפחתית, והוא מחבר את שתי תמונות החתונה אל בית אזימוב.",
            "points": [
                "במרכז (עומד): ר' שלמה מנחם מענדל אזימוב (מלוד, אחיה של שיינא).",
                "לימינו (משמאל בתמונה): אחותו שיינא ריבקין לבית אזימוב.",
                "בשורה התחתונה מימין לשמאל: סבתא דובה בן-אריה, סבתא רחל סגל, ובשמאל למטה — דודה זלדה (זיווה) (זיהוי משוער).",
                "האישה העומדת מימין למעלה טרם זוהתה.",
            ],
            "links": [
                {"label": "חב״דפדיה — יחיאל יוסף ריבקין", "url": "https://chabadpedia.co.il/wiki/יחיאל_יוסף_ריבקין"},
                {"label": "חב״דפדיה — צבי הירש אזימוב", "url": "https://chabadpedia.co.il/wiki/צבי_הירש_אזימוב"},
            ],
        },
        {
            "id": "chaya-sara-gravestone",
            "title": "מצבת חיה שרה אזימוב בקלימוביץ׳ — בת ר׳ צבי (29 בדצמבר 2026)",
            "badge": "מצבה 134 / סקר 2021",
            "body": "ב־29 בדצמבר 2026 זוהתה מצבת חיה שרה אזימוב בבית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 134 בסקר בית העלמין של 2021. על כרטיס קנה המידה בתצלום נכתב KLIMOVICHI-21 / 134. על האבן קריא: חי׳ שרה בת ר׳ צבי, נפטרה בט״ו אדר ב׳ תרפ״ט, הוא שושן פורים, 27 במרץ 1929. חיה שרה הייתה אשת משה ניסן אזימוב ואמם של שיינא ריבקין לבית אזימוב ואחיה. כשאין דיוקן, תצלום המצבה מוצג בכרטיסה.",
            "points": [
                "נוסח המצבה, לפי קריאת בעל הארכיון, עם השלמת השורה הפגועה בסוגריים: פ״נ / חי׳ שרה בת ר׳ צבי / נפ׳ ט״ו אדר ב׳ תרפ״ט / השמימה עלתה / כל שנותיה עמלה / [מנוחה] לא ראתה / רק צדק וישר פעלה / תנצב״ה.",
                "קטלוג הסקר מתרגם את השורה השחוקה: покоя и отдыха не видела — ומאשר את השלמת הפענוח [מנוחה] לא ראתה.",
                "שם האב לפי המצבה: ר׳ צבי. זהותו המלאה של ר׳ צבי עדיין אינה ידועה.",
                "התשורה אומרת: ברוך צדוק. המצבה אומרת: ר׳ צבי. השערת העבודה, שאינה מוכחת: חיה שרה הייתה בת רישא מבעלה הראשון ר׳ צבי, וברוך צדוק פבזנר היה אביה החורג.",
                "עץ FamilySearch PJFB-Z21 רושם אותה כ־Chaya Sarah POSNER. זה רישום משתמשים שלא אומת, ואינו גובר על המצבה.",
                "רשומת הנישואין מקלימוביץ׳ מ־3.3.1870 (NHABMinsk/2406/1/22) של שרה בת ברוך צדוק פבזנר שנישאה ליסל איסר בן פייביש נשארת רשומה נפרדת.",
                "השערה: בנה ר׳ צבי הירש אזימוב, יליד תרמ״ה, נקרא על שם סבו מצד האם, ר׳ צבי. אם השערה זו נכונה, ר׳ צבי נפטר לפני תרמ״ה. זו השערה בלבד.",
                "מקור התצלום והפענוח: סקר בית העלמין בקלימוביץ׳ 2021, מצבה 134.",
            ],
            "links": [
                {"label": "תמונת מצבה 134 ב־Google Drive", "url": CHAYA_SARA_GRAVE_DRIVE_URL},
                {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
                {"label": "FamilySearch — עץ PJFB-Z21 (רישום משתמשים, לא אומת)", "url": "https://www.familysearch.org/tree/person/details/PJFB-Z21"},
                {"label": "חב״דפדיה — צבי הירש אזימוב", "url": "https://chabadpedia.co.il/wiki/צבי_הירש_אזימוב"},
                {"label": "תשורה — עמ׳ 17", "url": BOOKLET_PDF_URL + "#page=17"},
            ],
        },
        {
            "id": "moshe-nissan-gravestone",
            "title": "מצבה כפולה 244 — משה ניסן ב״ר זלמן אזימוב (29 בדצמבר 2026)",
            "badge": "מצבה 244 / סקר 2021",
            "body": "ב־29 בדצמבר 2026 זוהתה המצבה הכפולה מס׳ 244 בבית העלמין היהודי בקלימוביץ׳, בסקר 2021. החצי הימני קריא: פ״נ / איש תם וישר / ה״ה ר׳ משה ניסן / ב״ר זלמן / נ׳ ... כסלו / תרפ״ד תנצב״ה. משה ניסן אזימוב, בעלה של חיה שרה, נפטר בכסלו תרפ״ד (1923) ונטמן בקלימוביץ׳. כשאין דיוקן, תצלומי המצבה מוצגים בכרטיסו.",
            "points": [
                "שם האב לפי המצבה: זלמן בלבד, בלי ״שלמה״. אין להניח ששמו היה שלמה זלמן.",
                "בקטלוג הסקר נרשם בלי שם משפחה: Моше Нисан | Залман | 1923, והאבן סומנה כמצבה כפולה.",
                "החצי השמאלי של אותה מצבה: ר׳ צבי הירש ב״ר משה, נפטר בתרע״ח (1918). הכיתוב שחוק בחלקו; בקטלוג: Цви Гирш | Моше | 1918.",
                "זיהוי: החצי השמאלי הוא בנם ר׳ צבי הירש אזימוב, ״הירשל קלימוביצ׳ער״. מצבה 244 היא מצבת אב ובן משותפת. ההתאמה נשענת על השם, שם האב משה, שנת הפטירה תרע״ח, רשומת גומל מ־1916, והתשורה עמ׳ 24–25.",
                "מקור התצלומים והפענוח: סקר בית העלמין בקלימוביץ׳ 2021, מצבה 244.",
            ],
            "links": [
                {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
                {"label": "תמונה 1 ב־Google Drive", "url": MOSHE_NISSAN_GRAVE_DRIVE_1_URL},
                {"label": "תמונה 2 ב־Google Drive", "url": MOSHE_NISSAN_GRAVE_DRIVE_2_URL},
                {"label": "תיקיית סקר קלימוביץ׳ ב־Google Drive", "url": KLIMOVICHI_CEMETERY_DRIVE_FOLDER},
            ],
        },
        {
            "id": "azimov-pivot",
            "title": "תפנית בכיוון המחקר — הקשר מצד משפחת אזימוב (28 בדצמבר 2026)",
            "badge": "עדות פריידא לוין / כיוון מוביל / שאלות ארכיוניות פתוחות",
            "body": "ב־28 בדצמבר 2026 נמסרה עדות קולית של פריידא לוין, ילידת 1919, בת יחיאל יוסף ושיינא ריבקין ואחותו של זושא ריבקין. היא אומרת במפורש: ״פרוסטקוב זה מצד אמא שלי ולא מצד אבא שלי״. מכאן תפנית בכיוון המחקר: הקשר אינו מצד הורי יחיאל יוסף ריבקין — נחמן יהושע ורישא רחל ריבקין — וההשערה הישנה של רישא רחל אינה עוד הכיוון המוביל. הכיוון המוביל הוא מצד משפחת משה ניסן וחיה שרה אזימוב מקלימוביץ׳.",
            "points": [
                "עדות פריידא לוין (הקלטה קולית): פריידא לוין, ילידת 1919, בת יחיאל יוסף ושיינא ריבקין ואחותו של זושא ריבקין, אומרת במפורש: ״פרוסטקוב זה מצד אמא שלי ולא מצד אבא שלי״.",
                "תפנית בכיוון המחקר: הקשר אינו מצד הורי יחיאל יוסף ריבקין (נחמן יהושע ורישא רחל ריבקין). ההשערה הישנה של רישא רחל אינה עוד הכיוון המוביל. הכיוון המוביל הוא מצד משפחת משה ניסן וחיה שרה אזימוב מקלימוביץ׳.",
                "שני אחים ושתי אחיות: שני אחים מבית ריבקין נישאו לשתי אחיות מבית אזימוב. יחיאל יוסף ריבקין נישא לשיינא אזימוב — הורי זושא ריבקין בעל מסעדת ״ישורון״ בתל אביב, צבי הירש ריבקין ופריידא לוין. אחיו זוסמן ריבקין נישא לפריידא אזימוב.",
                "יצחק ריבקין: אומת כי לזוסמן ופריידא (אזימוב) ריבקין אכן היה בן בשם יצחק, תואם קרוב מאוד ל־Izchok Rifkin שחיפש מזלצבורג ב־1947 את בן דודו צבי מאיר פרוסטקוב. הזיהוי הסופי ושם האם Sejne בטופס עדיין טעונים בדיקה.",
                "ממצא 29.12.2026: מצבת חיה שרה אזימוב בבית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 134 בסקר 2021, רושמת חי׳ שרה בת ר׳ צבי, נפטרה ט״ו אדר ב׳ תרפ״ט (27.3.1929). התשורה אומרת בת ברוך צדוק; המצבה אומרת בת ר׳ צבי. השערת העבודה: ברוך צדוק היה אב חורג. זהותו המלאה של ר׳ צבי עדיין אינה ידועה.",
                "ממצא 29.12.2026, עודכן 30.12.2026: המצבה הכפולה מס׳ 244 רושמת את משה ניסן ב״ר זלמן, נפטר בכסלו תרפ״ד (1923). שם האב על האבן הוא זלמן בלבד. בחצי השמאלי: ר׳ צבי הירש ב״ר משה, תרע״ח (1918) — בנם ר׳ צבי הירש אזימוב.",
                "כיוון מחקר פתוח — לבדיקה ארכיונית, לא עובדה מוכחת: אביו של משה ניסן אזימוב. שמו הרשום על המצבה וברשומות הוא זלמן בלבד, בלי ״שלמה״. לכן אין מניחים ששמו היה ״שלמה זלמן״. שאלת הקשר האפשרי לסימא רחל בת ר' שלמה זלמן משומיאץ׳ נותרת פתוחה לבדיקה ארכיונית.",
            ],
            "links": [
                {"label": "חב״דפדיה — יחיאל יוסף ריבקין", "url": "https://chabadpedia.co.il/wiki/יחיאל_יוסף_ריבקין"},
                {"label": "חב״דפדיה — צבי הירש אזימוב", "url": "https://chabadpedia.co.il/wiki/צבי_הירש_אזימוב"},
                {"label": "JewishGen — נישואין וגירושין בבלארוס", "url": JEWISHGEN_MARRIAGE_URL},
            ],
        },
        {
            "id": "rivkin-paris-1949",
            "title": "תיקי המשרד הארצישראלי בפריז — 1949",
            "badge": "רשומות ארכיון / התאמה משנית לבית יחיאל יוסף ושיינה",
            "body": "שלושה תיקים מאוסף L10 של משרדי הסוכנות היהודית בפריז מתעדים בני ריבקין וקרובה בשם לוין בשנת 1949. התיקים עצמם אינם פתוחים לעיון מקוון. הפרטים כאן נרשמים כפי שנמסרו מן התיקים. אחרי זיהוי שיינה ריבקין לבית אזימוב בתמונת החתונה, חב״דפדיה מתאים את בית יוסף ושיינה לבית יחיאל יוסף ריבקין מחוטימסק, בן נחמן יהושע — התאמה משנית שעדיין ממתינה לתיק עצמו.",
            "points": [
                "מאיר ריבקין, L10/6655, 19.1.1949: יליד 30.10.1898, 49 Rue Bichat פריז, אשתו חיה (1930), ילדים סוניה (1938) ונחמן (9.10.1947). ייתכן שזה מאיר ריבקין מחוטימסק, יליד 1898 או 1900, שנפטר ב־1975 בכפר חב״ד — הזיהוי טרם הוכח מן התיק עצמו.",
                "צבי הירש ריבקין בן יוסף ושיינה, L10/4706, 23.6.1949 וכרטיסייה מ־1961: יליד 9.8.1921 בקלימוביץ׳, אשתו אידה (1924), בתם בסיה (1947), בזון ליד פריז, עלייה ב־1949 לכפר חב״ד. נרשם כאחיו של זושא ריבקין. חב״דפדיה רושם את צבי הירש ריבקין כיליד קלימוביץ׳ תרפ״א, בן יחיאל יוסף ושיינה, ואשתו אידה.",
                "פריידה בת יוסף ובנימין לוין, L10/8332, 23.6.1949: ילידת 1.8.1919, אותה כתובת בבזון ואותו תאריך כצבי הירש ריבקין. ככל הנראה אחותם של הירש וזושא, עם הילדים חיה (1945), רחל (1946) ודורה (1947). חב״דפדיה רושם את פרידא לוין כבת יחיאל יוסף ושיינה, אשת בנימין לוין. ב־28.12.2026 מסרה פריידא לוין בעדות קולית: ״פרוסטקוב זה מצד אמא שלי ולא מצד אבא שלי״.",
                "שיינא אם צבי הירש יליד 1921 אינה שיינא בת מאיר פרוסטק, שנולדה בערך ב־1846. לפי חב״דפדיה היא שיינה לבית אזימוב, בת משה ניסן וחיה שרה מקלימוביץ׳.",
            ],
            "links": [
                {"label": "הארכיון הציוני המרכזי — כרטסות משרדי פלשתינה", "url": CZA_L10_URL},
            ],
        },
        {
            "id": "shlomo-brother",
            "title": "שלמה זלמן פרוסטקוב מלנינגרד — אחיו של צבי מאיר",
            "badge": "מאומת בתיק 96403, במצבות Gravlov וברשימות יד ושם",
            "body": "ב־1966 חיפש שלמה זלמן פרוסטקוב מלנינגרד את אחיו צבי מאיר בן־ארי. הפנייה עברה דרך רפאל ורדי מכפר ויתקין. דובה בן־אריה השיבה שהיא האלמנה, ובתה שיפמן בן־אריה ביקשה העתק כדי לשלוח לשלמה ברוסיה. אחר כך אומתו שמו המלא, שנותיו 1899–1968, מצבתו בסנט פטרסבורג, אשתו זלדה ובתם סימה.",
            "points": [
                "16.3.1966: רפאל ורדי כותב ששלמה פרוסטקוב מלנינגרד מבקש את אחיו צבי מאיר, יליד 1902 בקלימוביץ׳, שלמד בסלבודקה, שהה בחברון עד 1929, עבר לירושלים, ואחר כך לתל אביב.",
                "26.3.1966: דובה בן־אריה, רח׳ מהרש״ל 1 בני ברק, ילידת 1909 ברוביזביץ׳, בת ישעיהו והניה, עלתה ב־1936, כותבת שהיא אלמנת צבי מאיר ושיש לה שתי בנות נשואות ונכדים.",
                "31.3.1966: המדור לחיפוש קרובים מוסר לדובה את פרטי רפאל ורדי.",
                "15.5.1966: שיפמן בן־אריה, רח׳ וסרמן 3 בני ברק, חותמת ״אני הבת של צבי מאיר ז״ל״ ומבקשת העתק. דובה כתבה שיש שתי בנות נשואות — רחל וזלדה (זיווה). זהות שיפמן מול רחל או זלדה (זיווה) נשארת שאלה פתוחה, ולכן שיפמן לא נוספה כבת שלישית בעץ.",
                "שלמה זלמן היה בחיים בלנינגרד במרץ–מאי 1966. מצבתו בבית העלמין קורבנות 9 בינואר, חלקה 49A, מקום 73zG, נושאת את הכיתוב: ПРОСТАКОВ / ШЛЕЙМА-ЗАЛМАН / ЛЕЙБОВИЧ / 1899–1968.",
                "ЛЕЙБОВИЧ הוא הפטרונים הרוסי ״בן לייב״, על שם האב מנחם מנדל לייב. אין לקרוא אותו כשם משפחה.",
                "נקרא שלמה זלמן על שם סבו מצד האם, ר׳ שלמה זלמן, אביה של סימא רחל. שנת 1899 נופלת בין נישואי ההורים ב־1893 לבין לידת צבי מאיר ב־1902.",
                "אשתו זלדה פרוסטקובה בת אייזיק, 1906–1973, מגיהה מלנינגרד, פונתה ב־1942 לאוסה לפי יד ושם רשומה 9993211. בתם סימה, 1931–1989, נקראה על שם סימא רחל, פונתה עם אמה, ונרשמה ביד ושם 9993230 כבת Solomon ו־Zelda.",
                "זלדה וסימה נטמנו יחד בחלקה 49С, מקום w4Q7. על האבן: ПРОСТАКОВЫ / ЗЕЛЬДА АЙЗИКОВНА 1906–1973 / СИМА ШЛЕЙМОВНА 1931–1989. במפתח Gravlov תועתק בטעות Леймовна.",
            ],
            "links": [
                {"label": "הארכיון הציוני המרכזי — המדור לחיפוש קרובים", "url": CZA_SEARCH_URL},
                {"label": "Gravlov — שלמה זלמן פרוסטקוב", "url": GRAVLOV_SHLOMO_URL},
                {"label": "Gravlov — זלדה פרוסטקובה", "url": GRAVLOV_ZELDA_URL},
                {"label": "Gravlov — סימה פרוסטקובה", "url": GRAVLOV_SIMA_URL},
                {"label": "יד ושם — זלדה פרוסטקובה, רשומה 9993211", "url": YV_ZELDA_URL},
                {"label": "יד ושם — סימה פרוסטקובה, רשומה 9993230", "url": YV_SIMA_URL},
            ],
        },
        {
            "id": "leningrad-verification",
            "title": "איך אומת ענף לנינגרד של שלמה זלמן פרוסטקוב",
            "badge": "מאומת ב־Gravlov וביד ושם",
            "body": "תיק 96403 הראה שב־1966 חיפש שלמה פרוסטקוב מלנינגרד את אחיו צבי מאיר. אחר כך נסגרו הפרטים החסרים משלושה כיוונים בלתי תלויים: מצבות Gravlov בבית העלמין קורבנות 9 בינואר, רשימות הפינוי של יד ושם מ־1942, והפטרונים על האבן וברשימה.",
            "points": [
                "מצבת שלמה זלמן, Gravlov 1250669: שם מלא, 1899–1968, חלקה 49A, מקום 73zG. הכיתוב המדויק: ПРОСТАКОВ / ШЛЕЙМА-ЗАЛМАН / ЛЕЙБОВИЧ / 1899–1968.",
                "הפטרונים ЛЕЙБОВИЧ מחבר אותו אל האב לייב, כלומר מנחם מנדל לייב פרוסטקוב, ואינו שם משפחה.",
                "יד ושם 9993211: זלדה פרוסטקובה בת אייזיק, ילידת 1906, מגיהה, תושבת לנינגרד, פונתה ב־1942 לאוסה שבמחוז פרם (מולוטוב).",
                "יד ושם 9993230: סימה פרוסטקובה, ילידת 1931, תלמידה, תושבת לנינגרד, בת Solomon ו־Zelda, פונתה ב־1942 עם אמה לאוסה.",
                "מצבה משותפת, Gravlov 1251427 ו־1251428: חלקה 49С, מקום w4Q7. הכיתוב: ПРОСТАКОВЫ / ЗЕЛЬДА АЙЗИКОВНА 1906–1973 / СИМА ШЛЕЙМОВНА 1931–1989.",
                "סימה נקראה על שם סבתה סימא רחל. שלמה זלמן נקרא על שם סבו ר׳ שלמה זלמן.",
            ],
            "links": [
                {"label": "Gravlov — שלמה זלמן פרוסטקוב", "url": GRAVLOV_SHLOMO_URL},
                {"label": "Gravlov — זלדה פרוסטקובה", "url": GRAVLOV_ZELDA_URL},
                {"label": "Gravlov — סימה פרוסטקובה", "url": GRAVLOV_SIMA_URL},
                {"label": "יד ושם — זלדה פרוסטקובה, רשומה 9993211", "url": YV_ZELDA_URL},
                {"label": "יד ושם — סימה פרוסטקובה, רשומה 9993230", "url": YV_SIMA_URL},
            ],
        },
        {
            "id": "rivkin-children",
            "title": "שבעת ילדי נחמן יהושע ורישא רחל ריבקין",
            "badge": "מאומת לפי סנטרופה",
            "body": "לפי עץ המשפחה של סנטרופה, לנחמן יהושע ריבקין ולרישא רחל ריבקין נולדו שבעה ילדים מאומתים. הפרטים כאן שמורים במדור המחקר, כדי שעץ המשפחה הראשי יישאר ממוקד בענפי סבתא רחל.",
            "points": [
                "משה (Moisei) ריבקין — יליד 1880 בחוטימסק, נרצח בשואה (1941/1942) בחוטימסק. ברשימת הדומה של 1907 נרשם כ־Рывкинъ Моисей Нахмановъ, שורה 713.",
                "זלמן (Zalman) ריבקין — האח הבכור שהיגר לארה״ב לפני 1917, ביקר בגומל ב־1933 ונפטר בארה״ב. ב־24.12.2026 לא נמצאה רשומה שלו ב־NARA AAD NUMIDENT ולא בתעודות החיוניות ההיסטוריות של ניו יורק.",
                "שמואל מנדל (Shmuel Mendel) ריבקין — יליד 1883 בחוטימסק/קלימוביץ׳, נישא לריבה בלינוב (Riva Belinov), נרצח בשואה (1941/1942) בקלימוביץ׳. בנו: יקותיאל זוסמן ריבקין (Zussman Riwkin), יליד 20.12.1912, נפטר 19.3.1990 בברוקלין, קבור ב־Springfield Gardens, Queens. מאומת ב־NARA AAD NUMIDENT rid=6705471, ב־FamilySearch 6K9L-LMDH, ובכרטיסיית ספר החסידים מספר 20093.",
                "ברוך אפרים (Boruch-Afroim) ריבקין — יליד 1887, נפטר 1957, מחוטימסק לגומל. נישא למירה סלוצקר (Mira Slutsker). ילדיו הידועים כוללים את יצחק (Isaak) ריבקין, יליד 13.9.1913 בחוטימסק, נפטר 7.8.1998 במיאמי ביץ׳, מאומת ב־FamilySearch 6K4L-LLG6, ואת רחל ריבקינה מסנט פטרבורג, מרואיינת סנטרופה.",
                "יחיאל יוסף (Iosif) ריבקין — יליד 1894, נפטר 1961, מחוטימסק לכפר חב״ד. לפי חב״דפדיה נשא את שיינא לבית אזימוב מקלימוביץ׳; ילדיהם כוללים את זושא, חיים, צבי הירש ופריידא לוין. אחרי עדות פריידא לוין מ־28.12.2026, הקשר לפרוסטקוב נבדק מצד אמה שיינא אזימוב, ולא מצד הוריו נחמן יהושע ורישא רחל.",
                "מאיר (Meir) ריבקין — יליד 1898 או 1900, נפטר 1975, מחוטימסק לכפר חב״ד. כרטיסיית ספר החסידים מספר 20087.",
                "אלטה (Alta) — נישאה ל־Eysof, נפטרה בטשקנט בראשית שנות ה־80.",
            ],
            "links": [
                {"label": "FamilySearch — יקותיאל זוסמן ריבקין 6K9L-LMDH", "url": "https://www.familysearch.org/tree/person/details/6K9L-LMDH"},
                {"label": "FamilySearch — יצחק ריבקין 6K4L-LLG6", "url": "https://www.familysearch.org/tree/person/details/6K4L-LLG6"},
                {"label": "NARA AAD NUMIDENT — סדרת הרישומים", "url": "https://aad.archives.gov/aad/series-description.jsp?s=5057"},
                {"label": "חב״דפדיה — יחיאל יוסף ריבקין", "url": "https://chabadpedia.co.il/wiki/יחיאל_יוסף_ריבקין"},
            ],
        },
        {
            "id": "verification-log",
            "title": "יומן אימות ארכיוני — 24.12.2026",
            "badge": "נבדק ב־24.12.2026",
            "body": "ביום 24.12.2026 נבדקו המאגרים הבאים כדי לתעד את שרשרת הראיות סביב רישא רחל, נחמן יהושע, וילדיהם. כל סעיף מציין מה נסרק ומה נמצא או לא נמצא.",
            "points": [
                "יד ושם: נבדקו 6 דפי העד של משה ושמואל ריבקין, כולל סריקות מקוריות ודפי העד של גוטה בורוכוביץ מגאולה 38, ירושלים, 16.10.1956. שדה שם הנעורים של האם ריק בכולם.",
                "NARA AAD NUMIDENT, השנים 1936 עד 2007: נסרקו כלל 259 רשומות Rivkin וגרסאות כתיב. אומת יקותיאל זוסמן ריבקין (rid=6705471). זלמן לא הופיע במאגר.",
                "NYC Historical Vital Records: נסרקו תעודות פטירה ונישואין ב־5 הרובעים (14 תעודות מקוריות). לא נמצאה התאמה לזלמן או להורים נחמן ורישא רחל.",
                "FamilySearch: אומת יצחק ריבקין (6K4L-LLG6). נבדקו ונשללו קצות חוט משנת 1933 (ZHSS-4BW2, 24JB-FL8). ספרי הרישום היהודיים של קלימוביץ׳ וחוטימסק אינם מאונדקסים ב־FamilySearch.",
                "ארכיון ניאב מינסק (niab@niab.by): פנייה רשמית ברוסית ובאנגלית נשלחה ב־24.12.2026 עבור מפקדי 1850/1858 של קלימוביץ׳ (ф.2151 оп.1 д.113, 114, 119, 120) וספרי לידה/נישואין של קלימוביץ׳ (ф.2406 оп.1 д.1, 51-75). ממתינים לתשובה.",
                "ב־24.12.2026 התקבלו לארכיון המשפחתי ארבעה פריטים ראשוניים: תצלום דיוקן של מנחם מענדל לייב סופר פרוסטקוב כותב סת״ם; סריקת העתון הרשמי מ־30.4.1936 עמ׳ 512 על שינוי השם Prostakow Girsas ל־Benarje Zwi Meir; ושתי תמונות מחתונה בכפר חב״ד, שפתחו את חקירת הקשר ריבקין–בן-אריה.",
                "ב־28.12.2026 זוהתה התמונה הצבעונית כחתונת מרדכי (מוטקה) ציבין, עם רשימת מזוהות הכוללת את שיינה ריבקין לבית אזימוב, מנוחה ציבין, הכלה, נעמי אריאלי לבית ציבין, סבתא רחל, סבתא דובה, רישא וולובסקי ופסיה וולובסקי.",
                "ב־28.12.2026 זוהתה גם התמונה בשחור־לבן: במרכז ר' שלמה מנחם מענדל אזימוב מלוד, אחיה של שיינא; לימינו (משמאל בתמונה) שיינא ריבקין לבית אזימוב; בשורה התחתונה מימין לשמאל סבתא דובה, סבתא רחל, ובשמאל למטה דודה זלדה (זיווה) בזיהוי משוער. האישה העומדת מימין למעלה טרם זוהתה.",
                "ב־28.12.2026 נמסרה עדות קולית של פריידא לוין: ״פרוסטקוב זה מצד אמא שלי ולא מצד אבא שלי״. הכיוון המוביל עבר אל משפחת משה ניסן וחיה שרה אזימוב מקלימוביץ׳. ההשערה הישנה של רישא רחל אינה עוד הכיוון המוביל.",
                "ב־29.12.2026 זוהתה מצבת חיה שרה אזימוב בקלימוביץ׳, מצבה מס׳ 134: חי׳ שרה בת ר׳ צבי, נפטרה ט״ו אדר ב׳ תרפ״ט (27.3.1929). זהותו המלאה של ר׳ צבי עדיין אינה ידועה. קטלוג הסקר מתרגם את השורה השחוקה: покоя и отдыха не видела.",
                "ב־29.12.2026 זוהתה גם המצבה הכפולה מס׳ 244: משה ניסן ב״ר זלמן, כסלו תרפ״ד (1923), ור׳ צבי הירש ב״ר משה, תרע״ח (1918). FamilySearch נבדק באותו יום ואין בו מיקרופילמים או סריקות מקוונות לקלימוביץ׳, פטרוביץ׳ או שומיאץ׳.",
                "ב־30.12.2026 נבדקה התשורה ״מיר זיינען פון קלימוביץ׳״ (קמינצקי, 2023). החצי השמאלי של מצבה 244 זוהה כר׳ צבי הירש אזימוב. ייחוס חיה שרה נשאר במחלוקת: התשורה אומרת ברוך צדוק, המצבה אומרת ר׳ צבי, והשערת העבודה היא שברוך צדוק היה אב חורג. מצבה 325 אומתה כר׳ יהושע זעליג הכהן ריבקין.",
                "בהמשך אותו יום התקבלו רשימות הרביזיה של שומיאץ׳ 1851 ו־1858, רישום הנישואין של 1893, מצבת סימא רחל בקלימוביץ׳, סריקת דומה 1906 נוספת, וחמש סריקות מתיק 96403.",
                "בהמשך אותו יום אומת ענף לנינגרד: מצבות Gravlov של שלמה זלמן פרוסטקוב ושל זלדה וסימה פרוסטקובה בבית העלמין קורבנות 9 בינואר, ורשימות הפינוי של יד ושם מ־1942 לאוסה (רשומות 9993211 ו־9993230).",
            ],
            "links": [
                {"label": "NARA AAD NUMIDENT", "url": "https://aad.archives.gov/aad/series-description.jsp?s=5057"},
                {"label": "FamilySearch — יצחק ריבקין 6K4L-LLG6", "url": "https://www.familysearch.org/tree/person/details/6K4L-LLG6"},
                {"label": "FamilySearch — ZHSS-4BW2", "url": "https://www.familysearch.org/tree/person/details/ZHSS-4BW2"},
                {"label": "FamilySearch — 24JB-FL8", "url": "https://www.familysearch.org/tree/person/details/24JB-FL8"},
            ],
        },
        {
            "id": "niab",
            "title": "מפת ארכיון — ניאב מינסק, פונד 2406 ופונד 2151",
            "badge": "מאומת במפתח 29.12.2026 / התיקים אינם סרוקים ברשת",
            "body": "ב־29.12.2026 נבדק מפתח ניאב מינסק לפונד 2406, אופיס 1: 79 תיקים, 1854–1915, ספרי לידה, נישואין, גירושין ופטירה של החברה היהודית בקלימוביץ׳. התיקים אינם סרוקים ברשת. באותו יום נבדק FamilySearch: אין מיקרופילמים ואין סריקות מקוונות לקלימוביץ׳, לפטרוביץ׳ או לשומיאץ׳. FamilySearch צילם את ספרי פלך מינסק ואת ספרי מוהילב העיר, קטלוג 708776, ולא את קלימוביץ׳. רשימות הרביזיה של שומיאץ׳ מ־1851 ומ־1858 כבר הגיעו דרך JewishGen, ורישום הנישואין של 1893 הגיע מ־NHAB 2406/1/61. מצבת משה ניסן קבעה ששם אביו הוא זלמן. ב־24.12.2026 נשלחה פנייה רשמית לניאב מינסק (niab@niab.by).",
            "points": [
                "FamilySearch, נבדק ב־29.12.2026: אין מיקרופילמים ואין סריקות מקוונות לקלימוביץ׳, לפטרוביץ׳ או לשומיאץ׳. הצילום הקיים הוא של פלך מינסק ושל מוהילב העיר, קטלוג 708776.",
                "נישואין ששרדו בפונד 2406, אופיס 1, 1854–1885: 1860 (ד.6), 1861 (ד.10–11), 1869 (ד.17–18), 1870–1878 (ד.22, 25, 28, 30, 32, 35, 37, 40, 43). פערים: 1854–1859, 1862–1868, 1879–1887. נוספו 1893 (ד.61, נישואי לייב פרוסטק וסימה רחל) ו־1867 בשומיאץ׳, פונד 2454 (ד.2).",
                "לידות ששרדו, 1875–1890: 1878 (ד.45), 1881 ו־1887–1890 בתיק המורכב ד.1, 1882 בפונד 2454 ד.4, 1884 (ד.50).",
                "פטירות ששרדו, 1856–1890: 1856, 1860–1862, 1864, 1867, 1869–1880, 1888, 1890. פער ב־1881–1887.",
                "רשימות רביזיה, פונד 2151 אופיס 1: 1816 (ד.108), 1834 (ד.111), 1850 (ד.113), 1858 (ד.114), ומשלימות 1862–1893 (ד.120, 122–126).",
                "НИАБ ф.2151 оп.1 д.113 ו־114 — רשימות 1851 ו־1858 שכבר תועתקו ב־JewishGen; נותר להשוות את הסריקה המקורית, כולל שם אביה של פריידה (Yokhna מול Shakhno) ואת המשך משק הבית ב־1858.",
                "רשימת 1834 של שומיאץ׳, 1,450 רשומות מתורגמות ב־JewishGen — לחיפוש יוסל פרוסטק הראשון עצמו.",
                "NHABMinsk/2406/1/22 — נישואי קלימוביץ׳, 3 במרץ 1870, עמ' 2v-3, נישואין מס' 6: שרה בת ברוך צדוק פבזנר, בת 21, נישאה ליסל איסר בן פייביש. רשומה זו נשארת נפרדת לבדיקה.",
                "זהותו המלאה של ר׳ צבי, אביה של חיה שרה אזימוב לפי מצבה 134 — עדיין אינה ידועה. הכיוון הפתוח: בעלה הראשון של רישא (חוטימסק? קזחקוב?).",
                "מצבה 244 אימתה שמשה ניסן נרשם בן זלמן בלבד. הקשר האפשרי לסימא רחל בת ר' שלמה זלמן משומיאץ׳ נותר פתוח.",
            ],
            "links": [
                {"label": "מפתח פונד 2406 אופיס 1", "url": NIAB_2406_INDEX_URL},
                {"label": "רישום הארכיון הרשמי", "url": NIAB_2406_OFFICIAL_URL},
                {"label": "פונד 2151, אופיס 1", "url": NIAB_2151_INDEX_URL},
                {"label": "ניאב — תיק חוטימסק", "url": "https://fk.archives.gov.by/fond/58697/"},
                {"label": "רביזיות מחוז קלימוביץ׳ — ф.2151", "url": "https://archives.gov.by/home/genealogiya/revizskie-skazki/revizskie-skazki-po-mogilevskoj-gubernii/osnovnye-revizskie-skazki-po-klimovichskomu-uezdu-mogilevskoj-gubernii"},
            ],
        },
        {
            "id": "klimovichi-azimov-graves",
            "title": "מצבות אזימוב בקלימוביץ׳ — המעבר מפטרוביץ׳",
            "badge": "סקר 2021 / מאשר את המעבר פטרוביץ׳ → קלימוביץ׳",
            "body": "מצבות משפחת אזימוב בבית העלמין היהודי בקלימוביץ׳ מאשרות את ישיבת המשפחה בעיר אחרי פטרוביץ׳, בהתאמה לרשימות הרביזיה של פטרוביץ׳ מ־1851 ומ־1858 ולרשימות הדומה של 1906 ו־1907. אלה אבני דרך מאומתות מן הסקר, לצד מצבות 134 ו־244 של חיה שרה ושל משה ניסן.",
            "points": [
                "מצבה מס׳ 280 — ירוחם פישל בן יעקב אזימוב, נפטר ב־1924.",
                "מצבה מס׳ 375 — יעקב דוב בן משה אזימוב, נפטר ב־1925.",
                "מצבה מס׳ 232 — צבי הירש בן אלחנן פויזנר, ״הירשל דער שוחט״, נפטר ב־1914/15. זה ענף פבזנר אחר: ברשימת בוחרי הדומה של קלימוביץ׳ 1907, עמ׳ 3 שורה 134, נרשם הירש בן חונון פבזנר. לפי התשורה אין הוא אביה של חיה שרה. מצבה 177, חנה בת צבי הירש שו״ב, היא כנראה בתו. אינו משפחה, ולא נוסף לעץ.",
            ],
            "links": [
                {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
                {"label": "מצבה 280 ב־Google Drive", "url": AZIMOV_280_DRIVE_URL},
                {"label": "מצבה 375 ב־Google Drive", "url": AZIMOV_375_DRIVE_URL},
                {"label": "תיקיית סקר קלימוביץ׳ ב־Google Drive", "url": KLIMOVICHI_CEMETERY_DRIVE_FOLDER},
                {"label": "דומה 1907 קלימוביץ׳ עמ׳ 3", "url": DUMA_1907_P3_URL},
            ],
        },
        {
            "id": "klimovichi-booklet-2023",
            "title": "תשורה ״מיר זיינען פון קלימוביץ׳״ (30 בדצמבר 2026)",
            "badge": "מקור משפחתי משני / מחלוקת ייחוס פתוחה",
            "body": "התשורה מנישואי ראובן ואסתר הדסה קמינצקי (2023) מתעדת את ר׳ צבי הירש אזימוב, את בית ברוך צדוק ורישא, ואת ענף ריבקין של יהושע זעליג. היא מקור משפחתי משני, ואינה גוברת על מצבה. במחלוקת על אביה של חיה שרה: התשורה אומרת ברוך צדוק; מצבה 134 אומרת ר׳ צבי; השערת העבודה היא שברוך צדוק היה אב חורג.",
            "points": [
                "עמ׳ 24–25: ר׳ צבי הירש אזימוב, ״הירשל קלימוביצ׳ער״, נולד בקלימוביץ׳ בתרמ״ה לר׳ משה ניסן וחיה שרה; מראשוני תומכי תמימים; נפטר בשחפת בכ״ח מנחם אב תרע״ח בן 33; בזיווג שני נשא את עלקא בת ר׳ יהושע העשיל לוין. זה החצי השמאלי של מצבה 244.",
                "עמ׳ 17: רישא וברוך צדוק ולהם חמש בנות, ובהן חיה שרה אשת משה ניסן אזימוב. הערה 15: רישא הייתה נשואה קודם, התגרשה, ולה בן יהודה לייב קזחקוב מחוטימסק.",
                "עמ׳ 32–33: מצבה 325 היא ר׳ יהושע זעליג הכהן ריבקין, בעל שיינא באשא בת מרדכי ומאשא מאלה פבזנר. מאשא מאלה היא אחותה או אחותה־למחצה של חיה שרה, ומכאן מסורת הקשר לבית ריבקין.",
                "עמ׳ 45: ר׳ חיים הלל בן ר׳ צבי הירש נישא בתרצ״ו לרישא בת ר׳ שמואל פבזנר.",
                "מצבה 232, צבי הירש בן אלחנן פויזנר השוחט, היא ענף פבזנר אחר ואינה משפחת חיה שרה.",
            ],
            "links": [
                {"label": "התשורה המלאה (PDF)", "url": BOOKLET_PDF_URL},
                {"label": "תשורה — עמ׳ 17", "url": BOOKLET_PDF_URL + "#page=17"},
                {"label": "תשורה — עמ׳ 24", "url": BOOKLET_PDF_URL + "#page=24"},
                {"label": "תשורה — עמ׳ 25", "url": BOOKLET_PDF_URL + "#page=25"},
                {"label": "תשורה — עמ׳ 32", "url": BOOKLET_PDF_URL + "#page=32"},
                {"label": "תשורה — עמ׳ 33", "url": BOOKLET_PDF_URL + "#page=33"},
                {"label": "תשורה — עמ׳ 45", "url": BOOKLET_PDF_URL + "#page=45"},
            ],
        },
        {
            "id": "family-documents",
            "title": "מסמכים ותצלומים משפחתיים שהתקבלו",
            "badge": "התקבל ב־24.12.2026",
            "body": "ב־24.12.2026 התקבלו לארכיון המשפחתי תצלום מנחם מענדל לייב סופר פרוסטקוב, סריקת העתון הרשמי מ־1936, שתי תמונות חתונה בכפר חב״ד, ואחר כך רשימות הרביזיה של שומיאץ׳, רישום הנישואין של 1893, מצבת סימא רחל, סריקת דומה נוספת, חמש סריקות מתיק 96403, מצבות ענף לנינגרד, ורשימות הפינוי של יד ושם מ־1942. ב־28.12.2026 זוהתה התמונה הצבעונית כחתונת מרדכי (מוטקה) ציבין, וזוהתה גם התמונה בשחור־לבן עם ר' שלמה מנחם מענדל אזימוב ושיינא ריבקין לבית אזימוב. ב־29.12.2026 התקבל תצלום מצבת חיה שרה אזימוב בת ר׳ צבי בבית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 134, ושני תצלומי המצבה הכפולה של משה ניסן ב״ר זלמן אזימוב, מצבה מס׳ 244.",
            "points": [
                "מנחם מענדל לייב סופר פרוסטקוב — תצלום ארכיוני ליד שולחן הכתיבה, עם קולמוס / עט של סופר סת״ם.",
                "העתון הרשמי, 30.4.1936, עמ׳ 512: Old Name Prostakow | Girsas; New Name Benarje | Zwi Meir; Nationality Palestinian; Address Jerusalem.",
                "Girsas הוא הכתיב הליטאי להירש / צבי מתקופת ישיבת סלבודקה; בן-אריה נבחר על שם האב לייב, כלומר אריה.",
                "שתי תמונות חתונה בכפר חב״ד — הכל התחיל משתי התמונות האלה. התמונה הצבעונית זוהתה ב־28.12.2026 כחתונת מרדכי (מוטקה) ציבין. התמונה בשחור־לבן זוהתה באותו יום: במרכז ר' שלמה מנחם מענדל אזימוב, לימינו שיינא ריבקין לבית אזימוב, ובשורה התחתונה סבתא דובה, סבתא רחל, ודודה זלדה (זיווה) בזיהוי משוער.",
                "רשימות רביזיה של שומיאץ׳ 1851 ו־1858 — משק הבית של מאיר בן יוסל פרוסטק.",
                "רישום נישואין 26.2.1893 — לייב בן יסאל וסימה רוכליה בת שלמה זלמן משומיאץ׳.",
                "מצבת סימא רחל בבית העלמין היהודי בקלימוביץ׳.",
                "מצבת חיה שרה אזימוב בת ר׳ צבי בבית העלמין היהודי בקלימוביץ׳, מצבה מס׳ 134 בסקר 2021. נפטרה בט״ו באדר ב׳ תרפ״ט (27.3.1929).",
                "מצבה כפולה מס׳ 244: משה ניסן ב״ר זלמן אזימוב, כסלו תרפ״ד (1923), ור׳ צבי הירש ב״ר משה, תרע״ח (1918) — מצבת אב ובן משותפת.",
                "תשורה ״מיר זיינען פון קלימוביץ׳״ (קמינצקי, 2023), עמ׳ 17, 24, 25, 32, 33 ו־45.",
                "מצבה 325: ר׳ יהושע זעליג ב״ר שמעון הכהן ריבקין.",
                "תיק 96403: כרטיס יצחק ריפקין מ־1947 ומכתבי 1966 של רפאל ורדי, דובה בן־אריה, המדור, ושיפמן בן־אריה.",
                "מצבת שלמה זלמן פרוסטקוב בבית העלמין קורבנות 9 בינואר, סנט פטרסבורג, חלקה 49A, מקום 73zG.",
                "מצבת זלדה וסימה פרוסטקובה באותו בית עלמין, חלקה 49С, מקום w4Q7.",
                "יד ושם: רשימות הפינוי לאוסה מ־1942, רשומות 9993211 ו־9993230.",
            ],
            "links": [
                {"label": "ארכיון המדינה — העתון הרשמי של ממשלת פלשתינה (א״י)", "url": GAZETTE_URL},
                {"label": "Gravlov — שלמה זלמן פרוסטקוב", "url": GRAVLOV_SHLOMO_URL},
                {"label": "יד ושם — זלדה פרוסטקובה, רשומה 9993211", "url": YV_ZELDA_URL},
                {"label": "יד ושם — סימה פרוסטקובה, רשומה 9993230", "url": YV_SIMA_URL},
            ],
        },
        {
            "id": "tidhar-scan",
            "title": "תצלום בארכיון דוד תדהר",
            "badge": "נמצא והתקבל (24.12.2026)",
            "body": "תצלום הדיוקן של הרב צבי מאיר בן-אריה (פרוסטקוב) נמצא והתקבל ב־24.12.2026 מתיק ארכיון דוד תדהר ARC. 4* 1489 03 6886 בספרייה הלאומית, יחד עם סריקות רשמיות של המעטפה והתיק. נותר רק תיקון שנת הפטירה בקטלוג מ־1942 ל־1952, שהועבר לצוות הקטלוג של הספרייה הלאומית (פנייה #00293045).",
            "links": [
                {"label": "רשומת הארכיון בספרייה הלאומית", "url": "https://www.nli.org.il/he/archives/NNL_ARCHIVE_AL997014373140905171"}
            ],
        },
        {
            "id": "open-after-new-records",
            "title": "קצוות חוט שנפתחו מן הרשומות החדשות",
            "badge": "מחקר פתוח / טרם אומת",
            "body": "הרשומות החדשות סוגרות כמה שאלות ופותחות אחרות. אלה הכיוונים הבאים, בלי להפוך השערה לעובדה.",
            "points": [
                "רשימת 1834 של שומיאץ׳ ויתר 71 התאמות PROSTAK ב־JewishGen — לחיפוש יוסל הראשון ומשקי בית נוספים של פרוסטק.",
                "סריקת ניאב המקורית של 1851 ו־1858 — לאמת את שם אביה של פריידה ואת השורות שאחרי פריידה בסריקה הנוכחית.",
                "אשתו הראשונה של לייב פרוסטק, שנרשם גרוש ב־1893, וספרי הגירושין של קלימוביץ׳.",
                "שם הנעורים של בית שלמה זלמן משומיאץ׳.",
                "שנת פטירת סימא רחל: הקטלוג רושם 1918 ואבן 152א; על האבן קריא תשרי. יש להשוות את תצלום המצבה לקטלוג ולספר הפטירות.",
                "שם האם Sejne בכרטיס יצחק ריפקין מ־1947 — הזיהוי הסופי של יצחק כבן זוסמן ופריידא (אזימוב) ריבקין עדיין טעון בדיקה.",
                "זהות Alexander-Siskind Brumin, יליד 1909, שנרשם כבן דוד נוסף.",
                "זהותו המלאה של ר׳ צבי, אביה של חיה שרה אזימוב לפי מצבה 134 בקלימוביץ׳, עדיין אינה ידועה. הכיוון הפתוח: בעלה הראשון של רישא (חוטימסק? קזחקוב?). התשורה אומרת שחיה שרה היא בת ברוך צדוק; המצבה אומרת בת ר׳ צבי; השערת העבודה היא שברוך צדוק היה אב חורג.",
                "השערה: ר׳ צבי הירש אזימוב, יליד תרמ״ה, נקרא על שם סבו מצד האם ר׳ צבי, ולכן ר׳ צבי נפטר לפני תרמ״ה. זו השערה בלבד.",
                "אביו של משה ניסן אזימוב נרשם על מצבה 244 כזלמן בלבד. אין להניח ששמו היה שלמה זלמן. הקשר האפשרי לסימא רחל בת ר' שלמה זלמן משומיאץ׳ נותר פתוח לבדיקה ארכיונית.",
                "מצבה 232 — צבי הירש בן אלחנן פויזנר, ״הירשל דער שוחט״, נפטר 1914/15 — מענף פבזנר אחר, ואינו אביה של חיה שרה. מצבה 177, חנה בת צבי הירש שו״ב, היא כנראה בתו. אינו משפחה.",
                "זהות שיפמן בן־אריה מרחוב וסרמן 3 מול רחל וזלדה (זיווה), שתי הבנות הנשואות שדובה הזכירה ב־1966.",
                "מקום לידתו המדויק של שלמה זלמן פרוסטקוב, בין 1893 ל־1902.",
                "זהות אביה של זלדה פרוסטקובה, אייזיק, ושם נעוריה.",
                "האם מאיר ריבקין מתיק פריז L10/6655 הוא מאיר מחוטימסק.",
                "דרגת הקרבה בין סבתא דובה וסבתא רחל לבין שיינא ריבקין לבית אזימוב, ר' שלמה מנחם מענדל אזימוב, משפחת ציבין, ופסיה ורישא וולובסקי, כפי שהן מופיעות בתמונות החתונה בכפר חב״ד.",
                "האם רישא שזוהתה בתמונה כרישא וולובסקי היא רישא ציבין, אם פסיה, או רישא אחרת מבית וולובסקי.",
                "זהות האישה העומדת מימין למעלה בתמונה בשחור־לבן מחתונת כפר חב״ד.",
                "אישור סופי לזיהוי המשוער של דודה זלדה (זיווה) בשמאל למטה בתמונה בשחור־לבן.",
                "רישום חברה קדישא בקריית שאול שרושם את אם צבי מאיר כרבקה — עדיין פתוח מול סימא רחל.",
            ],
            "links": [
                {"label": "JewishGen — מפקדי שומיאץ׳", "url": "https://www.jewishgen.org/Belarus/misc/BRIsearchForm/BRIpublic.php?TownKind=exact&TownMax=Shumyachi&TypeofrecordKind=exact&TypeofrecordMax=census"},
                {"label": "קטלוג בית העלמין בקלימוביץ׳", "url": KLIMOVICHI_CEMETERY_URL},
                {"label": "מפתח פונד 2406 אופיס 1", "url": NIAB_2406_INDEX_URL},
                {"label": "רישום הארכיון הרשמי", "url": NIAB_2406_OFFICIAL_URL},
            ],
        },
        {
            "id": "henia-maiden",
            "title": "שם נעוריה של הניה",
            "badge": "מחקר פתוח / טרם אומת",
            "body": "הניה (חניה) הייתה אשתו הראשונה של ישעיהו שפירא ואמה הביולוגית של דובה, שולמית, הנדה ומלכה. שם נעוריה טרם נמצא.",
            "links": [],
        },
        {
            "id": "yv-extra",
            "title": "קצוות חוט נוספים מיד ושם ומארכיונים",
            "badge": "מחקר פתוח / טרם אומת",
            "body": "מגיש צבי גרמיזה הגיש דפי עד על עטיל סולובייצ׳יק לבית שפירא (705259) ועל משה לייב סולובייצ׳יק (818747). חיה מערי קאופמן לבית שלוסברג (418430) נרשמה כבת ראובן והינדה מנליבוקי — ייתכן שהייתה בת דודה של בלהה ומלכה. כרטיסיות ספר החסידים של מאיר ריבקין (מספר 20087) ושל יקותיאל זוסמן ריבקין (מספר 20093) כבר זוהו; נותר לאתר בארכיון הציוני המרכזי, במדור לחיפוש קרובים, את כרטיסיית החיפוש של מאיר ריבקין.",
            "links": [
                {"label": "יד ושם — עטיל סולובייצ׳יק לבית שפירא", "url": "https://collections.yadvashem.org/he/names/705259"},
                {"label": "יד ושם — משה לייב סולובייצ׳יק", "url": "https://collections.yadvashem.org/he/names/818747"},
                {"label": "יד ושם — חיה מערי קאופמן לבית שלוסברג", "url": "https://collections.yadvashem.org/he/names/418430"},
            ],
        },
    ],
}

assert len(YV_DOBA) == 19, len(YV_DOBA)
ids = [p["id"] for p in PEOPLE]
assert len(ids) == len(set(ids))
for p in PEOPLE:
    for pid in p["parentIds"] + p["spouseIds"] + p["stepParentIds"]:
        assert pid in ids, (p["id"], pid)

out = Path(__file__).resolve().parents[1] / "public" / "data" / "family-tree.json"
out.write_text(json.dumps(DATA, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {out} with {len(PEOPLE)} people and {len(RELS)} relationships")
