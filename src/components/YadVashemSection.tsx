import { useMemo, useState } from 'react'
import type { FamilyData } from '../types'
import { assetUrl } from '../lib/assets'

interface Props {
  data: FamilyData
  onOpenPerson: (id: string) => void
  onOpenImage: (src: string, caption: string) => void
}

export function YadVashemSection({ data, onOpenPerson, onOpenImage }: Props) {
  const [query, setQuery] = useState('')
  const [relation, setRelation] = useState('all')
  const records = data.yadVashem.dobaRecords
  const relations = [...new Set(records.map((record) => record.relation).filter(Boolean))] as string[]

  const filtered = useMemo(() => {
    return records.filter((record) => {
      const hay = `${record.name} ${record.relation} ${record.birth} ${record.death} ${record.id}`
      const matchesQuery = !query.trim() || hay.includes(query.trim())
      const matchesRelation = relation === 'all' || record.relation === relation
      return matchesQuery && matchesRelation
    })
  }, [records, query, relation])

  return (
    <section className="content-section">
      <div className="section-intro">
        <h2>דפי העד של סבתא דובה ביד ושם</h2>
        <p>
          ב־{data.yadVashem.submitter.date} מילאה {data.yadVashem.submitter.name} דפי עד ל־
          {data.yadVashem.submitter.recordCount} נספים ממשפחתה. בעת ההגשה התגוררה ב
          {data.yadVashem.submitter.address}. ביד ושם היא מאונדקסת תחת ארבעה איותים:{' '}
          {data.yadVashem.submitter.spellings.join(' · ')}.
        </p>
        <p>
          <a href={data.yadVashem.submitter.clusterUrl} target="_blank" rel="noreferrer">
            אשכול הרשומות של המגישה ביד ושם
          </a>
        </p>
      </div>

      <div className="scan-card">
        <button
          type="button"
          onClick={() => onOpenImage(data.yadVashem.testimonyScan.src, data.yadVashem.testimonyScan.caption)}
        >
          <img src={assetUrl(data.yadVashem.testimonyScan.src)} alt={data.yadVashem.testimonyScan.caption} />
        </button>
        <div>
          <h3>דף העד של ישעיהו שפירא</h3>
          <p>{data.yadVashem.testimonyScan.caption}</p>
          <a href={data.yadVashem.testimonyScan.url} target="_blank" rel="noreferrer">
            הרשומה ביד ושם
          </a>
        </div>
      </div>

      <div className="filters">
        <input value={query} onChange={(e) => setQuery(e.target.value)} placeholder="חיפוש לפי שם, מקום או מזהה" />
        <select value={relation} onChange={(e) => setRelation(e.target.value)}>
          <option value="all">כל הקרבות</option>
          {relations.map((item) => (
            <option key={item} value={item}>{item}</option>
          ))}
        </select>
      </div>

      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>שם</th>
              <th>קרבה לדובה</th>
              <th>לידה</th>
              <th>פטירה</th>
              <th>מזהה</th>
            </tr>
          </thead>
          <tbody>
            {filtered.map((record) => (
              <tr key={record.id}>
                <td>
                  {record.personId ? (
                    <button type="button" className="linkish" onClick={() => onOpenPerson(record.personId!)}>
                      {record.name}
                    </button>
                  ) : (
                    record.name
                  )}
                </td>
                <td>{record.relation}</td>
                <td>{record.birth}</td>
                <td>{record.death}</td>
                <td>
                  <a href={record.url} target="_blank" rel="noreferrer">{record.id}</a>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card-grid">
        {filtered.map((record) => (
          <article key={`card-${record.id}`} className="info-card">
            <h3>{record.name}</h3>
            <p>{record.relation}</p>
            <p>{record.birth}</p>
            <p>{record.death}</p>
            <a href={record.url} target="_blank" rel="noreferrer">יד ושם · {record.id}</a>
          </article>
        ))}
      </div>

      <h3>דפים מקבילים שהגישה אסתר בירנבוים</h3>
      <div className="card-grid">
        {data.yadVashem.birnbaumRecords.map((record) => (
          <article key={record.id} className="info-card">
            <h3>{record.name}</h3>
            {record.note && <p>{record.note}</p>}
            <a href={record.url} target="_blank" rel="noreferrer">יד ושם · {record.id}</a>
          </article>
        ))}
      </div>

      <h3>מפתחות ספרי היזכור</h3>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>ספר</th>
              <th>קבוצה</th>
              <th>שם</th>
              <th>מזהה</th>
            </tr>
          </thead>
          <tbody>
            {data.yadVashem.yizkor.map((record) => (
              <tr key={`${record.book}-${record.id}`} className={record.lead ? 'lead-row' : ''}>
                <td>{record.book}</td>
                <td>{record.group}</td>
                <td>{record.name}{record.lead ? ' · קצה חוט' : ''}</td>
                <td>
                  {record.id.includes('–') ? record.id : (
                    <a href={record.url} target="_blank" rel="noreferrer">{record.id}</a>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="card-grid yizkor-cards">
        {data.yadVashem.yizkor.map((record) => (
          <article key={`yizkor-card-${record.book}-${record.id}`} className={`info-card ${record.lead ? 'research-card' : ''}`}>
            <h3>{record.name}{record.lead ? ' · קצה חוט' : ''}</h3>
            <p>{record.book}</p>
            <p>{record.group}</p>
            {record.id.includes('–') ? (
              <p>{record.id}</p>
            ) : (
              <a href={record.url} target="_blank" rel="noreferrer">יד ושם · {record.id}</a>
            )}
          </article>
        ))}
      </div>
    </section>
  )
}
