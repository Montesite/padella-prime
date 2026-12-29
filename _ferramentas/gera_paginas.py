import os, re
from PIL import Image
R = '/home/ramal421/sites claude/padella-prime/'
APP = 'https://prefiro.link/padellaprimemarmitaria'
WA = 'https://wa.me/5511940154474'
IG = 'https://www.instagram.com/padellaprimemarmitaria'
SITE = 'https://www.padellaprime.com.br/'

SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-wa" viewBox="0 0 24 24"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.700.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.2-.3-.3-.6-.4zM12 21.8c-1.8 0-3.500-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4c-1-1.6-1.5-3.4-1.5-5.2C2.2 6.6 6.6 2.200 12 2.200c2.600 0 5.100 1 6.900 2.900 1.800 1.800 2.900 4.300 2.900 6.900 0 5.400-4.400 9.800-9.800 9.800zm8.4-18.2C18.2 1.3 15.2 0 12 0 5.4 0 0 5.4 0 12c0 2.1.6 4.2 1.6 6L0 24l6.2-1.6c1.8 1 3.8 1.5 5.8 1.5 6.6 0 12-5.4 12-12 0-3.2-1.2-6.2-3.6-8.3z"/></symbol>
  <symbol id="i-carrinho" viewBox="0 0 24 24"><circle pathLength="1" cx="8" cy="20.5" r="1.3"/><circle pathLength="1" cx="18" cy="20.5" r="1.3"/><path pathLength="1" d="M1.5 2.5h3l2.6 12.2a2 2 0 0 0 2 1.6h9.2a2 2 0 0 0 2-1.6l1.7-8.2H5.6"/></symbol>
  <symbol id="i-floco" viewBox="0 0 24 24"><path pathLength="1" d="M12 2v20M3.3 7l17.4 10M3.3 17 20.7 7"/><path pathLength="1" d="m9 4 3 3 3-3M9 20l3-3 3 3M3.6 10.6 6.3 12l-.9 3M20.4 10.6 17.7 12l.9 3M5.4 9 6.3 12M18.6 9l-.9 3"/></symbol>
  <symbol id="i-folha" viewBox="0 0 24 24"><path pathLength="1" d="M12 22V11"/><path pathLength="1" d="M12 11C12 6 8.5 3 3.5 3 3.5 8 7 11 12 11z"/><path pathLength="1" d="M12 14c0-5 3.5-8 8.5-8 0 5-3.5 8-8.5 8z"/></symbol>
  <symbol id="i-panela" viewBox="0 0 24 24"><path d="M4 10h16v7a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z"/><path d="M2 10h20M9 7h6M12 7V5M8 4.5c0-1 1-1.500 1-2.5M12 4c0-1 1-1.5 1-2.500M16 4.5c0-1 1-1.5 1-2.5"/></symbol>
  <symbol id="i-chapeu" viewBox="0 0 24 24"><path pathLength="1" d="M17 21a1 1 0 0 0 1-1v-5.4a1 1 0 0 1 .6-.9 4 4 0 0 0-2.2-7.6 5 5 0 0 0-8.8 0 4 4 0 0 0-2.2 7.6 1 1 0 0 1 .6.9V20a1 1 0 0 0 1 1z"/><path pathLength="1" d="M6 17h12"/></symbol>
  <symbol id="i-coracao" viewBox="0 0 24 24"><path pathLength="1" d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/></symbol>
  <symbol id="i-micro" viewBox="0 0 24 24"><rect pathLength="1" x="2" y="4.5" width="20" height="15" rx="2"/><rect pathLength="1" x="5" y="7.5" width="10" height="9" rx="1"/><path pathLength="1" d="M18.500 8v.01M18.5 11v.01M17.5 15.5h2M7 20v1.5M17 20v1.5"/></symbol>
  <symbol id="i-talher" viewBox="0 0 24 24"><path pathLength="1" d="M5 2v7a2 2 0 0 0 2 2h0a2 2 0 0 0 2-2V2M7 2v20"/><path pathLength="1" d="M18 22V2c-2.5 1-4 3.5-4 7v4h4"/></symbol>
  <symbol id="i-chev" viewBox="0 0 24 24"><path d="m9 18 6-6-6-6"/></symbol>
  <symbol id="i-coracao-mao" viewBox="0 0 24 24"><path pathLength="1" d="M12 20c-4-3-8-6-8-10a4 4 0 0 1 8-1 4 4 0 0 1 8 1c0 4-4 7-8 10z"/></symbol>
  <symbol id="i-insta" viewBox="0 0 24 24"><rect x="2.5" y="2.5" width="19" height="19" rx="5"/><circle cx="12" cy="12" r="4.2"/><path d="M17.5 6.5h.01"/></symbol>
  <symbol id="i-app" viewBox="0 0 24 24"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10.5 18.5h3"/><path d="M9.5 9.5l2 2 3.5-3.5"/></symbol>
  <symbol id="i-pino" viewBox="0 0 24 24"><path d="M20 10c0 5-5.5 10.2-7.4 11.8a1 1 0 0 1-1.2 0C9.5 20.2 4 15 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></symbol>
  <symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
  <symbol id="i-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></symbol>
