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
WEDDING_1_IMAGE = {
    "src": WEDDING_1_SRC,
    "caption": "הכל התחיל משתי התמונות האלה — בנות משפחת בן-אריה בשמחת חתונה של משפחת ריבקין בכפר חב״ד (תמונה 1)",
    "credit": FAMILY_PHOTO_CREDIT,
}
WEDDING_2_IMAGE = {
    "src": WEDDING_2_SRC,
    "caption": "הכל התחיל משתי התמונות האלה — בנות משפחת בן-אריה בשמחת חתונה של משפחת ריבקין בכפר חב״ד (תמונה 2)",
    "credit": FAMILY_PHOTO_CREDIT,
}

GRAVEZ_CREDIT = "מקור: Gravez"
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
    burial="הר המנוחות, ירושלים — חברה קדישא ראשית כללית, גוש פרושים 31 / לא, חלקה 1, שורה 7, מקום 5, לצד אמה הרבנית דובא",
    bio="רחל סגל לבית בן-אריה (פרוסטקוב) היא שורש עץ המשפחה באתר זה. בתם של הרב צבי מאיר בן-אריה (פרוסטקוב) והרבנית דובא (דובה) בן-אריה לבית שפירא, ואחותה של זיוה. התגוררה בבני ברק. נפטרה ביום חמישי י׳ בסיון תשנ״ח (4 ביוני 1998) ונטמנה בהר המנוחות בירושלים, לצד אמה.",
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
    displayName="זיוה",
    shortName="זיוה",
    gender="female",
    status="living",
    honorific="תבדלח״א",
    branch="ben-aryeh",
    role="אחותה של סבתא רחל",
    bio="זיוה היא אחותה של סבתא רחל, בתם של הרב צבי מאיר בן-אריה (פרוסטקוב) והרבנית דובא בן-אריה לבית שפירא. תבדלח״א. לפי עדותה, בנות משפחת בן-אריה היו סועדות חינם במסעדת ״ישורון״ של זושא ריבקין בתל אביב, בתור בנות דודות.",
    notes="עדות חיה של זיוה (תבדלח״א): בנות בן-אריה אכלו חינם במסעדת ישורון של זושא ריבקין בתל אביב, בתור בנות דודות. שתי תמונות מחתונת ריבקין בכפר חב״ד, שבהן נראות בנות בן-אריה חוגגות עם משפחת ריבקין, הן שפתחו את החקירה הגנאלוגית על הקשר ריבקין–בן-אריה.",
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
    occupation="רב ולמדן; מסר שיעור תלמוד",
    deathHebrew="י״ג בתמוז תשי״ב",
    deathGregorian="6 ביולי 1952",
    burial="בית העלמין קריית שאול, תל אביב — גוש 5, אזור 3, שורה 14, מקום 16",
    bio="הרב צבי מאיר בן-אריה (פרוסטקוב), בנו של מנחם מענדל לייב סופר פרוסטקוב מקלימוביץ׳ (פלך מוהילב, בלארוס) ושל סימא רחל. תלמיד ישיבות מיר וסלבודקה, מעשרת מייסדי ישיבת חברון, וניצול מאורעות תרפ״ט (1929). ב־30 באפריל 1936 פורסם בעתון הרשמי של ממשלת פלשתינה (The Palestine Gazette), עמ׳ 512, שינוי שמו הרשמי: משם הישן Prostakow Girsas לשם החדש Benarje Zwi Meir, בנתינות פלסטינית ובכתובת ירושלים. Girsas הוא הכתיב הליטאי לשם הירש / צבי, מתקופת ישיבת סלבודקה בליטא. השם בן-אריה נבחר על שם אביו מנחם מנדל לייב — לייב הוא אריה. מסר שיעור תלמוד בהיכל התלמוד ברחוב יהודה הלוי 13 בתל אביב, כפי שדווח בעיתון הארץ ב־7 ביולי 1938. נפטר בי״ג בתמוז תשי״ב (6 ביולי 1952) ונטמן בבית העלמין קריית שאול.",
    notes="בקטלוג הספרייה הלאומית נרשמה בטעות שנת פטירה 1942 במקום 1952. ב־24 בדצמבר 2026 התקבל מהספרייה הלאומית תצלום הדיוקן הרשמי מתיק ארכיון דוד תדהר ARC. 4* 1489 03 6886. הכיתוב המודפס מתחת לדיוקן: הרב צבי מאיר בן-אריה נ\"י (פרוסטקוב) (ב\"ר מנדיל ליב שי', קלימביץ פלך מוהליב, רוסיא). למד בישיבות מיר, סלובודקא וחברון. הערת עיפרון בכתב יד מתחת לכיתוב: היכל התלמוד, ת\"א. תיקון שנת הפטירה בקטלוג הועבר לצוות הקטלוג של הספרייה הלאומית (פנייה 00293045). באותו יום התקבלה גם סריקת העתון הרשמי מ־30.4.1936, עמ׳ 512, המתעדת את שינוי השם מ־Prostakow Girsas ל־Benarje Zwi Meir.",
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
    ],
)

