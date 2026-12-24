import logging
from datetime import datetime
import requests
from decimal import Decimal
from django.core.cache import cache
import xml.etree.ElementTree as ET

logger = logging.getLogger(__name__)

RATE_CACHE_KEY = 'usd_kzt_rate'
LAST_RATE_CACHE_KEY = 'usd_kzt_rate_last'
RATE_TTL = 60 * 60  # кэш 1 час
FAILED_RATE_TTL = 5 * 60  # пауза перед повторным запросом после сбоя


def get_usd_to_kzt_rate():
    cached = cache.get(RATE_CACHE_KEY)
    if cached:
        return cached
    
    # Форматируем текущую дату в ДД.ММ.ГГГГ
    formatted_date = datetime.now().strftime('%d.%m.%Y')
    url = f'https://nationalbank.kz/rss/get_rates.cfm?fdate={formatted_date}'
    
    try:
        # verify=False отключает строгую проверку SSL (частая проблема с гос. сайтами РК)
        response = requests.get(url, timeout=5, verify=False)
        response.raise_for_status()
        
        root = ET.fromstring(response.content)
        for item in root.findall('.//item'):
            if item.find('title').text == 'USD':
                rate = Decimal(item.find('description').text)
                if not (rate.is_finite() and rate > 0):
                    raise ValueError(f'некорректный курс USD: {rate}')
                cache.set(RATE_CACHE_KEY, rate, RATE_TTL)
                cache.set(LAST_RATE_CACHE_KEY, rate, None)  # без срока хранения
                return rate
        raise ValueError('в ответе нет курса USD')
                
    except Exception as e:
        # Логируем реальную ошибку, чтобы видеть её в консоли/логах
        logger.error(f"Ошибка при получении курса валют: {e}")
    
    # Последний успешный курс, иначе fallback; кэшируем, чтобы не ждать таймаут на каждом вызове
    rate = cache.get(LAST_RATE_CACHE_KEY) or Decimal('460')
    cache.set(RATE_CACHE_KEY, rate, FAILED_RATE_TTL)
    return rate
