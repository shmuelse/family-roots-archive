import type { SectionId } from '../types'

export const ROOTS_RESEARCH_HASH = '#/roots-research'
export const ROOTS_RESEARCH_TITLE = 'מחקר השורשים: עובדות מול קצות חוט פתוחים'

const HASH_TO_SECTION: Record<string, SectionId> = {
  '': 'tree',
  '#': 'tree',
  '#/': 'tree',
  '#tree': 'tree',
  '#/tree': 'tree',
  '#testimony': 'testimony',
  '#/testimony': 'testimony',
  '#archive': 'archive',
  '#/archive': 'archive',
  '#research': 'research',
  '#/research': 'research',
  '#roots-research': 'roots-research',
  '#/roots-research': 'roots-research',
}

export function sectionFromHash(hash: string): SectionId {
  const clean = hash.split('?')[0]
  return HASH_TO_SECTION[clean] ?? 'tree'
}

export function hashForSection(section: SectionId): string {
  if (section === 'tree') return '#/'
  return `#/${section}`
}

export function readSectionFromLocation(): SectionId {
  if (typeof window === 'undefined') return 'tree'
  return sectionFromHash(window.location.hash)
}

export function writeSectionHash(section: SectionId) {
  const next = hashForSection(section)
  if (window.location.hash === next) return
  if (section === 'tree' && (window.location.hash === '' || window.location.hash === '#')) return
  window.location.hash = next
}
