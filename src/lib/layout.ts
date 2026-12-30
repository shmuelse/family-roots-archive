import type { LayoutNode, LayoutResult, Person } from '../types'

export const NODE_W = 204
export const NODE_H = 148
const H_GAP = 34
const V_GAP = 148
const PAD_X = 90
const PAD_Y = 108

export const GENERATION_LABELS: Record<number, string> = {
  0: 'דור השורש — סבתא רחל',
  1: 'דור ההורים של סבתא רחל',
  2: 'דור הסבים והסבתות',
  3: 'דור הסבא רבא של סבתא רחל',
  4: 'דור מאיר ופריידה פרוסטק משומיאץ׳',
  5: 'דור יוסל (יוסף) פרוסטק הראשון',
}

export function generationLabel(generation: number): string {
  return GENERATION_LABELS[generation] || (generation > 4 ? 'דורות קדומים יותר' : `דור ${generation}`)
}

export function assignGenerations(people: Person[], rootId: string): Record<string, number> {
  const byId = Object.fromEntries(people.map((person) => [person.id, person]))
  const generation: Record<string, number> = {}
  const queue: string[] = []

  if (byId[rootId]) {
    generation[rootId] = 0
    queue.push(rootId)
  }

  const childrenOf = (id: string) =>
    people.filter((person) => person.parentIds.includes(id) || person.stepParentIds.includes(id))

  while (queue.length) {
    const id = queue.shift() as string
    const person = byId[id]
    if (!person) continue
    const gen = generation[id]

    for (const parentId of [...person.parentIds, ...person.stepParentIds]) {
      if (byId[parentId] && generation[parentId] === undefined) {
        generation[parentId] = gen + 1
        queue.push(parentId)
      }
    }
    for (const spouseId of person.spouseIds) {
      if (byId[spouseId] && generation[spouseId] === undefined) {
        generation[spouseId] = gen
        queue.push(spouseId)
      }
    }
    for (const child of childrenOf(id)) {
      if (generation[child.id] === undefined) {
        generation[child.id] = gen - 1
        queue.push(child.id)
      }
    }
  }

  let changed = true
  while (changed) {
    changed = false
    for (const person of people) {
      if (generation[person.id] !== undefined) continue
      const related = [
        ...person.parentIds.map((id) => generation[id] !== undefined ? generation[id] - 1 : undefined),
        ...person.spouseIds.map((id) => generation[id]),
        ...childrenOf(person.id).map((child) =>
          generation[child.id] !== undefined ? generation[child.id] + 1 : undefined,
        ),
      ].find((value) => value !== undefined)
      if (related !== undefined) {
        generation[person.id] = related
        changed = true
      }
    }
  }

  for (const person of people) {
    if (generation[person.id] === undefined) generation[person.id] = 0
  }

  return generation
}

export function peopleReachableFromRoot(people: Person[], rootId: string): Person[] {
  const byId = Object.fromEntries(people.map((person) => [person.id, person]))
  const seen = new Set<string>()
  const queue: string[] = []

  if (byId[rootId]) {
    seen.add(rootId)
    queue.push(rootId)
  }

  const childrenOf = (id: string) =>
    people.filter((person) => person.parentIds.includes(id) || person.stepParentIds.includes(id))

  while (queue.length) {
    const id = queue.shift() as string
    const person = byId[id]
    if (!person) continue
    for (const relatedId of [
      ...person.parentIds,
      ...person.stepParentIds,
      ...person.spouseIds,
      ...childrenOf(id).map((child) => child.id),
    ]) {
      if (byId[relatedId] && !seen.has(relatedId)) {
        seen.add(relatedId)
        queue.push(relatedId)
      }
    }
  }

  return people.filter((person) => seen.has(person.id))
}

function orderGeneration(ids: string[], byId: Record<string, Person>): string[] {
  const remaining = new Set(ids)
  const ordered: string[] = []
  const branchRank: Record<string, number> = {
    'ben-aryeh': 0,
    shapira: 1,
    schlossberg: 2,
    soloveitchik: 3,
    sagalovich: 4,
    berman: 5,
    azimov: 6,
    pevzner: 7,
  }

  const score = (id: string) => {
    const person = byId[id]
    return [
      branchRank[person.branch] ?? 9,
      person.gender === 'male' ? 0 : 1,
      person.shortName,
    ] as const
  }

  const sorted = [...ids].sort((a, b) => {
    const sa = score(a)
    const sb = score(b)
    if (sa[0] !== sb[0]) return sa[0] - sb[0]
    if (sa[1] !== sb[1]) return sa[1] - sb[1]
    return sa[2].localeCompare(sb[2], 'he')
  })

  for (const id of sorted) {
    if (!remaining.has(id)) continue
    remaining.delete(id)
    ordered.push(id)
    const person = byId[id]
    for (const spouseId of person.spouseIds) {
      if (remaining.has(spouseId)) {
        remaining.delete(spouseId)
        ordered.push(spouseId)
      }
    }
  }

  return ordered
}

export function layoutTree(people: Person[], rootId: string): LayoutResult {
  const byId = Object.fromEntries(people.map((person) => [person.id, person]))
  const generation = assignGenerations(people, rootId)
  const gens = [...new Set(Object.values(generation))].sort((a, b) => b - a)
  const maxGen = Math.max(...gens, 0)
  const nodes: LayoutNode[] = []

  let maxWidth = 0
  const rows: { gen: number; ids: string[] }[] = gens.map((gen) => ({
    gen,
    ids: orderGeneration(
      people.filter((person) => generation[person.id] === gen).map((person) => person.id),
      byId,
    ),
  }))

  for (const row of rows) {
    maxWidth = Math.max(maxWidth, row.ids.length * (NODE_W + H_GAP) - H_GAP)
  }

  for (const row of rows) {
    const rowWidth = row.ids.length * (NODE_W + H_GAP) - H_GAP
    const startX = PAD_X + Math.max(0, (maxWidth - rowWidth) / 2)
    const y = PAD_Y + (maxGen - row.gen) * (NODE_H + V_GAP)
    row.ids.forEach((id, index) => {
      nodes.push({
        id,
        x: startX + index * (NODE_W + H_GAP),
        y,
        generation: row.gen,
      })
    })
  }

  return {
    nodes,
    width: maxWidth + PAD_X * 2,
    height: PAD_Y * 2 + (maxGen - Math.min(...gens, 0)) * (NODE_H + V_GAP) + NODE_H,
    generations: gens,
  }
}
