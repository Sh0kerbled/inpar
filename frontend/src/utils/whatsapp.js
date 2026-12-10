// One place for the manager's WhatsApp: every "contact" button on the site opens this chat.
export const WHATSAPP_PHONE = "77019954217";
export const WHATSAPP_DISPLAY = "+7 701 995 42 17";
// Same number for calls: there is no separate office line.
export const PHONE = `+${WHATSAPP_PHONE}`;

const greetings = {
  ru: "Здравствуйте! Пишу с сайта inpar.kz.",
  kz: "Сәлеметсіз бе! inpar.kz сайтынан жазып отырмын.",
  en: "Hello! I'm writing from the inpar.kz website.",
};

export const waLink = (locale = "ru", text) =>
  `https://wa.me/${WHATSAPP_PHONE}?text=${encodeURIComponent(text || greetings[locale] || greetings.ru)}`;