person(
    id="doba",
    displayName="הרבנית דובא (דובה) בן-אריה לבית שפירא",
    shortName="הרבנית דובא בן-אריה",
    maidenName="שפירא",
    gender="female",
    status="deceased",
    honorific="ז״ל",
    branch="shapira",
    role="אמה של סבתא רחל",
    residence="רחוב רבי עקיבא 112, בני ברק (1956)",
    deathHebrew="א׳ באלול תשנ״ט",
    deathGregorian="13 באוגוסט 1999",
    burial="הר המנוחות, ירושלים — גוש פרושים 31, חלקה 1, שורה 7, מקום 4, לצד בתה רחל",
    bio="הרבנית דובא (דובה) בן-אריה לבית שפירא, בתם של ישעיהו שפירא הי״ד והניה (חניה). אמה החורגת הייתה בלהה שפירא לבית שלוסברג הי״ד. ב־13 ביוני 1956 מילאה דפי עד ל־19 נספים ממשפחתה. ביד ושם היא מאונדקסת תחת ארבעה איותים: דובה בן אריו, דובה בן אריה, דובה בן ארי, דובה בן אריי. התגוררה בשנת 1956 ברחוב רבי עקיבא 112 בבני ברק. נפטרה בא׳ באלול תשנ״ט (13 באוגוסט 1999) ונטמנה בהר המנוחות בירושלים, לצד בתה רחל.",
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
    ],
    sources=[
        {
            "label": "Gravez — דובא בן-אריה",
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
    ],
)

