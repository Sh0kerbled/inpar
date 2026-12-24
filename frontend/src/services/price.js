export const formatNiceKztPrice = (value) => {
  const price = Math.round(Number(value) || 0);
  if (!price) return "0";

  const remainder = price % 100;
  if (remainder === 0) return String(price);
  if (remainder <= 50) return String(price - remainder + 99);
  return String(price - remainder + 100);
};

export const calculateKztFromUsd = (usdPrice, exchangeRate) => {
  const usd = Number(usdPrice || 0);
  const rate = Number(exchangeRate || 0);
  return usd * rate;
};

export const formatNiceKztFromUsd = (usdPrice, exchangeRate) => {
  const raw = calculateKztFromUsd(usdPrice, exchangeRate);
  return formatNiceKztPrice(raw);
};

// "28 299 ₸" for public pages.
export const formatTenge = (value) => `${Number(value || 0).toLocaleString("ru-RU")} ₸`;

// Display prices of an API product; price_kzt is already converted by the backend. null = not set.
export const productPrices = (product) => {
  const tenge = (kzt) => (Number(kzt) > 0 ? formatTenge(formatNiceKztPrice(kzt)) : null);
  return {
    retail: tenge(product.price_kzt),
    wholesale: tenge(product.wholesale_price_kzt),
    minQty: product.min_wholesale_quantity || 1,
  };
};
