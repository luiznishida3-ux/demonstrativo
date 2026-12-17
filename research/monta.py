import urllib.parse as u,json
I='assets/her-clinic/site/'
logo=open('logo_path.txt').read()
def wa(m): return 'https://wa.me/5519991358555?text='+u.quote(m)
AG=wa('Olá! Vim pelo site e gostaria de agendar uma avaliação.')
def img(n,w,h,alt,lazy=True): return f'<img src="{I}{n}.webp" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""}>'
G=[('Sobrancelhas, olhos e lábios',[('nano-brows',1000,548,'Sobrancelha com nanopigmentação fio a fio, em close'),('nano-lips',900,954,'Lábios após nanopigmentação, em close')],[('Her Nano Brows','Nanopigmentação fio a fio, que preenche falhas respeitando o sentido natural dos pelos.'),('Her Nano Lips','Nanopigmentação para os lábios.'),('Eyeliner',''),('Design de sobrancelhas','Her Brows: respeita o formato natural, a simetria e a harmonia do rosto.'),('Lash lifting','Curva os cílios naturais, sem extensões.'),('Despigmentação','')]),
('Pele',[('limpeza',900,1200,'Profissional de luvas rosa durante uma limpeza de pele')],[('Limpeza de Pele Premium','Um protocolo que vai além da extração.'),('Limpeza de pele coreana','Com peeling coreano, adaptada às necessidades da sua pele.'),('Limpeza de pele masculina','Remove cravos e impurezas e ajuda a controlar a oleosidade.')]),
('Rosto',[('sculptra',900,1200,'Paula Dotto, de máscara e luvas, durante um atendimento'),('ultraformer',720,960,'Equipamento Ultraformer MPT em uso na clínica')],[('Ultraformer MPT','Tecnologia voltada à flacidez e ao contorno do rosto.'),('Sculptra e Skinboosters','Combinados em protocolo por Paula Dotto.'),('Harmonização facial','')]),
('Corpo',[],[('Epilação a laser',''),('Massagens','')]),
('Saúde integrativa',[('nutricao',900,1200,'A nutricionista Julia Cáceres em consulta')],[('Acompanhamento nutricional','Com Julia Cáceres, pensado para a sua rotina, sem fórmulas prontas.'),('Exame genético Ciera','Disponível na clínica, com agendamento pela equipe.')])]
proc=''
for t,fs,its in G:
    f=''.join(f'<div class="prisma p{i+1}">{img(*x)}</div>' for i,x in enumerate(fs))
    # sem foto real publicada: a seção fica só com texto até a clínica enviar uma
    f=f'<div class="fotos n{len(fs)}">{f}</div>' if fs else '<!-- Foto pendente: nenhuma imagem pública de epilação a laser ou massagem foi localizada -->'
    li=''.join(f'<li><div><h4>{n}</h4>{f"<p>{d}</p>" if d else ""}</div><a href="{wa(f"Olá! Vim pelo site e gostaria de saber mais sobre {n}.")}" target="_blank" rel="noopener" aria-label="Perguntar sobre {n} no WhatsApp">Perguntar</a></li>' for n,d in its)
    proc+=f'<article class="grupo{"" if fs else " sem-foto"}">{f}<div class="lista sobe"><h3>{t}</h3><ul>{li}</ul></div></article>\n'