person(
    id="yesel-prostak",
    displayName="יסל (יוסף) פרוסטק",
    shortName="יסל (יוסף) פרוסטק",
    gender="male",
    status="unknown",
    branch="ben-aryeh",
    role="אבי מנחם מנדל לייב פרוסטק (סבא רבא של סבתא רחל)",
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    bio="יסל (יוסף) פרוסטק הוא אביו של מנחם מענדל לייב סופר פרוסטקוב / פרוסטק. שמו עולה משני מקורות ראשוניים בלתי תלויים של האימפריה הרוסית: רשימות הבוחרים לדומה של קלימוביץ׳ משנת 1906 ומשנת 1907, שבהן בנו נרשם בפטרונים Еселевичъ — ״בן יסל״, הצורה היידית־רוסית של יוסף. אותם מקורות מוכיחים ששם המשפחה הרשמי של המשפחה בקלימוביץ׳ היה Простакъ (פרוסטק), ושהצורה העברית־יידית פרוסטקוב התפתחה ממנו. הכתיב Проставъ ברשימת 1907 הוא טעות דפוס ברורה של Простакъ.",
    notes="איך הגענו למסקנה: ברשימת 1906 (מוהילבסקיה גוברנסקיה ודומוסטי, גיליון 90, 18 בנובמבר 1906, עמ׳ 13, שורה 924) נרשם Простакъ Мендель Еселевичъ, בעל בית בקלימוביץ׳. ברשימת 1907 (עמ׳ 14, שורה 633) נרשם Проставъ Мендель Еселевичъ, יהודי, שווי נכס 50 רובל, קלימוביץ׳. הפטרונים Еселевичъ חוזר בשתי הרשימות, ולכן שם האב הוא יסל / יוסף. יסל עצמו אינו מופיע כבוחר ברשימות אלה; זהותו נגזרת מן הפטרונים של בנו.",
    images=[DUMA_1906_IMAGE, DUMA_1907_IMAGE],
    sources=[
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
    birthPlace="קלימוביץ׳ (Klimovichi), פלך מוהילב, בלארוס",
    occupation="סופר סת״ם",
    bio="מנחם מענדל לייב סופר פרוסטקוב מקלימוביץ׳, פלך מוהילב, בלארוס. סופר סת״ם, ובמשפחה נודע בשם מנחם מנדל לייב סופר פרוסטקוב. בנו של יסל (יוסף) פרוסטק ואביו של הרב צבי מאיר בן-אריה (פרוסטקוב). על המצבה של בנו נכתב: ב״ר מנחם מנדל לייב ז״ל. ברשימת הבוחרים לדומה של קלימוביץ׳ משנת 1906 נרשם: Простакъ Мендель Еселевичъ, בעל בית בקלימוביץ׳ (עמ׳ 13, שורה 924). ברשימת 1907 נרשם: Проставъ Мендель Еселевичъ, יהודי, שווי נכס 50 רובל, קלימוביץ׳ (עמ׳ 14, שורה 633). הפטרונים Еселевичъ פירושו בן יסל. שם המשפחה הרשמי בקלימוביץ׳ היה Простакъ (פרוסטק); הצורה העברית־יידית פרוסטקוב התפתחה ממנו. הכתיב Проставъ ברשימת 1907 הוא טעות דפוס של Простакъ. התצלום הארכיוני שהתקבל ב־24.12.2026 מראה אותו יושב אל שולחנו וכותב סת״ם.",
    notes="שתי רשימות הדומה הן מקורות ראשוניים בלתי תלויים. הן מאשרות את שם האב יסל ואת שם המשפחה Простакъ, ומסבירות כיצד פרוסטקוב הפך לצורת השם המוכרת במצבה ובכיתוב תדהר. במשפחה נודע כסופר סת״ם מקלימוביץ׳, מנחם מנדל לייב סופר פרוסטקוב.",
    parentIds=["yesel-prostak"],
    spouseIds=["rivka"],
    portrait=SOFER_PORTRAIT_SRC,
    images=[SOFER_PORTRAIT_IMAGE, DUMA_1906_IMAGE, DUMA_1907_IMAGE],
    sources=[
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
    id="rivka",
    displayName="סימא רחל",
    shortName="סימא רחל",
    gender="female",
    status="unknown",
    branch="ben-aryeh",
    role="סבתא רבא של סבתא רחל מצד אביה",
    bio="סימא רחל, אמו של הרב צבי מאיר בן-אריה (פרוסטקוב) ורעייתו של מנחם מענדל לייב סופר פרוסטקוב מקלימוביץ׳ (לפי מסורת המשפחה). היא רשומה כבת שלמה זלמן.",
    notes="סימא רחל רשומה כבת שלמה זלמן. רישום חברה קדישא בבית העלמין קריית שאול רושם את שם האם כרבקה. לפי מסורת המשפחה ייתכן שרבקה הייתה שמה של אשתו השנייה של מנחם מענדל לייב פרוסטקוב, או שמדובר באי-התאמה ברישום. שם הנעורים של סימא רחל טרם אומת במקורות שבארכיון זה.",
    spouseIds=["menachem-mendel"],
)

# --- Shapira ---
person(
    id="yitzhak-yosef",
    displayName="יצחק יוסף שפירא",
    shortName="יצחק יוסף שפירא",
    gender="male",
    status="unknown",
    branch="shapira",
    role="סבא של הרבנית דובא; אביו של ישעיהו שפירא",
    birthPlace="קופיל (Kopyl)",
    bio="יצחק יוסף שפירא מקופיל, אביו של ישעיהו שפירא וסבו של הרבנית דובא.",
    spouseIds=["zelda-shapira"],
)

person(
    id="zelda-shapira",
    displayName="זלדה",
    shortName="זלדה",
    gender="female",
    status="unknown",
    branch="shapira",
    role="סבתא של הרבנית דובא; אמו של ישעיהו שפירא",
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
    role="אביה של הרבנית דובא",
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
    role="אמה הביולוגית של הרבנית דובא",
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
    role="אמה החורגת של הרבנית דובא",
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
    role="אחותה של הרבנית דובא",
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
    role="אחותה של הרבנית דובא",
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
    role="אחותה של הרבנית דובא",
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
    role="אח למחצה של הרבנית דובא",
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
    role="אח למחצה של הרבנית דובא",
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
    role="אחות למחצה של הרבנית דובא",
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
    role="אחות חורגת של הרבנית דובא (רשומה כאחות)",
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
    role="בעלה של הנדה; גיסה של הרבנית דובא",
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
        "updated": "2026-12-24",
        "sourceNote": "כל הפרטים באתר מבוססים על מקורות מאומתים שנאספו לארכיון המשפחתי. אין להוסיף עובדות שלא אומתו.",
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
    ],
    "people": PEOPLE,
    "relationships": RELS,
    "yadVashem": {
        "submitter": {
            "name": "דובא (דובה) בן-אריה לבית שפירא",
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
                "details": "חברה קדישא ראשית כללית, גוש פרושים 31 / לא, חלקה 1, שורה 7, מקום 5 — לצד אמה הרבנית דובא",
                "death": "י׳ בסיון תשנ״ח (4 ביוני 1998)",
                "url": "https://gravez.me/deceased/1457B5DA-367E-4BCE-9C5D-6B7739D9130F",
                "image": RACHEL_GRAVESTONE,
            },
            {
                "personId": "doba",
                "name": "הרבנית דובא (דובה) בן-אריה לבית שפירא",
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
            "note": "שלוש סריקות מקוריות מרשימות הבוחרים לדומה של האימפריה הרוסית, שפורסמו במוהילבסקיה גוברנסקיה ודומוסטי. רשימות 1906 ו־1907 של קלימוביץ׳ מזהות את מנחם מענדל לייב כבן יסל ומוכיחות את שם המשפחה Простакъ. רשימת 1907 של מחוז קלימוביץ׳ מתעדת את בני משפחת ריבקין בחוטימסק.",
            "images": [
                {
                    **DUMA_1906_IMAGE,
                    "title": "קלימוביץ׳ 1906 — Простакъ Мендель Еселевичъ",
                    "date": "1906",
                    "description": "מוהילבסקיה גוברנסקיה ודומוסטי, גיליון 90, 18 בנובמבר 1906, עמ׳ 13, שורה 924. מנחם מענדל בן יסל נרשם כבעל בית בקלימוביץ׳, בשם המשפחה Простакъ.",
                    "url": DUMA_1906_URL,
                },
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
            "title": "חתונת ריבקין בכפר חב״ד — הכל התחיל משתי התמונות האלה",
            "note": "שתי תמונות היסטוריות מחתונה של משפחת ריבקין בכפר חב״ד, שבהן נראות בנות משפחת בן-אריה חוגגות עם משפחת ריבקין. אלה שתי התמונות שפתחו את החקירה הגנאלוגית על הקשר ריבקין–בן-אריה. לפי עדותה של זיוה (תבדלח״א), בנות בן-אריה היו סועדות חינם במסעדת ״ישורון״ של זושא ריבקין בתל אביב, בתור בנות דודות.",
            "credit": FAMILY_PHOTO_CREDIT,
            "images": [WEDDING_1_IMAGE, WEDDING_2_IMAGE],
        },
    },
    "researchLeads": [
        {
            "id": "methodology",
            "title": "איך הגענו למסקנות",
            "badge": "שרשרת הסקה ארכיונית",
            "body": "המסקנות באתר נשענות על שרשרת של מקורות ראשוניים, ולא על השערות משפחתיות בלבד. כל שלב מוסיף פרט שניתן לבדוק מול הסריקה או מול הרישום.",
            "points": [
                "רשימות הבוחרים לדומה של קלימוביץ׳ מ־1906 ומ־1907 מציגות את הבן כ־Еселевичъ ואת שם המשפחה כ־Простакъ. מכאן עולה שם האב יסל (יוסף) פרוסטק, ושם המשפחה הרשמי פרוסטק. הכתיב Проставъ ב־1907 הוא טעות דפוס של Простакъ. הצורה פרוסטקוב, המופיעה במצבה ובכיתוב תדהר, התפתחה משם זה.",
                "רשימת הדומה של מחוז קלימוביץ׳ מ־1907, חוטימסק, מתעדת את Рывкинъ Нахманъ Неуховъ, את בנו Рывкинъ Моисей Нахмановъ, ואת Рывкинъ Мееръ-Носонъ Ицковъ. אלה עוגנים ראשוניים לענף ריבקין בחוטימסק.",
                "כרטיס ״ספר החסידים״ בכתב ידו של מאיר ריבקין, כרטיסייה מספר 20087, יחד עם בית משיח גיליון 473, מזהים את אם מאיר כרישא רחל, אשת נחמן יהושע ריבקין.",
                "עץ המשפחה של סנטרופה, הקובץ RURivkina_tree_final.doc, עמודים 1, 12 ו־18, שחובר לפי צאצאית רחל ריבקינה מסנט פטרבורג, מתעד שרישא רחל ריבקין נפטרה ב־1920 בחוטימסק. ההנחה המוקדמת על השנים 1909 עד 1910 התייחסה לסושה סלוצקר, שנפטרה ב־1909, ולא לרישא רחל.",
                "נחמן יהושע ריבקין נרשם בדומה כ־Рывкинъ Нахманъ Неуховъ. הוא יליד מסטיסלב ונפטר בגומל ב־1933. שבעת ילדיו ושל רישא רחל מפורטים בכרטיס נפרד במדור זה.",
                "סימא רחל רשומה כבת שלמה זלמן. לכן ההשערה שהיא הייתה אחותו של נחמן יהושע ריבקין נשללת. שם הנעורים של רישא רחל טרם אומת במסמך ארכיוני ראשוני, וההשערה המובילה נותרת קשר לבית פרוסטק או למשפחה אחרת מקלימוביץ׳ או מחוטימסק.",
                "העתון הרשמי של ממשלת פלשתינה מ־30 באפריל 1936, עמ׳ 512, מתעד את שינוי השם של הרב צבי מאיר: משם הישן Prostakow Girsas לשם החדש Benarje Zwi Meir, בנתינות פלסטינית ובכתובת ירושלים. Girsas הוא הכתיב הליטאי להירש / צבי מתקופת סלבודקה; בן-אריה נבחר על שם האב מנחם מנדל לייב.",
            ],
            "links": [
                {"label": "Wikimedia Commons — בוחרי קלימוביץ׳ 1906", "url": DUMA_1906_URL},
                {"label": "Wikimedia Commons — בוחרי קלימוביץ׳ 1907", "url": DUMA_1907_URL},
            ],
        },
        {
            "id": "rivkin",
            "title": "קשר ריבקין – פרוסטקוב",
            "badge": "מחקר פתוח / טרם אומת",
            "body": "הכל התחיל משתי התמונות האלה: בנות משפחת בן-אריה בשמחת חתונה של משפחת ריבקין בכפר חב״ד. מסורת משפחתית, וגם עדותה החיה של זיוה (תבדלח״א): סבתא רחל, אחותה זיוה ואמן דובה נחשבו קרובות של משפחת ריבקין בכפר חב״ד, ובנות בן-אריה היו סועדות חינם במסעדת ״ישורון״ של זושא ריבקין בתל אביב, בתור בנות דודות. בכרטיסיות חיפוש קרובים נרשם כי מאיר ריבקין (יליד 1898 או 1900 בחוטימסק, נפטר 1975 בכפר חב״ד) חיפש את צבי מאיר פרוסטקוב ורשם שהוא ״בן דוד״. ענף ריבקין הידוע: נחמן יהושע ריבקין (Рывкинъ Нахманъ Неуховъ, דומה 1907 שורה 712; יליד מסטיסלב, נפטר בגומל ב־1933) ואשתו רישא רחל ריבקין. לפי עץ המשפחה של סנטרופה, הקובץ RURivkina_tree_final.doc, עמודים 1, 12 ו־18, שחובר לפי צאצאית רחל ריבקינה מסנט פטרבורג, רישא רחל נפטרה ב־1920 בחוטימסק. ההנחה המוקדמת על השנים 1909 עד 1910 התייחסה לסושה סלוצקר, שנפטרה ב־1909, ולא לרישא רחל. חב״דפדיה ופרופיל עץ לא ממוקר ב־FamilySearch (GDM2-SWS, נובמבר 2021) רושמים את שם נעוריה כקרסיק (Karasik), אך אף מסמך ארכיוני ראשוני טרם אישר את שם הנעורים. סימא רחל, אשת מנחם מענדל לייב פרוסטק, רשומה כבת שלמה זלמן, ולכן אינה יכולה להיות אחותו של נחמן יהושע ריבקין. ההשערה המובילה נותרת שרישא רחל הייתה אחותו של מנחם מענדל לייב פרוסטק, כלומר בת יסל פרוסטק, או קשר משפחתי אחר מקלימוביץ׳ או מחוטימסק, עד שיגיעו רישומים ראשוניים מניאב מינסק.",
            "points": [
                "פטירה מתוקנת: רישא רחל ריבקין נפטרה ב־1920 בחוטימסק, לפי עץ סנטרופה, הקובץ RURivkina_tree_final.doc, עמודים 1, 12 ו־18. התאריכים 1909 עד 1910 שייכים לסושה סלוצקר, שנפטרה ב־1909.",
                "שם נעורים: חב״דפדיה ו־FamilySearch GDM2-SWS רושמים קרסיק (Karasik). אין עדיין מסמך ארכיוני ראשוני שמאשר שם זה, ולכן הוא נשאר טענה משנית לא מאומתת.",
                "השערה פעילה: רישא רחל הייתה אחותו של מנחם מענדל לייב פרוסטק, בת יסל פרוסטק, או קרובה אחרת מקלימוביץ׳ או מחוטימסק. מבחן ארכיוני: פטרונים ושם נעורים ברישומי ניאב מינסק, כולל פטירתה בחוטימסק ב־1920.",
                "השערה שנשללה: סימא רחל (סימא רחל בת שלמה זלמן) הייתה אחותו של נחמן יהושע ריבקין. היא נשללת משום שסימא רחל רשומה כבת שלמה זלמן.",
                "עדות חיה: זיוה (תבדלח״א) מספרת שבנות בן-אריה אכלו חינם במסעדת ישורון של זושא ריבקין בתל אביב, בתור בנות דודות. שתי תמונות חתונת ריבקין בכפר חב״ד שמורות במדור הארכיון.",
            ],
            "links": [
                {"label": "יד ושם — רודה לבית פרוסטקובה", "url": "https://collections.yadvashem.org/en/names/13184919"},
                {"label": "FamilySearch — פרופיל GDM2-SWS (לא ממוקר)", "url": "https://www.familysearch.org/tree/person/details/GDM2-SWS"},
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
                "יחיאל יוסף (Iosif) ריבקין — יליד 1894, נפטר 1961, מחוטימסק לכפר חב״ד.",
                "מאיר (Meir) ריבקין — יליד 1898 או 1900, נפטר 1975, מחוטימסק לכפר חב״ד. כרטיסיית ספר החסידים מספר 20087.",
                "אלטה (Alta) — נישאה ל־Eysof, נפטרה בטשקנט בראשית שנות ה־80.",
            ],
            "links": [
                {"label": "FamilySearch — יקותיאל זוסמן ריבקין 6K9L-LMDH", "url": "https://www.familysearch.org/tree/person/details/6K9L-LMDH"},
                {"label": "FamilySearch — יצחק ריבקין 6K4L-LLG6", "url": "https://www.familysearch.org/tree/person/details/6K4L-LLG6"},
                {"label": "NARA AAD NUMIDENT — סדרת הרישומים", "url": "https://aad.archives.gov/aad/series-description.jsp?s=5057"},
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
                "ב־24.12.2026 התקבלו לארכיון המשפחתי ארבעה פריטים ראשוניים: תצלום דיוקן של מנחם מענדל לייב סופר פרוסטקוב כותב סת״ם; סריקת העתון הרשמי מ־30.4.1936 עמ׳ 512 על שינוי השם Prostakow Girsas ל־Benarje Zwi Meir; ושתי תמונות מחתונת ריבקין בכפר חב״ד, שפתחו את חקירת הקשר ריבקין–בן-אריה.",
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
            "title": "תיקי הארכיון הבאים — ניאב מינסק",
            "badge": "פנייה נשלחה ב־24.12.2026",
            "body": "הקצה הפעיל העיקרי הוא אישור שם הנעורים של רישא רחל ריבקין, שנפטרה ב־1920 בחוטימסק, ובדיקת הקשר האפשרי לבית פרוסטק או למשפחה אחרת מקלימוביץ׳ או מחוטימסק. ב־24.12.2026 נשלחה פנייה רשמית ברוסית ובאנגלית לניאב מינסק (niab@niab.by), וממתינים לתשובה. אלה מספרי הקריאה שנכללו בפנייה, לצד תיקים נוספים שכבר זוהו:",
            "points": [
                "НИАБ ф.2151 оп.1 д.113, 114, 119, 120 — מפקדי 1850/1858 של קלימוביץ׳, לבדיקת משקי הבית של פרוסטק ושל ריבקין.",
                "НИАБ ф.2406 оп.1 д.1, 51-75 — ספרי לידה ונישואין של קלימוביץ׳.",
                "НИАБ ф.2406 оп.1 — ספרי מטריקה של החברה היהודית בקלימוביץ׳, 1854–1915 (לידות, נישואין, גירושין ופטירות).",
                "НИАБ ф.2454 оп.1 — ספרי מטריקה משלימים של מחוז קלימוביץ׳, ובהם פנקס הנפטרים של חברת קלימוביץ׳ לשנת 1858.",
                "חוטימסק: https://fk.archives.gov.by/fond/58697/ — תיק החברה היהודית בחוטימסק, שבו עשוי להימצא רישום פטירתה של רישא רחל ב־1920.",
                "НИАБ ф.2151 — רשימות רביזיה לקלימוביץ׳ ולמסטיסלב, כולל רביזיית 1858.",
            ],
            "links": [
                {"label": "ניאב — פנקסי קלימוביץ׳ ф.2406 оп.1", "url": "https://fk.archives.gov.by/fond/58658/"},
                {"label": "ניאב — תיק חוטימסק", "url": "https://fk.archives.gov.by/fond/58697/"},
                {"label": "רביזיות מחוז קלימוביץ׳ — ф.2151", "url": "https://archives.gov.by/home/genealogiya/revizskie-skazki/revizskie-skazki-po-mogilevskoj-gubernii/osnovnye-revizskie-skazki-po-klimovichskomu-uezdu-mogilevskoj-gubernii"},
            ],
        },
        {
            "id": "family-documents",
            "title": "מסמכים ותצלומים משפחתיים שהתקבלו",
            "badge": "התקבל ב־24.12.2026",
            "body": "ב־24.12.2026 התקבלו לארכיון המשפחתי ארבעה פריטים ראשוניים. תצלום הדיוקן של מנחם מענדל לייב סופר פרוסטקוב מראה אותו כותב סת״ם, ומחזק את המסורת שהיה סופר סת״ם מקלימוביץ׳. סריקת העתון הרשמי מ־30 באפריל 1936, עמ׳ 512, מתעדת את שינוי שמו של הרב צבי מאיר מ־Prostakow Girsas ל־Benarje Zwi Meir. שתי תמונות מחתונת ריבקין בכפר חב״ד, שבהן נראות בנות בן-אריה עם משפחת ריבקין, הן שפתחו את החקירה על הקשר בין המשפחות. לפי עדות זיוה (תבדלח״א), בנות בן-אריה אכלו חינם במסעדת ישורון של זושא ריבקין בתל אביב, בתור בנות דודות.",
            "points": [
                "מנחם מענדל לייב סופר פרוסטקוב — תצלום ארכיוני ליד שולחן הכתיבה, עם קולמוס / עט של סופר סת״ם.",
                "העתון הרשמי, 30.4.1936, עמ׳ 512: Old Name Prostakow | Girsas; New Name Benarje | Zwi Meir; Nationality Palestinian; Address Jerusalem.",
                "Girsas הוא הכתיב הליטאי להירש / צבי מתקופת ישיבת סלבודקה; בן-אריה נבחר על שם האב לייב, כלומר אריה.",
                "שתי תמונות חתונת ריבקין בכפר חב״ד — הכל התחיל משתי התמונות האלה.",
            ],
            "links": [
                {"label": "ארכיון המדינה — העתון הרשמי של ממשלת פלשתינה (א״י)", "url": GAZETTE_URL},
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
