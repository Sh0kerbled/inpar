// One product and a few others like it, for the product page.
import { ref, shallowRef } from "vue";
import api from "../services/api";

export function useProduct() {
  const product = shallowRef(null);
  const related = shallowRef([]);
  const status = ref("loading"); // loading | ready | notFound | error
  let controller = null;

  const loadRelated = async (item, request) => {
    try {
      const params = { page: 1, page_size: 5 };
      if (item.category) params.category = item.category;
      const { data } = await api.get("/products/", { params, signal: request.signal });
      if (request !== controller) return;
      related.value = (data.results || data).filter((p) => p.id !== item.id).slice(0, 4);
    } catch {
      // The section is simply not shown.
    }
  };

  const cancel = () => {
    controller?.abort();
    controller = null;
  };

  const load = async (id) => {
    cancel();
    const request = (controller = new AbortController());
    product.value = null;
    related.value = [];
    status.value = "loading";

    if (!/^\d+$/.test(id)) {
      status.value = "notFound";
      return;
    }

    try {
      const { data } = await api.get(`/products/${id}/`, { signal: request.signal });
      if (request !== controller) return;
      product.value = data;
      status.value = "ready";
      await loadRelated(data, request);
    } catch (err) {
      if (request !== controller) return;
      status.value = err.response?.status === 404 ? "notFound" : "error";
    }
  };

  return { product, related, status, load, cancel };
}
