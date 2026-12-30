import { BidiText } from './BidiText'

type LinkKind = 'verified' | 'hypothesis'

interface DiagramNodeProps {
  title: string
  meta?: string
  tone?: 'default' | 'unknown' | 'testimony' | 'anchor'
}

function DiagramNode({ title, meta, tone = 'default' }: DiagramNodeProps) {
  return (
    <div className={`diagram-node tone-${tone}`}>
      <strong><BidiText text={title} /></strong>
      {meta && <span><BidiText text={meta} /></span>}
    </div>
  )
}

function DiagramLink({ kind, label }: { kind: LinkKind; label: string }) {
  return (
    <div className={`diagram-link ${kind}`}>
      <i aria-hidden="true" />
      <span><BidiText text={label} /></span>
    </div>
  )
}

function DiagramLegend() {
  return (
    <div className="diagram-legend" aria-label="מקרא התרשים">
      <span className="legend-line verified"><i aria-hidden="true" /> קו רציף — קשר מאומת</span>
      <span className="legend-line hypothesis"><i aria-hidden="true" /> קו מקווקו — השערה</span>
    </div>
  )
}

export function ConnectionMapDiagram() {
  return (
    <div className="diagram-panel">
      <DiagramLegend />
      <div className="diagram-scroll">
        <div className="connection-map">
          <article className="diagram-path">
            <p className="diagram-kicker">נתיב מאומת — בית פרוסטק</p>
            <DiagramNode title="יוסל פרוסטק" meta="שומיאץ׳ · דור ראשון מתועד" tone="anchor" />
            <DiagramLink kind="verified" label="מאומת דרך מאיר ← יסל" />
            <DiagramNode
              title="לייב וסימא רחל פרוסטקוב"
              meta="קלימוביץ׳ · נישואין 1893 · מצבה #152a"
              tone="anchor"
            />
          </article>

          <article className="diagram-path">
            <p className="diagram-kicker">השערה 1 — שיינא בת יסל</p>
            <DiagramNode title="יוסל פרוסטק" meta="שומיאץ׳" />
            <DiagramLink kind="hypothesis" label="השערה 1 — אחות מאיר וניסן?" />
            <DiagramNode
              title="שיינא בת יסל"
              meta="ילידת ~1819 · אשת זלמן אזימוב בפטרוביצ׳י 1851/58"
            />
            <DiagramLink kind="hypothesis" label="אם משה ניסן? מסביר את השמות ניסן ושיינא" />
            <DiagramNode
              title="משה ניסן וחיה שרה אזימוב"
              meta="קלימוביץ׳ · מצבות #244 ו־#134"
              tone="anchor"
            />
          </article>

          <article className="diagram-path">
            <p className="diagram-kicker">ר׳ צבי, רישא ומחלוקת פבזנר</p>
            <DiagramNode title="ר׳ צבי" meta="אבי חיה שרה לפי מצבה #134 · זהות פתוחה" tone="unknown" />
            <DiagramLink kind="verified" label="מאומת במצבה — אבי חיה שרה" />
            <DiagramNode title="רישא מקלימוביץ׳" meta="אם חיה שרה לפי התשורה עמ׳ 17" />
            <DiagramLink kind="hypothesis" label="השערה — בעלה הראשון של רישא? חוטימסק / קזחקוב?" />
            <DiagramNode
              title="ר׳ ברוך צדוק פבזנר"
              meta="אב לפי התשורה · אב חורג לפי השערה · שנוי במחלוקת"
              tone="unknown"
            />
            <DiagramLink kind="verified" label="חיה שרה אשת משה ניסן אזימוב" />
            <DiagramNode
              title="משה ניסן וחיה שרה אזימוב"
              meta="קלימוביץ׳ · מצבות #244 ו־#134"
              tone="anchor"
            />
          </article>

          <article className="diagram-path">
            <p className="diagram-kicker">עדות פריידא לוין</p>
            <DiagramNode
              title="משה ניסן וחיה שרה אזימוב"
              meta="סבא וסבתא של פריידא מצד האם"
              tone="anchor"
            />
            <DiagramLink kind="verified" label="סבא וסבתא של פריידא" />
            <DiagramNode
              title="עדות פריידא לוין"
              meta="״פרוסטקוב זה מצד אמא שלי ולא מצד אבא שלי״"
              tone="testimony"
            />
          </article>
        </div>
      </div>
    </div>
  )
}

