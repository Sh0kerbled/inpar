// Public catalog list. Separate from useProductStore, which the admin pages use.
// It outlives the page, so Back from a product finds the loaded list as it was left.
import { defineStore } from "pinia";
import { ref, computed } from "vue";
import api from "../services/api";

export const PAGE_SIZE = 12;
export const ORDERINGS = ["price_usd", "-price_usd", "name", "-created_at"];
export const NO_CATEGORY = "Без категории";

const first = (value) => String((Array.isArray(value) ? value[0] : value) ?? "");

// The URL query is the source of truth for filters; anything unexpected in it is ignored.
export const filtersFromQuery = (query = {}) => {
  const category = first(query.category);
  const ordering = first(query.ordering);
  return {
    search: first(query.search).trim(),
    category: /^\d+$/.test(category) ? category : "",
    ordering: ORDERINGS.includes(ordering) ? ordering : "",
  };
};

const uniqueById = (list, seen = new Set()) =>
  list.filter((item) => !seen.has(item.id) && seen.add(item.id));

export const useCatalogStore = defineStore("catalog", () => {
  const items = ref([]);
  const count = ref(0);
  const hasNext = ref(false);
  const isLoading = ref(false); // first page: initial load or changed filters
  const isLoadingMore = ref(false);
  const error = ref(false);
  const moreError = ref(false);
  const categories = ref([]);

  let filters = filtersFromQuery();
  let key = null; // filters of the list being shown or fetched
  let page = 0;
  let loadedAt = 0;
  let generation = 0; // responses from an older generation are ignored
  let controller = null;
  let categoriesRequest = null;

  const canLoadMore = computed(
    () => hasNext.value && !isLoading.value && !isLoadingMore.value && !error.value && !moreError.value,
  );

  const visibleCategories = computed(() =>
    categories.value.filter((c) => c.products_count > 0 && c.name !== NO_CATEGORY),
  );

  const fetchPage = async (number) => {
    const params = { page: number, page_size: PAGE_SIZE };
    for (const [name, value] of Object.entries(filters)) if (value) params[name] = value;
    const { data } = await api.get("/products/", { params, signal: controller.signal });
    // A backend without pagination answers with the whole list.
    return Array.isArray(data) ? { results: data, count: data.length, next: null } : data;
  };

  // Loads page 1. Does nothing if the same list is already loading or loaded (and not older than maxAge).
  const load = async (wanted, { maxAge = Infinity } = {}) => {
    const wantedKey = JSON.stringify(wanted);
    if (wantedKey === key && !error.value && (isLoading.value || Date.now() - loadedAt < maxAge)) return;

    filters = { ...wanted };
    key = wantedKey;
    const current = ++generation;
    controller?.abort();
    controller = new AbortController();
    isLoading.value = true;
    isLoadingMore.value = false;
    error.value = false;
    moreError.value = false;

    try {
      // Old items stay on screen until the new ones arrive.
      const data = await fetchPage(1);
      if (current !== generation) return;
      items.value = uniqueById(data.results);
      count.value = data.count;
      hasNext.value = !!data.next;
      page = 1;
      loadedAt = Date.now();
    } catch (err) {
      if (current !== generation) return;
      items.value = [];
      count.value = 0;
      hasNext.value = false;
      // 400 means a filter the backend rejects (a deleted category in an old link): nothing matches.
      if (err.response?.status === 400) loadedAt = Date.now();
      else error.value = true;
    } finally {
      if (current === generation) isLoading.value = false;
    }
  };

  // Also the retry for a failed next page.
  const loadMore = async () => {
    if (!hasNext.value || isLoading.value || isLoadingMore.value) return;
    const current = generation;
    isLoadingMore.value = true;
    moreError.value = false;

    try {
      const data = await fetchPage(page + 1);
      if (current !== generation) return;
      const seen = new Set(items.value.map((p) => p.id));
      items.value = [...items.value, ...uniqueById(data.results, seen)];
      count.value = data.count;
      hasNext.value = !!data.next;
      page += 1;
    } catch (err) {
      if (current !== generation) return;
      // 404 is an invalid page: the list got shorter in the meantime, so this is the end.
      if (err.response?.status === 404) hasNext.value = false;
      else moreError.value = true;
    } finally {
      if (current === generation) isLoadingMore.value = false;
    }
  };

  // Categories are optional decoration: on failure the chips stay hidden and the next visit retries.
  const loadCategories = () =>
    (categoriesRequest ??= api
      .get("/categories/")
      .then(({ data }) => {
        categories.value = data.results || data;
      })
      .catch(() => {
        categoriesRequest = null;
      }));

  return {
    items,
    count,
    hasNext,
    isLoading,
    isLoadingMore,
    error,
    moreError,
    canLoadMore,
    categories,
    visibleCategories,
    load,
    loadMore,
    loadCategories,
  };
});
