import type { FamilyData, Person, Relationship } from '../types'

export const NLI_TIDHAR_CREDIT = 'מקור / קרדיט: ארכיון דוד תדהר, הספרייה הלאומית'

export function peopleById(people: Person[]): Record<string, Person> {
  return Object.fromEntries(people.map((person) => [person.id, person]))
}

export function isDobaStepSide(person: Person): boolean {
  return Boolean(person.dobaStepSide)
}

export function dobaStepSideCount(people: Person[]): number {
  return people.filter(isDobaStepSide).length
}

export function visibleTreePeople(people: Person[], showDobaStepSide: boolean): Person[] {
  const visible = showDobaStepSide ? people : people.filter((person) => !isDobaStepSide(person))
  const visibleIds = new Set(visible.map((person) => person.id))
  return visible.map((person) => ({
    ...person,
    parentIds: person.parentIds.filter((id) => visibleIds.has(id)),
    spouseIds: person.spouseIds.filter((id) => visibleIds.has(id)),
    stepParentIds: person.stepParentIds.filter((id) => visibleIds.has(id)),
  }))
}

export function imageCredit(image: { credit?: string; src: string }): string {
  if (image.credit) return image.credit
  if (image.src.includes('tidhar') || image.src.includes('tzvi-meir-portrait-nli')) {
    return NLI_TIDHAR_CREDIT
  }
  return ''
}

export function isNliTidharCredit(credit: string): boolean {
  return credit.includes('הספרייה הלאומית') || credit.includes('ארכיון דוד תדהר')
}

export function isGravestoneSrc(src?: string): boolean {
  return Boolean(src && src.includes('gravestone'))
}

export function isDocumentScanSrc(src?: string): boolean {
  if (!src) return false
  return (
    src.includes('duma-') ||
    src.includes('palestine-gazette') ||
    src.includes('revision') ||
    src.includes('marriage') ||
    src.includes('cza_') ||
    src.includes('klimovichi_duma') ||
    src.includes('klimovichi_booklet') ||
    src.includes('evacuation')
  )
}

export function personGravestoneImage(person: Person) {
  return person.images.find((image) => isGravestoneSrc(image.src))
}

export function personTreePhoto(person: Person): string {
  if (person.portrait) return person.portrait
  if (person.status === 'deceased' || person.status === 'martyr') {
    return personGravestoneImage(person)?.src || ''
  }
  return ''
}

export function personPortraitCredit(person: Person): string {
  const photo = personTreePhoto(person)
  if (!photo) return ''
  const explicit = person.portraitCredit?.trim() || ''
  if (explicit) return isNliTidharCredit(explicit) ? explicit : ''
  const matching = person.images.find((image) => image.src === photo)
  const credit = matching ? imageCredit(matching) : imageCredit({ src: photo })
  return isNliTidharCredit(credit) ? credit : ''
}

export function rebuildRelationships(people: Person[]): Relationship[] {
  const relationships: Relationship[] = []
  const seenSpouse = new Set<string>()

  for (const person of people) {
    for (const parentId of person.parentIds) {
      relationships.push({ type: 'parent', from: parentId, to: person.id, note: '' })
    }
    for (const stepId of person.stepParentIds) {
      relationships.push({
        type: 'step-parent',
        from: stepId,
        to: person.id,
        note: 'הורה חורג',
      })
    }
    for (const spouseId of person.spouseIds) {
      const key = [person.id, spouseId].sort().join('|')
      if (!seenSpouse.has(key)) {
        seenSpouse.add(key)
        relationships.push({ type: 'spouse', from: person.id, to: spouseId, note: '' })
      }
    }
  }

  return relationships
}

export function syncFamilyData(data: FamilyData): FamilyData {
  return {
    ...data,
    relationships: rebuildRelationships(data.people),
  }
}