</svg>'''
SPRITE = re.sub(r'(\d)\.(\d)00', r'\1.\2', SPRITE)  # limpa zeros acidentais

def ico(i, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{i}"/></svg>'
def chev():
    return ico('chev', 'ico chev')
def wa_ico():
    return ico('wa', 'ico ico-fill')

def header(pagina):
    def link(href, txt, chave):
        cur = ' aria-current="page"' if chave == pagina else ''
        return f'<a href="{href}"{cur}>{txt}</a>'
    base = '' if pagina == 'inicio' else 'index.html'
    links = [
        (base + '#inicio' if base else '#inicio', 'Início', 'inicio'),
        (base + '#marmitas', 'Nossas Marmitas', 'marmitas'),
        (base + '#kits', 'Kits e Combos', 'kits'),
        (base + '#como-funciona', 'Como Funciona', 'como'),
        ('historia.html', 'Nossa História', 'historia'),
        (base + '#contato', 'Contato', 'contato'),
    ]
    nav = '\n      '.join(link(h, t, k) for h, t, k in links)
    gav = '\n    '.join(link(h, t, k) for h, t, k in links)
    return f'''<header class="topo" id="topo">
  <div class="wrap">
    <a class="marca" href="{base or '#inicio'}" aria-label="Padella Prime, início">
      <img src="assets/img/logo.webp" alt="Padella Prime" width="358" height="440">
    </a>
    <nav class="nav" aria-label="Principal">
      {nav}
    </nav>
    <a class="btn-pedido" href="{APP}" target="_blank" rel="noopener" data-track="app_header">
      {ico('carrinho')}<span>Peça agora<br>pelo nosso App</span>
    </a>
    <button class="menu-btn" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="gaveta">{ico('menu')}</button>
  </div>
</header>

<div class="gaveta" id="gaveta" aria-hidden="true">
  <div class="gaveta-fundo" data-fecha></div>
  <div class="gaveta-painel" role="dialog" aria-modal="true" aria-label="Menu">
    <button class="fechar" type="button" aria-label="Fechar menu" data-fecha>{ico('x')}</button>
    {gav}
    <a class="btn btn-laranja" href="{APP}" target="_blank" rel="noopener" data-track="app_menu">{ico('carrinho')}Peça pelo nosso App</a>
    <a class="btn btn-verde" href="{WA}" target="_blank" rel="noopener" data-track="whatsapp_menu">{wa_ico()}Fale no WhatsApp</a>
  </div>
</div>'''

FOOTER = f'''<footer class="rodape" id="contato">
  <div class="wrap">
    <div class="rodape-linha">
      <div class="rodape-marca">
        <img src="assets/img/logo.webp" alt="Padella Prime" width="358" height="440" loading="lazy">
        <p>Comida de verdade. Na sua rotina.</p>
      </div>
      <a class="rodape-item" href="{WA}" target="_blank" rel="noopener" data-track="whatsapp_rodape">{wa_ico()}<div><strong>(11) 94015-4474</strong><span>Fale conosco</span></div></a>
      <a class="rodape-item" href="{IG}" target="_blank" rel="noopener" data-track="instagram_rodape">{ico('insta')}<div><strong>@padellaprimemarmitaria</strong><span>Acompanhe nossas novidades</span></div></a>
      <a class="rodape-item" href="{APP}" target="_blank" rel="noopener" data-track="app_rodape">{ico('app')}<div><strong>Aplicativo</strong><span>Faça seu pedido</span></div></a>
      <div class="rodape-item">{ico('pino')}<div><strong>Vila Amália, São Paulo/SP</strong><span>Seg. a sex., 8h às 16h</span></div></div>
      <!-- PENDENTE: a prévia do PDF mostra "Entrega em toda a região" e "Retirada na nossa cozinha"; trocar quando o cliente confirmar área de entrega e retirada -->
    </div>
    <p class="creditos">© <span id="ano">2026</span> Padella Prime Marmitaria. CNPJ 49.116.642/0001-40. Rua Francisco de Oliveira Braga, Vila Amália, São Paulo/SP, CEP 03659-090. padellaprime.oficial@gmail.com</p>
  </div>
</footer>

<div id="montesite-footer-badge"></div>
<script async src="https://api.montesite.com.br/functions/v1/get-footer-iframe"></script>

<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chamar a Padella Prime no WhatsApp" data-track="whatsapp_flutuante"><svg aria-hidden="true"><use href="#i-wa"/></svg></a>

