"""Render the static GitHub Pages preview from the public shop catalogue."""
from pathlib import Path
from html import escape
from hashlib import sha256
import json
import re

from build_cards import gen_cards, gen_dialog
from build_cart import cart_body
from build_detail import build_detail
from build_info import build_info

site = Path(__file__).resolve().parents[1]
live = 'https://shop.velikan.info/'
pages = 'https://digital-life-71.github.io/shop.velikan.info/'
order = live + 'personalnyyrazdel/zayavka_na_parik/'
own = live + 'personalnyyrazdel/parik_svoi_volos/'
basket_path = 'personalnyyrazdel/korzina'
account = live + 'personalnyyrazdel/'
products = json.loads((site / 'catalog-data.json').read_text(encoding='utf-8-sig'))
cart_items = [{k:p[k] for k in ('productId','id','name','title','price','image','length')} for p in products]
cart_json = json.dumps(cart_items,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
shapes = {
    'heart': '<path d="M20.8 5.6a5.5 5.5 0 0 0-7.8 0L12 6.7l-1.1-1.1a5.5 5.5 0 1 0-7.8 7.8L12 22l8.8-8.6a5.5 5.5 0 0 0 0-7.8Z"/>',
    'bag': '<path d="M5.5 7.5h13l1 13h-15z"/><path d="M9 9V6a3 3 0 0 1 6 0v3"/>',
    'arrow': '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    'out': '<path d="M5 19 19 5M6 5h13v13"/>',
    'user': '<circle cx="12" cy="7" r="3.6"/><path d="M4.5 21v-2a7.5 7.5 0 0 1 15 0v2"/>',
    'menu': '<path d="M3 7h18M3 12h18M3 17h18"/>',
    'ruler':'<path d="m3 15 12-12 6 6L9 21zM12 6l3 3m-6 0 2 2m-5 1 3 3"/>',
    'box':'<path d="m12 2 9 5-9 5-9-5zm-9 5v10l9 5 9-5V7M12 12v10M7.5 4.5l9 5"/>',
    'chat':'<path d="M20.5 11c0 4.8-3.8 8-8.5 8a10 10 0 0 1-3.6-.7L3 20l1.5-5A7.3 7.3 0 0 1 3.3 11c0-4.6 3.8-8 8.7-8s8.5 3.4 8.5 8Z"/><path d="M8.2 11h.1m3.5 0h.1m3.6 0h.1" stroke-linecap="round" stroke-width="2.4"/>',
    'down':'<path d="m5 9 7 7 7-7"/>',
    'search':'<circle cx="10.5" cy="10.5" r="6.7"/><path d="m16 16 5 5"/>',
}

def icon(name):
    return f'<svg class="lv-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{shapes[name]}</svg>'

def versioned_asset(filename):
    version = sha256((site/'assets'/filename).read_bytes()).hexdigest()[:8]
    return f'assets/{filename}?v={version}'

def brand(home):
    return (f'<a class="lv-brand" href="{home}" aria-label="Лавка Великана — главная">'
            f'<img src="{versioned_asset("brand/mark.svg")}" alt="" width="47" height="46">'
            '<span>Лавка <em>Великана</em></span></a>')

def header(base, path):
    home = base + 'index.html'
    nav_items = [
        ('Каталог', '#lv-catalog' if not path else base+'catalog/index.html'),
        ('По меркам', ('#lv-fit' if not path else home+'#lv-fit')),
        ('Доставка и оплата', base+'dostavka/index.html'),
        ('О магазине', base+'onas/index.html')
    ]
    nav = ''.join(f'<a href="{u}">{label}</a>' for label,u in nav_items)
    return f'''<a class="lv-skip" href="#lv-content">К содержанию</a>
    <div class="lv-top"><div class="lv-wrap lv-top-inner">
      <a href="https://velikan.info/" class="lv-org">{icon('heart')}<span>Проект благотворительной организации «Великан»</span></a>
      <div class="lv-reach"><span>Ежедневно, 10:00–19:00</span><a href="tel:+79219472363">+7 (921) 947-23-63</a></div>
    </div></div>
    <header class="lv-header"><div class="lv-wrap lv-head-inner">
      {brand(home)}<nav aria-label="Основное меню" class="lv-nav">{nav}</nav>
      <div class="lv-actions"><a href="{account}" class="lv-account" aria-label="Личный кабинет">{icon('user')}</a>
      <a class="lv-basket" data-cart-link href="{base}{basket_path}/index.html" aria-label="Корзина">{icon('bag')}<span>Корзина</span><b data-cart-count hidden>0</b></a>
      <details class="lv-mobile"><summary aria-label="Меню магазина">{icon('menu')}</summary>
      <nav aria-label="Мобильное меню">{nav}<a href="{base}kontakty/index.html">Контакты</a><a href="{account}">Личный кабинет</a></nav>
      </details></div>
    </div></header>'''

def footer(base):
    return f'''<footer class="lv-footer"><div class="lv-wrap lv-foot-grid">
    <div>{brand(base+'index.html')}<p>Благотворительный магазин<br>организации «Великан»</p></div>
    <div><h2>Магазин</h2><a href="{base}catalog/index.html">Каталог моделей</a><a href="{base}dostavka/index.html">Доставка и оплата</a><a href="{account}">Личный кабинет</a></div>
    <div><h2>О проекте</h2><a href="{base}onas/index.html">О магазине</a><a href="https://velikan.info/">Организация «Великан»</a><a href="{order}">Заказать по меркам</a></div>
    <div><h2>Контакты</h2><a href="tel:+79219472363">+7 (921) 947-23-63</a><a href="mailto:shop@velikan.info">shop@velikan.info</a><a href="{base}kontakty/index.html">Адрес и связь</a></div>
    </div><p class="lv-wrap lv-credit"><strong>Сделано <a href="https://dl71.ru/">DIGITAL LIFE</a> с&nbsp;❤️</strong></p></footer>'''

def services():
    links = [('ruler','Парик по меркам','Индивидуальный подбор','#lv-fit'),('box','Доставка по России','Получение в пунктах СДЭК','dostavka/index.html'),('chat','Связаться с нами','Адрес и контакты магазина','kontakty/index.html')]
    return '<div class="lv-services">' + ''.join(f'<a href="{u}"><span class="lv-service-icon">{icon(i)}</span><span><strong>{t}</strong><small>{d}</small></span><i>{icon("out")}</i></a>' for i,t,d,u in links) + '</div>'

def filters():
    opts=[('all','Все модели'),('short','Короткие'),('medium','Средние'),('long','Длинные')]
    return '<div class="lv-controls" hidden><div class="lv-filters" role="group" aria-label="Длина волос">' + ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{txt}</button>' for k,txt in opts) + f'''</div>
    <label class="lv-search">{icon('search')}<input type="search" aria-label="Поиск по названию модели" placeholder="Найти модель"></label></div>'''

def catalogue(full=False):
    heading = '<h1>Каталог моделей</h1>' if full else '<h2>Каталог моделей</h2>'
    return f'''<section class="lv-collection lv-wrap" id="lv-catalog" aria-label="Каталог моделей" data-page-size="{9 if full else 3}">
    <div class="lv-collection-head"><div>{heading}</div>{'' if full else '<a class="lv-text-link" href="catalog/index.html">Весь каталог '+icon('arrow')+'</a>'}</div>
    {filters()}<p class="lv-sr" aria-live="polite" data-results></p>
    <div class="lv-grid">{gen_cards()}</div><p class="lv-empty" hidden>По вашему запросу моделей нет. Попробуйте изменить название или длину.</p>
    <button type="button" class="lv-more" hidden>Показать ещё модели {icon('down')}</button>
    </section>{gen_dialog()}'''

def homepage():
    return f'''<div class="lv-wrap lv-hero-wrap"><section class="lv-hero" aria-labelledby="lv-title">
    <div class="lv-hero-copy"><p class="lv-kicker"><span></span>Благотворительный магазин</p>
    <h1 id="lv-title">Натуральные <em>парики</em></h1>
    <p class="lv-intro">Выберите готовую модель или закажите парик по&nbsp;своим меркам с подбором оттенка волос.</p>
    <div class="lv-hero-actions"><a class="lv-button" href="#lv-catalog">Смотреть модели {icon('arrow')}</a><a href="#lv-fit" class="lv-text-link">Заказать по меркам {icon('out')}</a></div></div>
    <picture class="lv-cover"><source media="(max-width: 750px)" srcset="assets/img/atelier-small.webp"><img width="1500" height="1000" fetchpriority="high" src="assets/img/atelier.webp" alt="Каштановый парик на портновской подставке. Иллюстрация мастерской."></picture>
    </section>{services()}</div>
    {catalogue()}
    <section class="lv-fit lv-wrap" id="lv-fit"><div class="lv-fit-image"><img loading="lazy" width="720" height="540" src="assets/img/project.webp" alt="Подбор парика. Кадр из видео проекта «Добрый парик»."></div>
    <div class="lv-fit-copy"><p class="lv-kicker"><span></span>Индивидуальный заказ</p><h2>Парик <em>по вашим меркам</em></h2>
    <p>Укажите пожелания к длине и оттенку в заявке. Если хотите использовать собственные волосы, для этого есть отдельная форма.</p>
    <a class="lv-button" href="{order}">Заявка на парик {icon('arrow')}</a><a class="lv-text-link" href="{own}">Парик из своих волос {icon('out')}</a></div></section>'''

def write_page(path,title,description,body):
    base = pages if path == '404' else '../'*len(path.split('/')) if path else ''
    # The same catalogue fragment is present at the homepage and both catalogue URLs.
    if path in ('catalog', 'catalog/meditsinskie_tovary'):
        body = body.replace('href="catalog/item/', f'href="{base}catalog/item/')
    notice = f'''<div class="lv-cart-notice" data-cart-notice hidden><span data-cart-feedback></span><a href="{base}{basket_path}/index.html">Перейти в корзину</a><button type="button" data-dismiss-notice aria-label="Закрыть уведомление">×</button></div><span class="lv-sr" role="status" aria-atomic="true" data-cart-live></span>'''
    inner = header(base,path) + f'<main id="lv-content">{body}</main>' + footer(base) + notice
    inner = re.sub(r'((?:href|src|srcset|poster)=")assets/',r'\g<1>'+base+'assets/',inner)
    inner = re.sub(r'(,\s*)assets/',r'\g<1>'+base+'assets/',inner)
    url = pages + ('404.html' if path == '404' else path+'/' if path else '')
    canonical = live + (path+'/' if path else '')
    canonical_tag = '' if path == '404' else f'<link rel="canonical" href="{canonical}">'
    is_detail=path.startswith('catalog/item/')
    product=next((p for p in products if 'catalog/item/'+p['id']==path),None)
    thumb=pages+versioned_asset(f'og/{product["productId"]}.png' if product else 'og/store.png')
    css = ['fonts','shop']
    js = ['shop','cart']
    if path == basket_path:
        css.append('cart')
    if not path or path.startswith('catalog') and not is_detail:
        css.append('gallery')
        js.insert(0,'gallery')
    if is_detail:
        css.append('detail')
        js.append('detail')
    if path in ('onas','dostavka','kontakty','404'):
        css.append('info')
    def asset_url(filename):
        return base+versioned_asset(filename)
    headcss=''.join(f'<link rel="stylesheet" href="{asset_url(name+".css")}">' for name in css)
    scripts=''.join(f'<script defer src="{asset_url(name+".js")}"></script>' for name in js)
    schema = {
        '@context':'https://schema.org','@type':'WebPage','inLanguage':'ru','url':url,
        'name':title,'description':description,
        'isPartOf':{'@type':'WebSite','name':'Лавка Великана','url':pages}
    }
    document = f'''<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description,quote=True)}"><meta name="robots" content="noindex,follow">
{canonical_tag}<meta name="theme-color" content="#fbf8f2">
<meta property="og:type" content="website"><meta property="og:site_name" content="Лавка Великана"><meta property="og:locale" content="ru_RU">
<meta property="og:title" content="{escape(title,quote=True)}"><meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{thumb}"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{escape(title,quote=True)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title,quote=True)}"><meta name="twitter:description" content="{escape(description,quote=True)}"><meta name="twitter:image" content="{thumb}">
<link rel="icon" type="image/png" sizes="128x128" href="{asset_url('img/favicon.png')}"><link rel="icon" type="image/svg+xml" href="{asset_url('brand/mark.svg')}"><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>{headcss}{scripts}</head>
<body class="lv-page"><div class="lavka" data-site-root="{base or './'}">{inner}</div><script id="lv-cart-data" type="application/json">{cart_json}</script></body></html>'''
    dst = site / '404.html' if path == '404' else site / path / 'index.html'
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_text('\n'.join(line.rstrip() for line in document.splitlines())+'\n', encoding='utf-8', newline='\n')

if __name__ == '__main__':
    write_page('', 'Лавка Великана — благотворительный магазин натуральных париков', 'Готовые модели и парики по индивидуальным меркам. Фотографии, характеристики, подбор длины и оттенка, доставка по России.', homepage())
    for path in ['catalog','catalog/meditsinskie_tovary']:
        write_page(path,'Каталог париков — Лавка Великана','Девять моделей натуральных париков. Выберите длину, сравните фотографии и характеристики.',catalogue(True))
    build_detail(write_page,products)
    build_info(write_page)
    write_page(basket_path,'Корзина — Лавка Великана','Выбранные модели, количество, стоимость и письмо с заказом в магазин.',cart_body())
    # Pages serves this document for missing URLs at any depth.
    missing = '<section class="lv-info"><header class="lvi-heading"><h1>Страница не найдена</h1><p>Откройте каталог, чтобы выбрать модель парика.</p><a class="lv-button" href="catalog/index.html">К моделям</a></header></section>'
    write_page('404', 'Страница не найдена — Лавка Великана','Вернуться в каталог магазина.',missing.replace('href="catalog/',f'href="{pages}catalog/'))