export function ProstakBranchDiagram() {
  return (
    <div className="diagram-panel">
      <DiagramLegend />
      <div className="diagram-scroll">
        <ol className="branch-tree">
          <li>
            <DiagramNode title="יוסל פרוסטק" meta="שומיאץ׳ · דור 1" tone="anchor" />
            <DiagramLink kind="verified" label="מאומת ברשימות הרביזיה של שומיאץ׳" />
            <div className="branch-split">
              <DiagramNode title="מאיר בן יוסל" meta="~1814 · אשתו פריידא בת שכנא" />
              <DiagramNode title="ניסן בן יוסל" meta="~1816 · נפ׳ 1855 · אשתו פסיה" />
            </div>
          </li>
          <li>
            <DiagramLink kind="verified" label="מאיר ← יסל ושיינא" />
            <div className="branch-split">
              <DiagramNode title="יסל בן מאיר" meta="~1830 · הושמט ב־1851 · מופיע ב־1858" />
              <DiagramNode title="שיינא בת מאיר" meta="~1846" />
            </div>
          </li>
          <li>
            <DiagramLink kind="verified" label="יסל ← מנדל לייב · נישואין 26.2.1893" />
            <div className="branch-split">
              <DiagramNode
                title="מנחם מענדל לייב פרוסטקוב"
                meta="״סופר״ · ~1868 · סופר סת״ם · דומא 1906/1907"
                tone="anchor"
              />
              <DiagramNode
                title="סימא רחל בת שלמה זלמן"
                meta="~1871–1918 · מצבה #152a"
                tone="anchor"
              />
            </div>
          </li>
          <li>
            <DiagramLink kind="verified" label="בני הזוג — ענף ארץ ישראל וענף לנינגרד" />
            <div className="branch-split">
              <DiagramNode
                title="הרב צבי מאיר בן־אריה (פרוסטקוב)"
                meta="1902–1952 · אשתו דובה 1909–1999"
                tone="anchor"
              />
              <DiagramNode title="שלמה זלמן פרוסטקוב" meta="1899–1968 · ענף לנינגרד" />
            </div>
          </li>
          <li>
            <DiagramLink kind="verified" label="הרב צבי מאיר ודובה" />
            <div className="branch-split">
              <DiagramNode title="סבתא רחל סגל" meta="בני ברק · נקודת המוצא של העץ" tone="anchor" />
              <DiagramNode title="זלדה (זיווה)" meta="תבדלח״א" />
            </div>
          </li>
        </ol>
      </div>
    </div>
  )
}

export function AzimovBranchDiagram() {
  return (
    <div className="diagram-panel">
      <DiagramLegend />
      <div className="diagram-scroll">
        <ol className="branch-tree">
          <li>
            <DiagramNode title="ברקה אזים (אזימי)" meta="פטרוביצ׳י" tone="anchor" />
            <DiagramLink kind="verified" label="בני ברקה במפקדי פטרוביצ׳י" />
            <div className="branch-split three">
              <DiagramNode title="יעקב בן ברקה" meta="~1812" />
              <DiagramNode title="זלמן בן ברקה + שיינא בת יסל" meta="~1818 / ~1819" />
              <DiagramNode title="משה בן ברקה" meta="~1826" />
            </div>
          </li>
          <li>
            <div className="branch-split">
              <div>
                <DiagramLink kind="verified" label="מעבר לקלימוביץ׳" />
                <DiagramNode title="ירוחם פישל בן יעקב" meta="1845–1924 · דומא · מצבה #280" tone="anchor" />
              </div>
              <div>
                <DiagramLink kind="verified" label="מעבר לקלימוביץ׳" />
                <DiagramNode title="יעקב דוב בן משה" meta="נפ׳ 1925 · דומא · מצבה #375" tone="anchor" />
              </div>
            </div>
          </li>
          <li>
            <DiagramNode title="זלמן + שיינא" meta="פטרוביצ׳י 1851/58" />
            <DiagramLink kind="hypothesis" label="משוער · נעדר ממפקד 1851/58" />
            <div className="branch-split">
              <DiagramNode
                title="ר׳ משה ניסן ב״ר זלמן אזימוב"
                meta="נפ׳ כסלו תרפ״ד 1923 · מצבה #244"
                tone="anchor"
              />
              <DiagramNode
                title="חיה שרה בת ר׳ צבי"
                meta="נפ׳ ט״ו אדר ב׳ תרפ״ט 27.3.1929 · מצבה #134 · אם לפי התשורה: רישא"
                tone="anchor"
              />
            </div>
          </li>
          <li>
            <DiagramLink kind="verified" label="ילדי משה ניסן וחיה שרה — לפי המסורת, התמונות והתשורה" />
            <div className="branch-split two-by-two">
              <DiagramNode title="ר׳ צבי הירש אזימוב" meta="תרמ״ה–תרע״ח · החצי השמאלי של #244" />
              <DiagramNode title="שלמה מענדל אזימוב" meta="לוד · במרכז תמונת כפר חב״ד" />
              <DiagramNode
                title="שיינא אזימוב + יחיאל יוסף ריבקין"
                meta="1888–1982 · הורי זושא ופריידא לוין"
              />
              <DiagramNode title="פריידא אזימוב + זוסמן ריבקין" meta="הורי יצחק ריבקין" />
            </div>
          </li>
          <li>
            <DiagramLink kind="hypothesis" label="ענף צדדי לפי התשורה — מאשא מאלה, אחות או אחות־למחצה של חיה שרה" />
            <div className="branch-split">
              <DiagramNode title="מאשא מאלה + מרדכי פבזנר" meta="תשורה עמ׳ 17" />
              <DiagramNode title="שיינא באשא + יהושע זעליג ריבקין" meta="מצבה #325 · תשורה עמ׳ 32–33" />
            </div>
          </li>
        </ol>
      </div>
    </div>
  )
}