<!-- PENDENTE: Google Analytics 4 e Meta Pixel (faltam os IDs e o aviso de consentimento). Os cliques já vão para o window.dataLayer pelos atributos data-track. -->
<script src="assets/js/site.js?v=4" defer></script>
</body>
</html>
'''

def head(title, desc, canon, extra=''):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#FAF5EC">
<!-- PENDENTE: domínio real (placeholder www.padellaprime.com.br em canonical, og, JSON-LD, sitemap e robots) -->
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Padella Prime Marmitaria">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}assets/img/og-padella.jpg">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="672">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}assets/img/og-padella.jpg">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/youngserif-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/figtree-400.woff2" as="font" type="font/woff2" crossorigin>
{extra}<link rel="stylesheet" href="assets/css/site.css?v=5">
<script>document.documentElement.classList.add('js')</script>
<script async src="https://montesite.com.br/analytics.js" data-id="G-J7JV598ZLH"></script>
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
{SPRITE}
'''

JSONLD = f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"FoodEstablishment","name":"Padella Prime Marmitaria",
"description":"Marmitas ultracongeladas com sabor caseiro, em São Paulo/SP.","url":"{SITE}",
"image":"{SITE}assets/img/og-padella.jpg","logo":"{SITE}logo.png","telephone":"+55-11-94015-4474",
"email":"padellaprime.oficial@gmail.com","foundingDate":"2016",
"address":{{"@type":"PostalAddress","streetAddress":"Rua Francisco de Oliveira Braga","addressLocality":"São Paulo","addressRegion":"SP","postalCode":"03659-090","addressCountry":"BR"}},
"openingHoursSpecification":[{{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"16:00"}}],
"sameAs":["{IG}","https://www.facebook.com/PadellaPrimeMarmitaria","{APP}"]}}
</script>
<link rel="preload" href="assets/img/hero-carne-desfiada.webp" as="image" fetchpriority="high">
'''

cats = [('cat-carnes', 'Carnes', 'Marmita de carne desfiada com abóbora e brócolis'),
        ('cat-frangos', 'Frangos', 'Marmita de frango empanado com purê'),
        ('cat-tradicionais', 'Tradicionais', 'Marmita de feijão preto com couve, farofa e carne'),
        ('cat-saudaveis', 'Saudáveis', 'Marmita de frango desfiado com abóbora e vagem'),
        ('cat-especiais', 'Especiais', 'Marmita com batata palha e tomate-cereja')]
cards = '\n'.join(f'''        <li><a class="card" href="{APP}" target="_blank" rel="noopener" data-track="categoria_{n.lower()}"><img src="assets/img/{f}.webp" alt="{a}" width="720" height="540" loading="lazy"><span>{n}{ico('chev')}</span></a></li>''' for f, n, a in cats)

deps = [('Márcia Bueno','Uma delícia, já indiquei para a vizinha. E olha que sou chata pra comer!'),
('Mariana Rodrigues','Pessoal, quero agradecer muito pela refeição, estava uma delícia e vocês tiveram todo o cuidado de preparar como eu pedi. Amei o feijão, gente! Muito obrigada novamente.'),
('Wanda Oliveira','Preciso falar, a hora que aqueci a marmita com bacalhau fez um sucesso tremendo aqui no refeitório, sem contar que estava uma delícia. Parabéns meninas da cozinha, arrasaram, tudo primoroso!'),
('Márcia Landmark','Meu Deus! Minha Nossa Senhora! O que é aquela tortinha? Maravilhosa!!! Amei!!!'),
('Cris Aragon','Aquela costela com barbecue estava divina. Além das comidas deliciosas, vocês têm pronto atendimento, cumprem horários e também alteram as misturas quando pedimos.'),
('Natália','Me apaixonei pela comida.'),
('Tania','Bom dia minha linda! Adoro os pratos servidos aí, bem gostoso e no capricho.'),
('Lu Araújo','Gente maravilhosa a marmita, Deus abençoe vocês. Parabéns, muito bom!'),
('Adriana Bittar','Hoje, almoçamos a berinjela! Estava bem gostosa e caprichada. Fazia tempo que a gente não pedia!'),
('Barbara Borda','Está muito gostoso esse fricassê. Parabéns, arrasou!'),
('Ione Barbosa Da Cruz','Gostei de conhecer vocês, muito sucesso! A torta estava maravilhosa.'),
('Cecília Giangi','Vem de parmegiana com 2 queijos! Estava uma delícia!'),
('Cristina','Olha, vocês estão de parabéns! Adorei a comida.'),
('Solange','Só pra agradecer o almoço do natal, estava tudo maravilhoso! E um feliz ano pra vocês, com muita saúde.'),
('Claudio Ciccotti Júnior','Parabéns para vocês e para o motoboy também.'),
('Danilo Alves','Rafa, top a marmita hein. Gostei!')]
parede = '\n'.join(f'        <figure class="recado"><blockquote>“{t}”</blockquote><figcaption>{n}</figcaption></figure>' for n, t in deps)

fotos = [('freezer-prateleira','Marmitas organizadas nas bandejas do freezer'),('etiquetas-inox','Marmitas com a cinta laranja da Padella Prime sobre a bancada'),
('ultracongelador-30','Marmita diante do painel do ultracongelador'),('etiquetas-bandeja','Marmitas etiquetadas organizadas na bandeja'),
('frango-limao','Marmita de frango grelhado com limão, cenoura e brócolis'),('panquecas-penne','Marmitas de panqueca ao sugo e de penne com almôndegas'),
('grao-de-bico-2','Marmita de carne desfiada com couve e grão-de-bico'),('bandeja-perspectiva','Bandeja com marmitas variadas'),
('producao-bandeja','Bandeja com várias marmitas prontas'),('frango-desfiado','Marmita de frango desfiado com purê, cenoura e vagem'),
('carne-panela','Marmita de carne de panela com batata e farofa'),('bolinho-ervilha','Marmita com bolinhos, cenoura, ervilha e purê')]
def dim(f):
    return Image.open(R + f'assets/img/{f}.webp').size

ESTRELAS = '<div class="estrelas" aria-label="5 estrelas">' + ''.join('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.5L12 17.3l-5.9 3.2 1.3-6.5L2.5 9.4l6.6-.8z"/></svg>' for _ in range(5)) + '</div>'
escolhidos = ['Márcia Bueno','Wanda Oliveira','Cris Aragon','Mariana Rodrigues','Natália','Adriana Bittar','Cecília Giangi','Ione Barbosa Da Cruz']
dd = dict(deps)
dep_cards = '\n'.join(f'        <figure class="dep-card">{ESTRELAS}<blockquote>“{dd[n]}”</blockquote><figcaption>{n}</figcaption></figure>' for n in escolhidos)
cozinha = '\n'.join(f'        <li><img src="assets/img/{f}.webp" alt="{a}" width="{dim(f)[0]}" height="{dim(f)[1]}" loading="lazy"></li>' for f, a in fotos)

import json
NOVAS = json.load(open(R + '_ferramentas/novas.json'))
NV = {n: (a, w, h) for n, a, (w, h) in NOVAS}
def nimg(n, extra=''):
    a, w, h = NV[n]
    return f'<img src="assets/img/novas/{n}.webp" alt="{a}" width="{w}" height="{h}" loading="lazy"{extra}>'
RAIL_HOME = ['bandeja-variada-2','frango-agridoce','feijoada-prato','parmegiana-pure','quinoa-frango','carne-panela-farofa',
  'frango-acebolado','lasanha-brocolis','linguica-ovo','carne-desfiada-pure','sobrecoxa-couve','peixe-ovo','empanado-penne',
  'omelete-couve','carne-moida-abobrinha','panqueca-vagem','frango-abobrinha','caldo-verde','creme-abobora','cozinha-producao']
def cat(n):
    if n.startswith(('doces', 'bolo', 'sobremesa')): return 'doces'
    if n in ('caldo-verde', 'creme-abobora'): return 'caldos'
    if n in ('cozinha-producao', 'equipe-cozinha', 'bandeja-variada-2', 'travessa-evento'): return 'cozinha'
    return 'marmitas'
# ordem: intercala categorias para a primeira tela ficar variada
_ord = sorted(NOVAS, key=lambda x: (['marmitas','cozinha','caldos','doces'].index(cat(x[0])), x[0]))
_grupos = {}
for x in _ord: _grupos.setdefault(cat(x[0]), []).append(x)
_mix = []
while any(_grupos.values()):
    for k in ['marmitas', 'marmitas', 'doces', 'cozinha', 'marmitas', 'caldos']:
        if _grupos.get(k): _mix.append(_grupos[k].pop(0))
galeria_home = '\n'.join(f'        <li data-cat="{cat(n)}"><button type="button" class="foto" aria-label="Ampliar: {a}">{nimg(n)}</button></li>' for n, a, wh in _mix)

INDEX = head('Padella Prime Marmitaria | Marmitas ultracongeladas em São Paulo',
             'Marmitas ultracongeladas com sabor caseiro. Comida de verdade, sempre pronta para você. Peça pelo nosso app ou fale no WhatsApp.',
             SITE, JSONLD) + header('inicio') + f'''