E=[('cinthia','Cinthia Dotto','Fundadora, fisioterapeuta e micropigmentadora',600,800),('paula','Paula Dotto','Farmacêutica esteta e integrativa, CRF 45836',600,800),('julia-caceres','Julia Cáceres','Nutricionista',460,613),('larissa','Larissa','Fisioterapeuta dermatofuncional',560,747),('julia','Júlia','Biomédica e designer de sobrancelhas',600,800),('leticia','Letícia','Esteticista facial e corporal, designer de sobrancelhas',600,800),('maria-helena','Maria Helena','Esteticista facial e corporal',600,800),('graziele','Graziele','Lash designer',600,800),('audrey','Audrey','Gerente comercial e administrativa',600,800),('marcella','Marcella','Recepcionista',560,747),('aguinaldo','Aguinaldo Guina','Manobrista',480,640),('zeza','Zeza','Auxiliar de limpeza',600,800)]
eq=''.join(f'<li class="sobe"><div class="retrato">{img("equipe-"+a,w,h,"Retrato de "+n)}</div><h3>{n}</h3><p>{r}</p></li>\n' for a,n,r,w,h in E)
R=[('luisa lopes','Com certeza é uma das mehores clinicas de estética de campinas, desde o atendimento impecável ao profissionalismo das funcionárias'),('Aline Quevedo','A clínica é linda aconchegante, as meninas são maravilhosas e atendimento espetacular.'),('Aline Lopes','Fiquei supreendida com a tranquilidade do local, e educação da recepcionista e Letícia que me atendeu.')]
dep=''.join(f'<li class="sobe"><blockquote>“{t}”</blockquote><p>{n}</p></li>' for n,t in R)
MAPS='https://www.google.com/maps?cid=16035935976455948476'
ld=json.dumps({"@context":"https://schema.org","@type":"HealthAndBeautyBusiness","name":"Her Clinic Concept","telephone":"+55 19 99135-8555","address":{"@type":"PostalAddress","streetAddress":"Av. Cel. Silva Telles, 903, Cambuí","addressLocality":"Campinas","addressRegion":"SP","addressCountry":"BR"},"geo":{"@type":"GeoCoordinates","latitude":-22.8931664,"longitude":-47.0489706},"hasMap":MAPS,"sameAs":["https://www.instagram.com/her.clinicconcept/"],"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"20:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"12:30"}]},ensure_ascii=False)
cam=''.join(f'<svg class="camada" style="--i:{i}" viewBox="0 0 1000 432" aria-hidden="true"><use href="#her"/></svg>' for i in range(14,0,-1))
H=f'''<!DOCTYPE html>
<html lang="pt-BR" class="parado">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Her Clinic Concept | Estética e nanopigmentação no Cambuí, Campinas</title>
<meta name="description" content="Estética, nanopigmentação e saúde integrativa no Cambuí, em Campinas/SP. Conheça a Her Clinic Concept e agende sua avaliação pelo WhatsApp.">
<meta name="theme-color" content="#F4E1DB">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='16' fill='%23A2807F'/%3E%3Ctext x='16' y='22' font-family='Georgia,serif' font-size='17' text-anchor='middle' fill='%23fff'%3EH%3C/text%3E%3C/svg%3E">
<link rel="preload" href="assets/fontes/PlayfairDisplay.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<script>if(!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.className='js'</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><path id="her" fill-rule="evenodd" d="{logo}"/><linearGradient id="latao" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1000" y2="432"><stop offset="0" stop-color="#8A5F34"/><stop offset=".3" stop-color="#C79A63"/><stop offset=".48" stop-color="#F0D6AE"/><stop offset=".62" stop-color="#AA7C49"/><stop offset="1" stop-color="#7C5129"/></linearGradient></defs></svg>
<a class="pular" href="#clinica">Pular para o conteúdo</a>

<header class="topo">
  <a class="marca" href="#inicio" aria-label="Her Clinic Concept, início"><svg viewBox="0 0 1000 432" aria-hidden="true"><use href="#her"/></svg></a>
  <nav aria-label="Principal"><a href="#procedimentos">Procedimentos</a><a href="#equipe">Equipe</a><a href="#visita">Visita</a></nav>
  <a class="botao mini" href="{AG}" target="_blank" rel="noopener">Agendar</a>
</header>

<main>
<section class="passagem" id="inicio">
  <div class="palco">
    <div class="mundo">
      <figure class="item" data-z="-520" style="--x:45vw;--y:-5vh;--w:24vw;--mx:27vw;--my:-31vh;--mw:44vw">{img('sofa',1080,1920,'Cinthia Dotto no sofá curvo da clínica, sob o teto de flores',False)}<figcaption>O canto das flores</figcaption></figure>
      <figure class="item esquerda" data-z="-900" data-depois="220" style="--x:-61vw;--y:1vh;--w:42vw;--mx:0vw;--my:30vh;--mw:92vw">{img('fachada',1024,768,'Fachada rosa da Her Clinic Concept, no número 903',False)}<figcaption>Av. Cel. Silva Telles, 903</figcaption></figure>
      <figure class="item" data-z="-2000" style="--x:20vw;--y:0vh;--w:30vw;--mx:12vw;--my:-2vh;--mw:66vw">{img('espera',780,1300,'Cliente na área de espera, ao lado da placa Her em mármore')}<figcaption>A espera</figcaption></figure>
      <figure class="item" data-z="-3100" style="--x:0vw;--y:0vh;--w:78vw;--mx:0vw;--my:0vh;--mw:92vw">{img('sala',1600,1068,'Sala de atendimento com maca, bancada e certificados na parede')}<figcaption>Sala de atendimento</figcaption></figure>
      <div class="placa"><div class="letras"><svg class="sombra" viewBox="0 0 1000 432" aria-hidden="true"><use href="#her"/></svg>{cam}<svg class="face" viewBox="0 0 1000 432" aria-hidden="true"><use href="#her"/></svg></div></div>
    </div>
    <div class="abertura">
      <h1>Seu momento. Seu&nbsp;cuidado. Sua&nbsp;beleza.</h1>
      <p>Estética, nanopigmentação e saúde integrativa no Cambuí, em Campinas.</p>
      <a class="botao" href="{AG}" target="_blank" rel="noopener">Agendar avaliação</a>
    </div>
  </div>
</section>

<section class="clinica" id="clinica">
  <div class="prisma">{img('cinthia',1080,734,'Cinthia Dotto diante da placa dourada da Her Clinic Concept')}</div>
  <div class="texto sobe">
    <h2>Começou em casa</h2>
    <blockquote>“Comecei com pouco, um pequeno espaço dentro de casa, conciliando a maternidade, o trabalho e a vontade de oferecer algo diferente na área da estética.”</blockquote>
    <p class="fonte">Cinthia Dotto, fundadora, em <a href="https://marianakotscho.uol.com.br/sua-historia/a-jornada-de-uma-mulher-empreendedora-superando-desafios-e-construindo-um-sonho.html" target="_blank" rel="noopener">artigo no UOL</a></p>
    <p>Hoje a Her ocupa uma casa no Cambuí e reúne estética, nanopigmentação e saúde integrativa, com protocolos personalizados.</p>
  </div>
</section>

<section class="procedimentos" id="procedimentos">
  <h2 class="sobe">O que fazemos aqui</h2>
{proc}</section>

<section class="homecare">
  <div class="prisma">{img('home-care',1080,833,'Produtos da linha Her Home Care sobre mesa espelhada')}</div>
  <div class="texto sobe"><h2>Her Home Care</h2><p>A extensão do cuidado Her na sua casa: uma linha própria, criada para o autocuidado de todo dia.</p><a class="botao" href="{wa('Olá! Vim pelo site e gostaria de conhecer a linha Her Home Care.')}" target="_blank" rel="noopener">Conhecer a linha</a></div>
</section>

<section class="equipe" id="equipe">
  <h2 class="sobe">Quem cuida de você</h2>
  <ul>
{eq}  </ul>
</section>

<section class="avaliacoes" id="avaliacoes">
  <div class="nota sobe"><strong data-conta="5.0">5,0</strong><p>no Google, com 312 avaliações em dezembro de 2026</p></div>
  <ul>{dep}</ul>
  <p class="sobe"><a href="{MAPS}" target="_blank" rel="noopener">Ler as avaliações no Google</a></p>
</section>

<section class="visita" id="visita">
  <div class="texto sobe">
    <h2>Venha conhecer</h2>
    <address>Av. Cel. Silva Telles, 903<br>Cambuí, Campinas/SP</address>
    <table><caption>Horários</caption><tbody><tr><th scope="row">Segunda a sexta</th><td>9h às 20h</td></tr><tr><th scope="row">Sábado</th><td>9h às 12h30</td></tr><tr><th scope="row">Domingo</th><td>Fechado</td></tr></tbody></table>
    <p>Entrada, banheiro e estacionamento acessíveis para cadeira de rodas.</p>
    <div class="acoes"><a class="botao" href="{AG}" target="_blank" rel="noopener">Agendar avaliação</a><a href="{MAPS}" target="_blank" rel="noopener">Como chegar</a></div>
  </div>
  <div class="prisma">{img('fachada',1024,768,'Fachada da clínica vista da rua')}</div>
</section>
</main>

<footer>
  <svg class="rodape-marca" viewBox="0 0 1000 432" role="img" aria-label="Her Clinic Concept"><use href="#her"/></svg>
  <ul>
    <li><a href="{AG}" target="_blank" rel="noopener">WhatsApp (19) 99135-8555</a></li>
    <li><a href="https://www.instagram.com/her.clinicconcept/" target="_blank" rel="noopener">Instagram @her.clinicconcept</a></li>
    <li><a href="https://open.spotify.com/playlist/5IsmpE21D56NbM61IfhtXD" target="_blank" rel="noopener">Playlist da Her no Spotify</a></li>
  </ul>
  <p>Her Clinic Concept Estética Ltda. CNPJ 31.381.225/0001-69</p>
</footer>
<script src="script.js"></script>
</body>
</html>
'''
open('../public/index.html','w',encoding='utf-8',newline='\n').write(H); print(len(H))
