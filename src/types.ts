export type MediaType = 'reel' | 'poster' | 'carousel';
export type HandleKey = 'truthwarrior999' | 'solvermindset';

export interface InstagramPost {
  id: string;
  handle: HandleKey;
  url: string;
  permalinkStatus?: string;
  mediaType: MediaType;
  aspectRatio: '9:16' | '4:5' | '1:1';
  title: string;
  hindiTitle?: string;
  captionExcerpt: string;
  localThumbnail: string;
  previewVideo?: string;
  date: string;
  verifiedMetric?: string;
  categoryTags: string[];
  craftNotes: string;
  toolsUsed: string[];
  featured: boolean;
  syncStatus: 'live_synced' | 'awaiting_media';
}

export interface InstagramDataset {
  meta: {
    lastSyncAttempt: string;
    syncStatus: string;
    note: string;
  };
  posts: InstagramPost[];
}