<main id="conteudo">

  <section class="hero" id="inicio" aria-labelledby="titulo-hero">
    <div class="hero-foto"><img src="assets/img/hero-carne-desfiada.webp" alt="Marmitas da Padella Prime com carne desfiada, abóbora e brócolis sobre mesa de madeira" width="720" height="1280" fetchpriority="high"></div>
    <p class="mao" aria-hidden="true">Comida<br>de verdade{ico('coracao-mao')}</p>
    <div class="wrap">
      <div class="hero-texto">
        <p class="eyebrow">Marmitas ultracongeladas</p>
        <h1 id="titulo-hero"><span class="l1">Sua rotina</span> <span class="laranja">mais leve.</span></h1>
        <p class="hero-sub">Comida de verdade, sempre pronta para você.</p>
        <ul class="hero-selos">
          <li><span class="circ">{ico('floco')}</span>Ultracongeladas<br>mantêm o sabor</li>
          <li><span class="circ">{ico('folha')}</span>Ingredientes<br>selecionados</li>
          <li><span class="circ">{ico('panela')}</span>Práticas<br>e deliciosas</li>
        </ul>
        <div class="hero-acoes">
          <a class="btn btn-laranja" href="#marmitas" data-track="marmitas_hero">Conheça nossas marmitas{chev()}</a>
          <a class="btn btn-ouro" href="{WA}" target="_blank" rel="noopener" data-track="whatsapp_hero">{wa_ico()}Fale no WhatsApp</a>
        </div>
      </div>
    </div>
  </section>

  <section class="beneficios" aria-label="Diferenciais">
    <ul class="wrap desenha">
      <li>{ico('folha')}<div><h3>Variedade<br>de sabores</h3><p>Opções de carnes, frangos e vegetarianas</p></div></li>
      <li>{ico('chapeu')}<div><h3>Qualidade<br>em cada detalhe</h3><p>Ingredientes frescos e selecionados</p></div></li>
      <li>{ico('coracao')}<div><h3>Mais praticidade<br>no seu dia a dia</h3><p>Refeições prontas em poucos minutos</p></div></li>
      <li>{ico('floco')}<div><h3>Ultracongeladas<br>preservam o sabor</h3><p>Segurança e praticidade por mais tempo</p></div></li>
    </ul>
  </section>

  <section class="marmitas" id="marmitas" aria-labelledby="titulo-marmitas">
    <div class="wrap">
      <div class="cab">
        <div>
          <h2 id="titulo-marmitas">Nossas <span class="laranja">Marmitas</span></h2>
          <p class="eyebrow">Refeições completas, nutritivas e deliciosas</p>
        </div>
        <a class="btn btn-laranja" href="{APP}" target="_blank" rel="noopener" data-track="app_sabores">Ver todos os sabores{chev()}</a>
      </div>
      <!-- PENDENTE: categorias seguem a prévia do PDF; validar com o cliente se batem com o cardápio do app -->
      <ul class="cards cascata">
{cards}
      </ul>
    </div>
  </section>

  <section class="linhas" aria-labelledby="titulo-linhas">
    <div class="wrap">
      <div class="linhas-texto sobe">
        <h2 id="titulo-linhas">Do seu <span class="laranja">jeito</span></h2>
        <p class="eyebrow">Linhas e porções para cada rotina</p>
        <p>Escolha a linha que combina com você e a porção certa para a sua fome. Está tudo indicado na etiqueta de cada marmita.</p>
        <a class="btn btn-laranja" href="{APP}" target="_blank" rel="noopener" data-track="app_linhas">Escolher no App{chev()}</a>
      </div>
      <dl class="etiqueta cola" aria-label="Linhas e porções, como na etiqueta da embalagem">
        <img src="assets/img/logo.webp" alt="" width="358" height="440" class="etiqueta-logo">
        <p class="etiqueta-lema">Um novo conceito de comida saudável!</p>
        <div>
          <dt>Porções</dt>
          <dd class="pesos"><span>200g</span><span>300g</span><span>400g</span></dd>
        </div>
        <div>
          <dt>Linhas</dt>
          <dd class="caixas"><span><i></i>Fit</span><span><i></i>Low carb</span><span><i></i>Vegetariana</span><span><i></i>Gourmet</span></dd>
        </div>
      </dl>
      <figure class="linhas-foto sobe"><img src="assets/img/etiquetas-bandeja.webp" alt="Marmitas da Padella Prime com a etiqueta laranja indicando porção e linha" width="675" height="900" loading="lazy"></figure>
    </div>
  </section>

  <section class="kits" id="kits" aria-labelledby="titulo-kits">
    <div class="kits-foto"><img src="assets/img/producao-variedade.webp" alt="Marmitas variadas da Padella Prime lado a lado" width="750" height="1000" loading="lazy"></div>
    <div class="wrap">
      <div class="kits-texto sobe">
        <h2 id="titulo-kits">Kits e <span class="laranja">Combos</span></h2>
        <p class="linha1">Seu freezer cheio. Sua semana resolvida.</p>
        <p class="linha2">Escolha seus pratos favoritos e tenha refeições deliciosas sempre à mão.</p>
        <!-- PENDENTE: kits e condições em vigor (cliente vai validar) -->
        <a class="btn btn-laranja" href="{APP}" target="_blank" rel="noopener" data-track="app_kits">Conheça nossos kits{chev()}</a>
      </div>
      <p class="mao" aria-hidden="true">Praticidade<br>todos os dias{ico('coracao-mao')}</p>
    </div>
  </section>

  <section class="como" id="como-funciona" aria-labelledby="titulo-como">
    <div class="wrap">
      <div class="cab">
        <div>
          <h2 id="titulo-como">Como funciona</h2>
          <p class="eyebrow">É muito simples ter Padella Prime sempre com você</p>
        </div>
      </div>
      <ol class="passos desenha">
        <li class="passo"><span class="num">1</span>{ico('carrinho')}<p>Escolha<br>suas marmitas<br>no nosso App</p></li>
        <li class="passo"><span class="num">2</span>{ico('floco')}<p>Receba em casa<br>ou retire conforme<br>disponibilidade</p></li>
        <li class="passo"><span class="num">3</span>{ico('micro')}<p>Aqueça seguindo<br>as instruções<br>do produto</p></li>
        <li class="passo"><span class="num">4</span>{ico('talher')}<p><strong>Pronto!</strong>É só saborear</p></li>
      </ol>
    </div>
  </section>

  <section class="depoimentos" id="depoimentos" aria-labelledby="titulo-dep">
    <div class="wrap">
      <div class="cab">
        <div>
          <h2 id="titulo-dep">O que dizem <span class="laranja">nossos clientes</span></h2>
          <p class="eyebrow">Mensagens reais de quem já provou</p>
        </div>
        <div class="setas">
          <button type="button" aria-label="Depoimentos anteriores" data-rail="dep" data-dir="-1">{ico('chev')}</button>
          <button type="button" aria-label="Próximos depoimentos" data-rail="dep" data-dir="1">{ico('chev')}</button>
        </div>
      </div>
      <div class="rail dep-rail" id="rail-dep" tabindex="0" aria-label="Depoimentos de clientes">
{dep_cards}
      </div>
      <a class="link-todos" href="historia.html#depoimentos">Ver todos os depoimentos{chev()}</a>
    </div>
  </section>

  <section class="historia" id="historia" aria-labelledby="titulo-historia">
    <div class="historia-foto"><img src="assets/img/equipe.webp" alt="Duas integrantes da equipe Padella Prime sorrindo, com lenço na cabeça e camiseta da marca" width="1400" height="1050" loading="lazy"></div>
    <div class="wrap">
      <div class="historia-texto sobe">
        <h2 id="titulo-historia">Nossa <span class="laranja">História</span></h2>
        <p class="eyebrow">Mais que marmitas, uma história de família</p>
        <p>A Padella Prime nasceu do amor pela cozinha e da vontade de levar comida de verdade para facilitar o dia a dia das pessoas. Aqui, cada marmita é feita com cuidado, ingredientes selecionados e muito carinho.</p>
        <a class="btn btn-laranja" href="historia.html" data-track="historia">Conheça a nossa história{chev()}</a>
      </div>
      <p class="mao" aria-hidden="true">Feita<br>com amor{ico('coracao-mao')}</p>
    </div>
  </section>

  <section class="galeria-sec" id="galeria" aria-labelledby="titulo-galeria">
    <div class="wrap">
      <div class="cab">
        <div>
          <h2 id="titulo-galeria">Nossa <span class="laranja">galeria</span></h2>
          <p class="eyebrow">Direto da nossa cozinha para você</p>
        </div>
        <a class="btn btn-laranja" href="{IG}" target="_blank" rel="noopener" data-track="instagram_galeria">{ico('insta')}Siga no Instagram</a>
      </div>
      <div class="filtros" role="group" aria-label="Filtrar fotos">
        <button type="button" class="ativo" data-filtro="todas" aria-pressed="true">Todas</button>
        <button type="button" data-filtro="marmitas" aria-pressed="false">Marmitas</button>
        <button type="button" data-filtro="caldos" aria-pressed="false">Caldos</button>
        <button type="button" data-filtro="doces" aria-pressed="false">Doces</button>
        <button type="button" data-filtro="cozinha" aria-pressed="false">Nossa cozinha</button>
      </div>
      <ul class="galeria-grade" id="galeria-grade">
{galeria_home}
      </ul>
      <div class="galeria-mais"><button type="button" class="btn btn-verde" id="ver-mais">Ver mais fotos</button></div>
    </div>
  </section>

  <dialog class="lightbox" id="lightbox" aria-label="Foto ampliada">
    <button type="button" class="lb-fechar" aria-label="Fechar">{ico('x')}</button>
    <button type="button" class="lb-nav lb-ant" aria-label="Foto anterior">{ico('chev')}</button>
    <figure><img src="" alt=""><figcaption></figcaption></figure>
    <button type="button" class="lb-nav lb-prox" aria-label="Próxima foto">{ico('chev')}</button>
  </dialog>

  <section class="doces" id="doces" aria-labelledby="titulo-doces">
    <div class="wrap">
      <div class="doces-fotos sobe">
        <figure class="d1">{nimg('doces-bandeja-2')}</figure>
        <figure class="d2">{nimg('bolo-pote-morango')}</figure>
        <figure class="d3">{nimg('doces-presente')}</figure>
        <figure class="d4">{nimg('sobremesa-taca')}</figure>
      </div>
      <div class="doces-texto sobe">
        <p class="mao" aria-hidden="true">Para adoçar<br>o seu dia{ico('coracao-mao')}</p>
        <h2 id="titulo-doces">Doces e <span class="laranja">Sobremesas</span></h2>
        <p class="eyebrow">Feitos com o mesmo carinho</p>
        <p>Brigadeiros, caixinhas para presente, bolos de pote e sobremesas na taça, feitos na nossa cozinha.</p>
        <!-- PENDENTE: confirmar com o cliente se os doces estão disponíveis no app ou só por encomenda -->
        <a class="btn btn-laranja" href="{WA}?text=Ol%C3%A1!%20Gostaria%20de%20saber%20sobre%20os%20doces." target="_blank" rel="noopener" data-track="whatsapp_doces">{wa_ico()}Pedir pelo WhatsApp</a>
      </div>
    </div>
  </section>

  <section class="empresas" aria-labelledby="titulo-empresas">
    <div class="empresas-foto">{nimg('cozinha-producao')}</div>
    <div class="wrap">
      <div class="empresas-texto sobe">
        <h2 id="titulo-empresas">Para sua <span class="laranja">empresa</span></h2>
        <p class="eyebrow">Alimentação corporativa e revenda</p>
        <p>Personalizamos de acordo com a quantidade de refeições, a frequência de fornecimento e a necessidade de cada operação.</p>
        <ul class="empresas-lista">
          <li><span class="circ">{ico('chapeu')}</span>Refeições para colaboradores</li>
          <li><span class="circ">{ico('carrinho')}</span>Revenda em mercados, padarias, empórios e condomínios</li>
          <li><span class="circ">{ico('talher')}</span>Cardápios personalizados</li>
        </ul>
        <a class="btn btn-laranja" href="{WA}?text=Ol%C3%A1!%20Gostaria%20de%20uma%20proposta%20para%20minha%20empresa." target="_blank" rel="noopener" data-track="whatsapp_empresas">{wa_ico()}Solicitar proposta</a>
      </div>
    </div>
  </section>

  <section class="duvidas" id="duvidas" aria-labelledby="titulo-duvidas">
    <div class="wrap">
      <div class="cab-col">
        <h2 id="titulo-duvidas">Dúvidas <span class="laranja">frequentes</span></h2>
        <p class="eyebrow">Tudo o que você precisa saber</p>
        <p class="duvidas-sub">Não achou sua resposta? Fale com a gente pelo WhatsApp.</p>
        <a class="btn btn-verde" href="{WA}" target="_blank" rel="noopener" data-track="whatsapp_duvidas">{wa_ico()}Fale no WhatsApp</a>
      </div>
      <div class="faq">
        <details>
          <summary>Como faço meu pedido?{ico('chev')}</summary>
          <p>Pelo nosso <a href="{APP}" target="_blank" rel="noopener" data-track="app_faq">aplicativo</a>, onde você escolhe as marmitas e finaliza a compra. Se preferir, chame no <a href="{WA}" target="_blank" rel="noopener" data-track="whatsapp_faq">WhatsApp (11) 94015-4474</a>.</p>
        </details>
        <details>
          <summary>Quais porções vocês têm?{ico('chev')}</summary>
          <p>As marmitas são feitas em porções de 200g, 300g e 400g.</p>
        </details>
        <details>
          <summary>Quais são as linhas de marmitas?{ico('chev')}</summary>
          <p>Trabalhamos com as linhas Fit, Low carb, Vegetariana e Gourmet.</p>
        </details>
        <details>
          <summary>Como conservar e aquecer?{ico('chev')}</summary>
          <!-- PENDENTE: validade, conservação e tempo de aquecimento oficiais do cliente -->
          <p>Siga as instruções de conservação e aquecimento indicadas no produto.</p>
        </details>
        <details>
          <summary>Vocês entregam ou eu retiro?{ico('chev')}</summary>
          <!-- PENDENTE: área de entrega e condições de retirada confirmadas pelo cliente -->
          <p>Você recebe ou retira conforme a disponibilidade. Consulte as opções no aplicativo ou pelo WhatsApp.</p>
        </details>
        <details>
          <summary>Vocês atendem empresas?{ico('chev')}</summary>
          <p>Sim. Fornecemos refeições para colaboradores, revenda para mercados, padarias, empórios e condomínios, e cardápios personalizados.</p>
        </details>
        <details>
          <summary>Qual o horário de atendimento?{ico('chev')}</summary>
          <p>De segunda a sexta, das 8h às 16h.</p>
        </details>
      </div>
    </div>
  </section>

  <section class="final" aria-label="Caldos e pedido">
    <div class="wrap">
      <div class="caldos sobe">
        <div class="caldos-foto"><img src="assets/img/caldo.webp" alt="Caldo de abóbora com carne seca e pimenta" width="750" height="1000" loading="lazy"></div>
        <div>
          <small>Também temos</small>
          <h2>Caldos e Acompanhamentos</h2>
          <p>Para deixar suas refeições ainda mais completas.</p>
          <a class="btn btn-laranja" href="{APP}" target="_blank" rel="noopener" data-track="app_caldos">Ver mais opções{chev()}</a>
        </div>
      </div>
      <div class="pedido pincel">
        <h2>Faça seu pedido agora</h2>
        <div class="acoes">
          <a class="btn btn-verde" href="{WA}" target="_blank" rel="noopener" data-track="whatsapp_pedido">{wa_ico()}Fale no WhatsApp</a>
          <a class="btn btn-branco" href="{APP}" target="_blank" rel="noopener" data-track="app_pedido">{ico('carrinho')}Peça pelo nosso App</a>
        </div>
      </div>
    </div>
  </section>
