export interface ApiError {
  detail?: string;
  message?: string;
  [field: string]: unknown;
}

export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

export type Collection<T> = T[] | PaginatedResponse<T>;

export function collectionItems<T>(value: Collection<T> | undefined): T[] {
  if (!value) return [];
  return Array.isArray(value) ? value : value.results;
}
