// SEO copy and service cross-links for the catalog and product pages.
// Kept out of the i18n messages: "|" in a title means "plural forms" there.

export const catalogSeo = {
  ru: {
    title: "Каталог оборудования — Звуковые системы, датчики и автоматика | INPAR.KZ",
    description: "Каталог сертифицированного оборудования для системной интеграции, звука и автоматизации в Алматы. Розничные и оптовые поставки в Казахстане от компании INPAR.",
    keywords: "каталог оборудования умный дом, акустика Алматы, датчики BMS, слаботочное оборудование Казахстан, купить акустику, INPAR",
  },
  kz: {
    title: "Жабдықтар каталогы — Төменгі ток жүйелері, автоматтандыру, дыбыс | INPAR.KZ",
    description: "Алматыдағы сертификатталған жабдықтар каталогы: акустика, датчиктер, автоматика шкафтары, контроллерлер.",
    keywords: "жабдықтар каталогы, ақылды үй жабдықтары, акустика Алматы, BMS датчиктері, INPAR",
  },
  en: {
    title: "Equipment Catalog — Low-Voltage, Automation & Audio Systems | INPAR.KZ",
    description: "Catalog of certified engineering equipment in Kazakhstan: audio systems, DDC/MCC sensors, control panels.",
    keywords: "equipment catalog, smart home equipment, audio systems Almaty, BMS sensors, INPAR",
  },
};

export const productSeo = {
  ru: {
    title: (name) => `${name} — Купить в Алматы, цена, характеристики | INPAR.KZ`,
    description: (name, price) => `Купить ${name} в Алматы${price ? ` по цене ${price}` : ""}. Поставки, гарантия, монтаж от компании INPAR.`,
    keywords: (name, sku) => `${name}, купить ${name}, ${sku}, звуковое оборудование Алматы, автоматизация Казахстан`,
    notFound: "Товар не найден | INPAR.KZ",
    home: "Главная",
    catalog: "Каталог",
  },
  kz: {
    title: (name) => `${name} — Сатып алу Алматы, бағасы, сипаттамасы | INPAR.KZ`,
    description: (name, price) => `${name} Алматыда сатып алу${price ? `, бағасы ${price}` : ""}. INPAR компаниясынан жеткізу, кепілдік, монтаж.`,
    keywords: (name, sku) => `${name}, ${name} сатып алу, ${sku}, дыбыс жабдықтары Алматы, автоматтандыру Қазақстан`,
    notFound: "Тауар табылмады | INPAR.KZ",
    home: "Басты бет",
    catalog: "Каталог",
  },
  en: {
    title: (name) => `${name} — Buy in Almaty, Price, Specs | INPAR.KZ`,
    description: (name, price) => `Buy ${name} in Almaty${price ? ` for ${price}` : ""}. Supply, warranty and installation by INPAR.`,
    keywords: (name, sku) => `${name}, buy ${name}, ${sku}, audio equipment Almaty, automation Kazakhstan`,
    notFound: "Product not found | INPAR.KZ",
    home: "Home",
    catalog: "Catalog",
  },
};

// [service slug, { title per language }]
const s = (slug, ru, kz, en) => ({ slug, title: { ru, kz, en } });

const groups = [
  {
    words: ["obt", "колонк", "динамик", "усилител", "акустик"],
    services: [
      s("sound-and-light", "Профессиональный звук и свет", "Кәсіби дыбыс және жарық", "Professional sound and light"),
      s("fire-safety", "Системы оповещения СОУЭ", "Хабарландыру жүйелері (СОУЭ)", "Voice evacuation systems"),
      s("low-voltage-systems", "Слаботочные системы", "Әлсіз токты жүйелер", "Low-voltage systems"),
    ],
  },
  {
    words: ["lunatek", "инвертор", "стабилизатор", "sunark", "аккум", "батаре"],
    services: [
      s("electrical-cabinets", "Электрошкафы и системы бесперебойного питания", "Электр шкафтары және үздіксіз қоректендіру жүйелері", "Electrical cabinets and backup power"),
      s("mcc-cabinets", "Шкафы управления MCC", "MCC басқару шкафтары", "MCC control cabinets"),
      s("system-integration", "Комплексная системная интеграция", "Кешенді жүйелік интеграция", "Full systems integration"),
    ],
  },
  {
    words: ["dahua", "dhi", "контроллер", "face", "sprut", "замок", "кнопка"],
    services: [
      s("cctv-access-control", "СКУД и Видеонаблюдение", "СКУД және бейнебақылау", "Access control and CCTV"),
      s("low-voltage-systems", "Слаботочные системы под ключ", "Әлсіз токты жүйелер кілтке дейін", "Turnkey low-voltage systems"),
      s("smart-home-knx", "Умный дом KNX", "KNX ақылды үй", "KNX smart home"),
    ],
  },
  {
    words: ["temco", "датчик", "wts", "dts", "psn"],
    services: [
      s("ddc-automation", "Шкафы автоматики ОВиК DDC", "ОВиК DDC автоматика шкафтары", "HVAC DDC automation panels"),
      s("bms-dispatching", "Диспетчеризация зданий BMS", "Ғимараттарды BMS диспетчерлеу", "BMS building dispatching"),
      s("industrial-automation", "Индустриальная автоматизация", "Өндірістік автоматтандыру", "Industrial automation"),
    ],
  },
  {
    words: ["шкаф", "щит"],
    services: [
      s("electrical-cabinets", "Электрические шкафы ВРУ и ГРЩ", "ВРУ және ГРЩ электр шкафтары", "Main and distribution switchboards"),
      s("mcc-cabinets", "Шкафы управления двигателями MCC", "MCC қозғалтқыштарды басқару шкафтары", "MCC motor control cabinets"),
      s("ddc-automation", "Шкафы автоматики DDC", "DDC автоматика шкафтары", "DDC automation panels"),
    ],
  },
];

const fallback = [
  s("low-voltage-systems", "Слаботочные системы", "Әлсіз токты жүйелер", "Low-voltage systems"),
  s("electrical-cabinets", "Электрощитовое производство", "Электр қалқандарының өндірісі", "Electrical panel production"),
  s("system-integration", "Системная интеграция", "Жүйелік интеграция", "Systems integration"),
];

export const relatedServices = (product) => {
  const text = `${product.name || ""} ${product.sku || ""}`.toLowerCase();
  return groups.find((g) => g.words.some((w) => text.includes(w)))?.services || fallback;
};