</main>

''' + FOOTER

# ---------- página Nossa história ----------
gal = '\n'.join(f'        <li><img src="assets/img/{f}.webp" alt="{a}" width="{dim(f)[0]}" height="{dim(f)[1]}" loading="lazy"></li>' for f, a in fotos)
old_alts = re.findall(r'<li><img src="(images/galeria-\d+\.webp)" alt="([^"]*)" width="(\d+)" height="(\d+)"', open(R + '_bak/index-v2-cinta.html').read())
gal = '\n'.join(f'        <li>{nimg(n)}</li>' for n, a, wh in NOVAS if n not in ('equipe-cozinha',)) + '\n' + gal
gal += '\n' + '\n'.join(f'        <li><img src="{s}" alt="{a}" width="{w}" height="{h}" loading="lazy"></li>' for s, a, w, h in old_alts)

HIST = head('Nossa história | Padella Prime Marmitaria',
            'Desde 2016 levando comida de verdade para o dia a dia. Conheça a trajetória, a cozinha e quem faz a Padella Prime.',
            SITE + 'historia.html') + header('historia') + f'''

<main id="conteudo">
  <section class="pg-topo">
    <div class="wrap">
      <h1>Nossa <span class="laranja">História</span></h1>
      <p class="eyebrow">Mais que marmitas, uma história de família</p>
    </div>
  </section>

  <section class="pg-secao">
    <div class="wrap trajetoria">
      <img src="assets/img/equipe.webp" alt="Duas integrantes da equipe Padella Prime sorrindo, com lenço na cabeça e camiseta da marca" width="1400" height="1050">
      <div>
        <h2>Por trás de cada marmita, existe uma história</h2>
        <ol class="linha-tempo">
          <li><strong>2016</strong><span>O início</span><p>Nascemos com o propósito de oferecer alimentação de qualidade, unindo sabor, cuidado e compromisso em cada refeição.</p></li>
          <li><strong>2020</strong><span>A pausa</span><p>Com a chegada da pandemia, precisamos interromper nossas atividades por um período.</p></li>
          <li><strong>2021</strong><span>O recomeço</span><p>Retomamos com marmitas congeladas, atendimento a empresas e delivery, ainda em uma cozinha de casa.</p></li>
          <li><strong>Hoje</strong><span>Cozinha industrial</span><p>Uma cozinha industrial estruturada para atender com eficiência, qualidade e segurança, sem perder o sabor de comida caseira.</p></li>
        </ol>
      </div>
    </div>
  </section>

  <section class="pg-secao" style="background:var(--creme)">
    <div class="wrap">
      <h2>Bastidores</h2>
      <div class="videos">
        <figure class="bastidor">{nimg('equipe-cozinha')}</figure>
        <video controls preload="none" playsinline poster="images/videos/video-01-poster.webp" aria-label="Vídeo dos bastidores da cozinha, parte 1"><source src="images/videos/video-01.mp4" type="video/mp4"></video>
        <video controls preload="none" playsinline poster="images/videos/video-02-poster.webp" aria-label="Vídeo dos bastidores da cozinha, parte 2"><source src="images/videos/video-02.mp4" type="video/mp4"></video>
      </div>
    </div>
  </section>

  <section class="pg-secao" id="depoimentos">
    <div class="wrap">
      <h2>O que dizem sobre a gente</h2>
      <div class="parede">
{parede}
      </div>
    </div>
  </section>

  <section class="pg-secao" style="background:var(--creme)">
    <div class="wrap">
      <h2>Direto da nossa cozinha</h2>
      <ul class="galeria">
{gal}
      </ul>
    </div>
  </section>

  <section class="final" aria-label="Pedido">
    <div class="wrap" style="grid-template-columns:minmax(0,1fr)">
      <div class="pedido pincel">
        <h2>Faça seu pedido agora</h2>
        <div class="acoes">
          <a class="btn btn-verde" href="{WA}" target="_blank" rel="noopener" data-track="whatsapp_pedido">{wa_ico()}Fale no WhatsApp</a>
          <a class="btn btn-branco" href="{APP}" target="_blank" rel="noopener" data-track="app_pedido">{ico('carrinho')}Peça pelo nosso App</a>
        </div>
      </div>
    </div>
  </section>
</main>

''' + FOOTER

open(R + 'index.html', 'w').write(INDEX)
open(R + 'historia.html', 'w').write(HIST)
print('ok', len(INDEX), len(HIST), len(old_alts))
