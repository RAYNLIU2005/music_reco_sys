export interface NavItem {
  name: string;
  path?: string;
  type?: string;
  value?: string;
}

export interface PlayListItem {
  id: number | string;
  pic?: string;
  name?: string;
  title?: string;
  createUserName?: string;
  url?: string;
  lyric?: string;
  [key: string]: unknown;
}
