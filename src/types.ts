export type PersonStatus = 'living' | 'deceased' | 'martyr' | 'unknown'
export type Gender = 'male' | 'female' | 'unknown'
export type BranchId =
  | 'ben-aryeh'
  | 'shapira'
  | 'schlossberg'
  | 'soloveitchik'
  | 'sagalovich'
  | 'berman'
  | string

export interface SourceLink {
  label: string
  url: string
}

export interface PersonImage {
  src: string
  caption: string
  credit?: string
  transcription?: string
  pencilNote?: string
  title?: string
  date?: string
  description?: string
  url?: string
}

export interface Person {
  id: string
  displayName: string
  shortName: string
  maidenName: string
  gender: Gender
  status: PersonStatus
  honorific: string
  branch: BranchId
  role: string
  birthYear: string
  birthPlace: string
  deathHebrew: string
  deathGregorian: string
  deathPlace: string
  burial: string
  occupation: string
  residence: string
  bio: string
  notes: string
  gravestoneInscription: string
  portrait?: string
  portraitCredit?: string
  images: PersonImage[]
  sources: SourceLink[]
  parentIds: string[]
  spouseIds: string[]
  stepParentIds: string[]
  yadVashemIds: string[]
  dobaStepSide?: boolean
}

export interface Relationship {
  type: 'parent' | 'spouse' | 'step-parent' | string
  from: string
  to: string
  note: string
}

export interface Branch {
  id: string
  label: string
  color: string
}

export interface YadVashemRecord {
  id: string
  name: string
  relation?: string
  birth?: string
  death?: string
  personId?: string
  url: string
  note?: string
}

export interface YizkorRecord {
  book: string
  group: string
  name: string
  id: string
  url: string
  lead?: boolean
}

export interface GraveRecord {
  personId: string
  name: string
  place: string
  details: string
  death: string
  inscription?: string
  url?: string
  urlLabel?: string
  links?: SourceLink[]
  image?: PersonImage
  images?: PersonImage[]
}

export interface ArchiveCollection {
  id: string
  title: string
  note: string
  credit?: string
  transcription?: string
  url?: string
  urlLabel?: string
  personId?: string
  images: PersonImage[]
}

export interface ResearchLead {
  id: string
  title: string
  badge: string
  body: string
  points?: string[]
  links: SourceLink[]
}

export interface FamilyData {
  meta: {
    title: string
    rootId: string
    locale: string
    updated: string
    sourceNote: string
    repo: string
    dataPath: string
  }
  branches: Branch[]
  people: Person[]
  relationships: Relationship[]
  yadVashem: {
    submitter: {
      name: string
      date: string
      address: string
      spellings: string[]
      clusterUrl: string
      recordCount: number
    }
    dobaRecords: YadVashemRecord[]
    birnbaumRecords: YadVashemRecord[]
    yizkor: YizkorRecord[]
    testimonyScan: PersonImage & { url: string }
  }
  archive: {
    graves: GraveRecord[]
    tidhar: {
      title: string
      shelfmark: string
      record: string
      barcode: string
      url: string
      note: string
      credit: string
      transcription: string
      pencilNote: string
      images: PersonImage[]
    }
    haaretz: {
      title: string
      summary: string
      url: string
    }
    duma?: {
      title: string
      credit: string
      note: string
      images: PersonImage[]
    }
    soferPortrait?: {
      title: string
      note: string
      credit?: string
      personId?: string
      images: PersonImage[]
    }
    palestineGazette?: {
      title: string
      note: string
      credit?: string
      transcription?: string
      url?: string
      personId?: string
      images: PersonImage[]
    }
    rivkinWedding?: {
      title: string
      note: string
      credit?: string
      images: PersonImage[]
    }
    primaryRecords?: ArchiveCollection[]
  }
  researchLeads: ResearchLead[]
}

export type SectionId = 'tree' | 'testimony' | 'archive' | 'research' | 'roots-research'

export interface LayoutNode {
  id: string
  x: number
  y: number
  generation: number
}

export interface LayoutResult {
  nodes: LayoutNode[]
  width: number
  height: number
  generations: number[]
}