export function emptyPerson(id: string): Person {
  return {
    id,
    displayName: '',
    shortName: '',
    maidenName: '',
    gender: 'unknown',
    status: 'unknown',
    honorific: '',
    branch: 'ben-aryeh',
    role: '',
    birthYear: '',
    birthPlace: '',
    deathHebrew: '',
    deathGregorian: '',
    deathPlace: '',
    burial: '',
    occupation: '',
    residence: '',
    bio: '',
    notes: '',
    gravestoneInscription: '',
    portrait: '',
    portraitCredit: '',
    images: [],
    sources: [],
    parentIds: [],
    spouseIds: [],
    stepParentIds: [],
    yadVashemIds: [],
    dobaStepSide: false,
  }
}

export function slugifyId(name: string): string {
  const base = name
    .trim()
    .toLowerCase()
    .replace(/\s+/g, '-')
    .replace(/[^\u0590-\u05FFa-z0-9-]/g, '')
  return `${base || 'person'}-${Math.random().toString(36).slice(2, 7)}`
}

export function connectPeople(
  people: Person[],
  fromId: string,
  toId: string,
  kind: 'parent' | 'child' | 'spouse' | 'sibling',
): Person[] {
  const next = people.map((person) => ({
    ...person,
    parentIds: [...person.parentIds],
    spouseIds: [...person.spouseIds],
    stepParentIds: [...person.stepParentIds],
  }))
  const from = next.find((person) => person.id === fromId)
  const to = next.find((person) => person.id === toId)
  if (!from || !to || fromId === toId) return people

  const addUnique = (list: string[], value: string) => {
    if (!list.includes(value)) list.push(value)
  }

  if (kind === 'parent') {
    addUnique(from.parentIds, to.id)
  } else if (kind === 'child') {
    addUnique(to.parentIds, from.id)
  } else if (kind === 'spouse') {
    addUnique(from.spouseIds, to.id)
    addUnique(to.spouseIds, from.id)
  } else if (kind === 'sibling') {
    for (const parentId of from.parentIds) addUnique(to.parentIds, parentId)
    for (const parentId of to.parentIds) addUnique(from.parentIds, parentId)
  }

  return next
}

export function removePerson(people: Person[], id: string): Person[] {
  return people
    .filter((person) => person.id !== id)
    .map((person) => ({
      ...person,
      parentIds: person.parentIds.filter((item) => item !== id),
      spouseIds: person.spouseIds.filter((item) => item !== id),
      stepParentIds: person.stepParentIds.filter((item) => item !== id),
    }))
}

export function statusLabel(person: Person): string {
  if (person.honorific) return person.honorific
  if (person.status === 'living') return 'תבדלח״א'
  if (person.status === 'martyr') return 'הי״ד'
  if (person.status === 'deceased') return 'ז״ל'
  return ''
}

export function childrenOf(people: Person[], id: string): Person[] {
  return people.filter((person) => person.parentIds.includes(id) || person.stepParentIds.includes(id))
}

export function siblingsOf(people: Person[], person: Person): Person[] {
  const parents = new Set([...person.parentIds, ...person.stepParentIds])
  if (parents.size === 0) return []
  return people.filter(
    (other) =>
      other.id !== person.id &&
      [...other.parentIds, ...other.stepParentIds].some((parentId) => parents.has(parentId)),
  )
}

const LTR_RUN =
  /[A-Za-z\u0400-\u04FF0-9]+(?:(?:\s*[./:'’+\-–—,]\s*|\s+)[A-Za-z\u0400-\u04FF0-9]+)*/g

export function isolateLtrRuns(text: string): string {
  if (!text) return text
  return text.replace(LTR_RUN, (run) => {
    const gluedYears = run.replace(/(\d)[–-](\d)/g, '$1\u2060–\u2060$2')
    return `\u2066${gluedYears}\u2069`
  })
}

export function personSearchText(person: Person): string {
  return [
    person.displayName,
    person.shortName,
    person.maidenName,
    person.role,
    person.birthPlace,
    person.residence,
    person.deathPlace,
    person.burial,
  ]
    .filter(Boolean)
    .join(' ')
}
