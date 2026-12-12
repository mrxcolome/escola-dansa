# -*- coding: utf-8 -*-
"""
Contingut del blog d'escoladansa.com — un diccionari per article, CA + ES.
Per publicar un post nou: afegeix-lo aquí i executa genera_blog.py.
El cos és HTML (p, h2, ul/li, a) i es renderitza dins de <section class="article">.
"""

POSTS = [
    {
        "slug": "a-quina-edat-comencar-dansa",
        "slug_es": "a-que-edad-empezar-danza",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-07-01",
        "data_ca": "1 de juliol de 2026",
        "data_es": "1 de julio de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-edat-infants.jpg",
        "img": "blog-edat-infants.jpg",
        "img_alt": "Unes sabatilles de ballet petites a terra d'una sala de dansa, amb puntes penjades a la barra al fons",
        "img_alt_es": "Unas zapatillas de ballet pequeñas en el suelo de una sala de danza, con puntas colgadas en la barra al fondo",
        "related_pagines": ["dansa-infantil", "ballet-classic", "hip-hop", "horaris"],
        "related_posts": ["comencar-dansa-adults"],

        "title": "a quina edat pot començar el meu fill a fer dansa? · escola de dansa cristina colomé",
        "desc": "La pregunta que més ens fan les famílies: a quina edat es pot començar a fer dansa? Guia per franges d'edat (dels 3 anys a l'adolescència), senyals que el teu fill està a punt i com és la primera classe.",
        "h1": "a quina edat pot començar el meu fill a fer dansa?",
        "intro": "És la pregunta que més escoltem a recepció. La resposta curta: abans del que et penses. La llarga — amb franges d'edat, senyals i consells de més de 25 anys d'escola — la tens aquí.",
        "excerpt": "Dels 3 anys a l'adolescència: la guia per franges d'edat que responem cada setembre a recepció, amb els senyals que indiquen que el teu fill està a punt.",
        "cos": """
<p>Cada setembre passa el mateix: una mare o un pare entra per la porta de Craywinckel amb una criatura de la mà i ens pregunta, una mica insegur, si «encara és massa petit» o si «ja fa tard». Després de més de 25 anys fent classes a nens i nenes de Sant Gervasi, la resposta gairebé sempre és la mateixa: <strong>ni una cosa ni l'altra</strong>. Cada edat té la seva porta d'entrada a la dansa — només cal saber quina és.</p>

<h2>als 3-4 anys: la dansa és un joc</h2>
<p>A aquesta edat no parlem de tècnica, parlem de <strong>psicomotricitat, música i imaginació</strong>. A les classes d'iniciació a la dansa, els més petits aprenen a escoltar el ritme, a controlar el cos, a esperar el seu torn i a compartir espai amb altres nens. Tot es fa jugant: som papallones, som gegants, som gotes de pluja. Sense adonar-se'n, estan construint la base de tot el que vindrà: equilibri, coordinació, lateralitat i — potser el més important — <strong>l'associació de ballar amb passar-s'ho bé</strong>.</p>

<h2>dels 5 als 7: la primera tècnica (sense presses)</h2>
<p>Aquí el joc comença a tenir estructura. Apareixen les primeres posicions, les primeres coreografies curtes, la memòria del moviment. És una edat fantàstica per començar <a href="/ballet-classic/">ballet clàssic</a>, perquè el cos és flexible, el cap és una esponja i encara no hi ha vergonya. Però compte: la clau en aquesta franja és que la tècnica arribi <strong>sense treure la il·lusió</strong>. Un nen de 6 anys que surt de classe content tornarà tota la vida; un que s'avorreix amb exercicis massa rígids, no.</p>

<h2>dels 8 als 12: l'edat d'or per triar estil</h2>
<p>Entre els 8 i els 12 anys els nens ja tenen prou control corporal per aprendre de debò, i prou personalitat per saber què els agrada. És el moment de <strong>provar estils</strong>: n'hi ha que s'enamoren de la disciplina del clàssic, d'altres que vibren amb l'energia del <a href="/hip-hop/">hip-hop</a> o del jazz, i d'altres que descobreixen que el que els agrada és actuar, cantar i ballar alhora. Si comença de zero a aquesta edat, cap problema: els grups estan pensats per edat <strong>i</strong> per nivell, així que mai no se sentirà fora de lloc.</p>

<h2>adolescents: no, no fan tard</h2>
<p>Ho diem ben clar perquè és el dubte que més frena: <strong>un adolescent que comença de zero no fa tard</strong>. Fa tard qui vol ser primera ballarina d'una companyia professional — i aquest no és el cas del 99% de les famílies que ens ho pregunten. Per a tota la resta (ballar bé, fer exercici, guanyar confiança, tenir un grup, pujar a un escenari), els 13, 14 o 15 anys són una edat magnífica. De fet, els adolescents aprenen rapidíssim: en un curs fan el camí que un nen petit fa en tres.</p>

<h2>els senyals que està a punt</h2>
<p>Més que l'edat, mira això:</p>
<ul>
<li><strong>Balla a casa.</strong> Quan sona música i el cos se'n va sol, el missatge és clar.</li>
<li><strong>Aguanta una activitat dirigida.</strong> Si ja segueix una classe (o el ritme de l'escola bressol) sense frustrar-se, pot seguir una classe de dansa.</li>
<li><strong>En té ganes.</strong> El millor predictor de tots. La dansa proposada funciona; la dansa imposada, no.</li>
</ul>

<h2>com ho fem a l'escola</h2>
<p>A l'escola tenim grups des dels 3 anys fins a l'adolescència, organitzats per edat i nivell, amb un recorregut que va de la <a href="/dansa-infantil/">iniciació a la dansa</a> fins a les puntes i els exàmens oficials. I la manera de saber si el teu fill o filla està a punt no és cap test: és <strong>venir a provar una classe</strong>. La primera és gratuïta, precisament per això — perquè la resposta a «quina és la bona edat?» la dona el nen quan surt de la sala amb un somriure. Mira la <a href="/horaris/">graella d'horaris</a> i busca el seu grup: segur que n'hi ha un que li va com anell al dit.</p>
""",
        "faqs": [
            ("quina és la millor edat per començar dansa?",
             "No n'hi ha una de sola: als 3-4 anys es comença jugant amb la iniciació a la dansa, dels 5 als 7 arriba la primera tècnica, dels 8 als 12 és l'edat ideal per triar estil, i els adolescents que comencen de zero aprenen rapidíssim. La millor edat és quan el nen en té ganes."),
            ("el meu fill és molt mogut (o molt tímid): la dansa li anirà bé?",
             "En tots dos casos, sí. Als nens moguts la dansa els dona una estructura on canalitzar l'energia; als tímids, un llenguatge per expressar-se sense paraules i un grup estable on guanyar confiança. Ho veiem cada curs."),
            ("què necessita per a la primera classe de prova?",
             "Roba còmoda que li permeti moure's i mitjons o sabatilles. Res més: la primera classe és gratuïta i sense compromís, i si després s'hi apunta ja us orientem sobre el vestuari de cada disciplina."),
        ],

        "title_es": "¿a qué edad puede empezar mi hijo a hacer danza? · escola de dansa cristina colomé",
        "desc_es": "La pregunta que más nos hacen las familias: ¿a qué edad se puede empezar danza? Guía por franjas de edad (de los 3 años a la adolescencia), señales de que tu hijo está a punto y cómo es la primera clase.",
        "h1_es": "¿a qué edad puede empezar mi hijo a hacer danza?",
        "intro_es": "Es la pregunta que más escuchamos en recepción. La respuesta corta: antes de lo que crees. La larga — con franjas de edad, señales y consejos de más de 25 años de escuela — la tienes aquí.",
        "excerpt_es": "De los 3 años a la adolescencia: la guía por franjas de edad que respondemos cada septiembre en recepción, con las señales de que tu hijo está a punto.",
        "cos_es": """
<p>Cada septiembre pasa lo mismo: una madre o un padre entra por la puerta de Craywinckel con una criatura de la mano y nos pregunta, algo inseguro, si «todavía es demasiado pequeño» o si «ya llega tarde». Después de más de 25 años dando clases a niños y niñas de Sant Gervasi, la respuesta casi siempre es la misma: <strong>ni una cosa ni la otra</strong>. Cada edad tiene su puerta de entrada a la danza — solo hay que saber cuál es.</p>

<h2>a los 3-4 años: la danza es un juego</h2>
<p>A esta edad no hablamos de técnica, hablamos de <strong>psicomotricidad, música e imaginación</strong>. En las clases de iniciación a la danza, los más pequeños aprenden a escuchar el ritmo, a controlar el cuerpo, a esperar su turno y a compartir espacio con otros niños. Todo se hace jugando: somos mariposas, somos gigantes, somos gotas de lluvia. Sin darse cuenta, están construyendo la base de todo lo que vendrá: equilibrio, coordinación, lateralidad y — quizá lo más importante — <strong>la asociación de bailar con pasarlo bien</strong>.</p>

<h2>de los 5 a los 7: la primera técnica (sin prisas)</h2>
<p>Aquí el juego empieza a tener estructura. Aparecen las primeras posiciones, las primeras coreografías cortas, la memoria del movimiento. Es una edad fantástica para empezar <a href="/es/ballet-clasico/">ballet clásico</a>, porque el cuerpo es flexible, la cabeza es una esponja y todavía no hay vergüenza. Pero cuidado: la clave en esta franja es que la técnica llegue <strong>sin quitar la ilusión</strong>. Un niño de 6 años que sale de clase contento volverá toda la vida; uno que se aburre con ejercicios demasiado rígidos, no.</p>

<h2>de los 8 a los 12: la edad de oro para elegir estilo</h2>
<p>Entre los 8 y los 12 años los niños ya tienen suficiente control corporal para aprender de verdad, y suficiente personalidad para saber qué les gusta. Es el momento de <strong>probar estilos</strong>: hay quien se enamora de la disciplina del clásico, quien vibra con la energía del <a href="/es/hip-hop/">hip-hop</a> o del jazz, y quien descubre que lo que le gusta es actuar, cantar y bailar a la vez. Si empieza de cero a esta edad, ningún problema: los grupos están pensados por edad <strong>y</strong> por nivel, así que nunca se sentirá fuera de lugar.</p>

<h2>adolescentes: no, no llegan tarde</h2>
<p>Lo decimos bien claro porque es la duda que más frena: <strong>un adolescente que empieza de cero no llega tarde</strong>. Llega tarde quien quiere ser primera bailarina de una compañía profesional — y ese no es el caso del 99% de las familias que nos lo preguntan. Para todo lo demás (bailar bien, hacer ejercicio, ganar confianza, tener un grupo, subir a un escenario), los 13, 14 o 15 años son una edad magnífica. De hecho, los adolescentes aprenden rapidísimo: en un curso hacen el camino que un niño pequeño hace en tres.</p>

<h2>las señales de que está a punto</h2>
<p>Más que la edad, fíjate en esto:</p>
<ul>
<li><strong>Baila en casa.</strong> Cuando suena música y el cuerpo se va solo, el mensaje es claro.</li>
<li><strong>Aguanta una actividad dirigida.</strong> Si ya sigue una clase (o el ritmo de la guardería) sin frustrarse, puede seguir una clase de danza.</li>
<li><strong>Tiene ganas.</strong> El mejor predictor de todos. La danza propuesta funciona; la danza impuesta, no.</li>
</ul>

<h2>cómo lo hacemos en la escuela</h2>
<p>En la escuela tenemos grupos desde los 3 años hasta la adolescencia, organizados por edad y nivel, con un recorrido que va de la <a href="/es/danza-infantil/">iniciación a la danza</a> hasta las puntas y los exámenes oficiales. Y la manera de saber si tu hijo o hija está a punto no es ningún test: es <strong>venir a probar una clase</strong>. La primera es gratuita, precisamente por eso — porque la respuesta a «¿cuál es la buena edad?» la da el niño cuando sale de la sala con una sonrisa. Mira la <a href="/es/horarios/">parrilla de horarios</a> y busca su grupo: seguro que hay uno que le va como anillo al dedo.</p>
""",
        "faqs_es": [
            ("¿cuál es la mejor edad para empezar danza?",
             "No hay una sola: a los 3-4 años se empieza jugando con la iniciación a la danza, de los 5 a los 7 llega la primera técnica, de los 8 a los 12 es la edad ideal para elegir estilo, y los adolescentes que empiezan de cero aprenden rapidísimo. La mejor edad es cuando el niño tiene ganas."),
            ("mi hijo es muy movido (o muy tímido): ¿le irá bien la danza?",
             "En ambos casos, sí. A los niños movidos la danza les da una estructura donde canalizar la energía; a los tímidos, un lenguaje para expresarse sin palabras y un grupo estable donde ganar confianza. Lo vemos cada curso."),
            ("¿qué necesita para la primera clase de prueba?",
             "Ropa cómoda que le permita moverse y calcetines o zapatillas. Nada más: la primera clase es gratuita y sin compromiso, y si después se apunta ya os orientamos sobre el vestuario de cada disciplina."),
        ],
    },
    {
        "slug": "comencar-dansa-adults",
        "slug_es": "empezar-danza-adultos",
        "categoria": "adults",
        "categoria_es": "adultos",
        "data": "2026-07-08",
        "data_ca": "8 de juliol de 2026",
        "data_es": "8 de julio de 2026",
        "minuts": 5,
        "nom_wa": "dansa per a adults",
        "nom_wa_es": "danza para adultos",
        "og": "blog-dansa-adults.jpg",
        "img": "blog-dansa-adults.jpg",
        "img_alt": "Mans d'adults sobre la barra de fusta d'una sala de dansa amb llum càlida de tarda",
        "img_alt_es": "Manos de adultos sobre la barra de madera de una sala de danza con luz cálida de tarde",
        "related_pagines": ["dansa-adults", "cos-benestar", "dansa-oriental", "preus"],
        "related_posts": ["a-quina-edat-comencar-dansa"],

        "title": "mai no és tard: començar a ballar d'adult (de zero) · escola de dansa cristina colomé",
        "desc": "Vols ballar però creus que ja no tens edat? Mentida. Guia per començar dansa d'adult i de zero: què frena de veritat, què hi guanyaràs, quins estils són ideals per començar i com és la primera classe.",
        "h1": "mai no és tard: començar a ballar d'adult",
        "intro": "«M'encantaria, però a la meva edat...» — la frase que més sentim, i la més equivocada. Si tens ganes de ballar, això és tot el que necessites. La resta t'ho expliquem aquí.",
        "excerpt": "«M'encantaria, però a la meva edat...» és la frase més equivocada que sentim. Què frena de veritat, què hi guanyaràs i per quin estil començar de zero.",
        "cos": """
<p>Hi ha una cosa que passa cada any a les classes d'adults de l'escola, sense excepció: algú que «sempre havia volgut ballar» finalment s'hi atreveix, i al cap de tres setmanes ens diu la mateixa frase — <strong>«per què no ho he fet abans?»</strong>. Tenim alumnes que han començat de zero als 30, als 45 i més enllà dels 60. Cap ni un no se n'ha penedit. Aquest article és per a tu, que fa anys que ho rumies.</p>

<h2>la vergonya: l'únic mur de veritat</h2>
<p>No és el cos, no és l'edat, no és la flexibilitat: el que frena els adults és <strong>la por de fer el ridícul</strong>. I aquí va el secret que descobreix tothom el primer dia: a la classe d'adults iniciació ningú no en sap. Aquesta és exactament la gràcia. Tots els companys de sala han passat pel mateix moment de «no sé on posar els peus», i per això l'ambient és el contrari d'un tribunal: és un grup de gent gran que ha decidit passar-s'ho bé. Els primers deu minuts fan una mica de vertigen; a partir del minut onze, només queda la música.</p>

<h2>què hi guanyaràs (i no és només exercici)</h2>
<ul>
<li><strong>Un cos més fort i més àgil.</strong> La dansa treballa força, equilibri, mobilitat i postura alhora — poques activitats són tan completes.</li>
<li><strong>Un cap més lliure.</strong> Una hora de coreografia és una hora sense mòbil, sense feina i sense llista de pendents: la concentració que demana ballar no deixa lloc a res més.</li>
<li><strong>Memòria i coordinació.</strong> Aprendre seqüències de moviment és gimnàstica pura per al cervell, a qualsevol edat.</li>
<li><strong>Un grup.</strong> Els grups d'adults de l'escola fan pinya: gent que es troba cada setmana, any rere any, per una estona que és seva.</li>
</ul>

<h2>per on començar si parteixes de zero</h2>
<p>No hi ha un únic camí bo — hi ha el que et faci més ganes:</p>
<ul>
<li><strong>Ballet clàssic iniciació</strong>: si busques tècnica, elegància i postura. Tenim grups d'adults pensats per començar de zero, sense haver trepitjat mai una barra.</li>
<li><strong>Contemporani</strong>: si el que vols és moure't lliure i expressar-te, amb un treball físic complet.</li>
<li><strong><a href="/dansa-oriental/">Dansa oriental</a></strong>: suau amb les articulacions, potent amb el centre del cos, i molt agraïda des del primer dia.</li>
<li><strong>Fit dance, ioga i barre</strong>: si prefereixes entrar per la porta del <a href="/cos-benestar/">benestar i l'exercici</a> i que el ball vingui sol. Els matins de barre (dilluns i dimecres a les 10 h) són perfectes si tens els vespres ocupats.</li>
</ul>
<p>Tots els grups d'adults, amb nivells i horaris, són a la pàgina de <a href="/dansa-adults/">dansa per a adults</a>.</p>

<h2>com és la primera classe</h2>
<p>Arribes, et presentem el grup, i fas la classe sencera al teu ritme — la professora t'anirà donant alternatives més senzilles de cada exercici. Ningú no espera que segueixis tot: espera que t'ho passis bé. Necessites roba còmoda i prou. I el més important: <strong>la primera classe és gratuïta</strong>, precisament perquè la decisió la prenguis havent-ho provat, no imaginant-t'ho des del sofà.</p>

<h2>el truc final</h2>
<p>Vine acompanyat si et fa mandra venir sol — mitja escola d'adults va començar «perquè una amiga m'hi va arrossegar». Però si no tens qui t'acompanyi, vine igualment: l'acompanyament el trobaràs dins la sala. Les <a href="/preus/">quotes d'adults comencen als ⟦m60.1⟧ €/mes</a>, i el primer pas no costa res. Literalment.</p>
""",
        "faqs": [
            ("necessito flexibilitat o forma física per començar?",
             "No. La flexibilitat i la forma física són el resultat de ballar, no el requisit. Les classes d'iniciació parteixen de zero i cada exercici té versions per a tots els nivells."),
            ("tinc més de 40/50/60 anys: puc començar igualment?",
             "Sí, i no seràs l'excepció: els grups d'adults de l'escola tenen alumnes de totes les dècades, molts dels quals van començar de zero. L'única condició real són les ganes."),
            ("he de comprar roba o sabatilles especials?",
             "Per a la classe de prova, roba còmoda i prou. Si després t'hi apuntes, t'orientem sobre què cal per a cada disciplina — i en la majoria d'estils és mínim."),
        ],

        "title_es": "nunca es tarde: empezar a bailar de adulto (desde cero) · escola de dansa cristina colomé",
        "desc_es": "¿Quieres bailar pero crees que ya no tienes edad? Mentira. Guía para empezar danza de adulto y desde cero: qué frena de verdad, qué ganarás, qué estilos son ideales para empezar y cómo es la primera clase.",
        "h1_es": "nunca es tarde: empezar a bailar de adulto",
        "intro_es": "«Me encantaría, pero a mi edad...» — la frase que más oímos, y la más equivocada. Si tienes ganas de bailar, eso es todo lo que necesitas. El resto te lo contamos aquí.",
        "excerpt_es": "«Me encantaría, pero a mi edad...» es la frase más equivocada que oímos. Qué frena de verdad, qué ganarás y por qué estilo empezar desde cero.",
        "cos_es": """
<p>Hay algo que pasa cada año en las clases de adultos de la escuela, sin excepción: alguien que «siempre había querido bailar» por fin se atreve, y a las tres semanas nos dice la misma frase — <strong>«¿por qué no lo he hecho antes?»</strong>. Tenemos alumnos que han empezado de cero a los 30, a los 45 y más allá de los 60. Ni uno solo se ha arrepentido. Este artículo es para ti, que llevas años dándole vueltas.</p>

<h2>la vergüenza: el único muro de verdad</h2>
<p>No es el cuerpo, no es la edad, no es la flexibilidad: lo que frena a los adultos es <strong>el miedo a hacer el ridículo</strong>. Y aquí va el secreto que descubre todo el mundo el primer día: en la clase de adultos iniciación nadie sabe. Esa es exactamente la gracia. Todos los compañeros de sala han pasado por el mismo momento de «no sé dónde poner los pies», y por eso el ambiente es lo contrario de un tribunal: es un grupo de gente adulta que ha decidido pasarlo bien. Los primeros diez minutos dan algo de vértigo; a partir del minuto once, solo queda la música.</p>

<h2>qué ganarás (y no es solo ejercicio)</h2>
<ul>
<li><strong>Un cuerpo más fuerte y más ágil.</strong> La danza trabaja fuerza, equilibrio, movilidad y postura a la vez — pocas actividades son tan completas.</li>
<li><strong>Una cabeza más libre.</strong> Una hora de coreografía es una hora sin móvil, sin trabajo y sin lista de pendientes: la concentración que pide bailar no deja sitio a nada más.</li>
<li><strong>Memoria y coordinación.</strong> Aprender secuencias de movimiento es gimnasia pura para el cerebro, a cualquier edad.</li>
<li><strong>Un grupo.</strong> Los grupos de adultos de la escuela hacen piña: gente que se encuentra cada semana, año tras año, para un rato que es suyo.</li>
</ul>

<h2>por dónde empezar si partes de cero</h2>
<p>No hay un único camino bueno — está el que te apetezca más:</p>
<ul>
<li><strong>Ballet clásico iniciación</strong>: si buscas técnica, elegancia y postura. Tenemos grupos de adultos pensados para empezar de cero, sin haber pisado nunca una barra.</li>
<li><strong>Contemporáneo</strong>: si lo que quieres es moverte libre y expresarte, con un trabajo físico completo.</li>
<li><strong><a href="/es/danza-oriental/">Danza oriental</a></strong>: suave con las articulaciones, potente con el centro del cuerpo, y muy agradecida desde el primer día.</li>
<li><strong>Fit dance, yoga y barre</strong>: si prefieres entrar por la puerta del <a href="/es/cuerpo-bienestar/">bienestar y el ejercicio</a> y que el baile venga solo. Las mañanas de barre (lunes y miércoles a las 10 h) son perfectas si tienes las tardes ocupadas.</li>
</ul>
<p>Todos los grupos de adultos, con niveles y horarios, están en la página de <a href="/es/danza-adultos/">danza para adultos</a>.</p>

<h2>cómo es la primera clase</h2>
<p>Llegas, te presentamos el grupo, y haces la clase entera a tu ritmo — la profesora te irá dando alternativas más sencillas de cada ejercicio. Nadie espera que sigas todo: espera que lo pases bien. Necesitas ropa cómoda y ya está. Y lo más importante: <strong>la primera clase es gratuita</strong>, precisamente para que la decisión la tomes habiéndolo probado, no imaginándolo desde el sofá.</p>

<h2>el truco final</h2>
<p>Ven acompañado si te da pereza venir solo — media escuela de adultos empezó «porque una amiga me arrastró». Pero si no tienes quien te acompañe, ven igualmente: la compañía la encontrarás dentro de la sala. Las <a href="/es/precios/">cuotas de adultos empiezan en ⟦m60.1⟧ €/mes</a>, y el primer paso no cuesta nada. Literalmente.</p>
""",
        "faqs_es": [
            ("¿necesito flexibilidad o forma física para empezar?",
             "No. La flexibilidad y la forma física son el resultado de bailar, no el requisito. Las clases de iniciación parten de cero y cada ejercicio tiene versiones para todos los niveles."),
            ("tengo más de 40/50/60 años: ¿puedo empezar igualmente?",
             "Sí, y no serás la excepción: los grupos de adultos de la escuela tienen alumnos de todas las décadas, muchos de los cuales empezaron de cero. La única condición real son las ganas."),
            ("¿tengo que comprar ropa o zapatillas especiales?",
             "Para la clase de prueba, ropa cómoda y ya está. Si después te apuntas, te orientamos sobre qué hace falta para cada disciplina — y en la mayoría de estilos es mínimo."),
        ],
    },
    {
        "slug": "triar-estil-dansa-fill",
        "slug_es": "elegir-estilo-danza-hijo",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-07-15",
        "data_ca": "15 de juliol de 2026",
        "data_es": "15 de julio de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-triar-estil.jpg",
        "img": "blog-triar-estil.jpg",
        "img_alt": "Tres parells de sabatilles de dansa en fila a terra d'una sala: ballet, jazz i vambes urbanes",
        "img_alt_es": "Tres pares de zapatillas de danza en fila en el suelo de una sala: ballet, jazz y deportivas urbanas",
        "related_pagines": ["ballet-classic", "jazz", "hip-hop", "musical-interpretacio"],
        "related_posts": ["a-quina-edat-comencar-dansa", "primer-dia-classe-dansa"],

        "title": "ballet, jazz o hip-hop? com triar l'estil del teu fill · escola de dansa cristina colomé",
        "desc": "Guia pràctica per triar l'estil de dansa d'un nen o nena segons el seu caràcter: ballet clàssic, jazz, hip-hop, contemporani o musical. I el mètode que mai falla: la classe de prova.",
        "h1": "ballet, jazz o hip-hop? com triar l'estil del teu fill",
        "intro": "No hi ha estils bons i dolents: hi ha estils que encaixen amb cada criatura. Una guia ràpida pel caràcter del teu fill — i el mètode infal·lible per encertar-la.",
        "excerpt": "No hi ha estils bons i dolents: hi ha estils que encaixen amb cada criatura. Guia ràpida pel caràcter del teu fill i el mètode infal·lible per encertar-la.",
        "cos": """
<p>«I quin li anirà millor?» és la segona pregunta que més sentim, just després de la de l'edat. La resposta honesta: depèn menys de l'estil i més del nen. A l'escola fem una dotzena de disciplines i n'hem vist de tots colors: la tímida que va florir amb el hip-hop, el mogut que va trobar la calma al clàssic. Però sí que hi ha pistes que ajuden a encertar el primer tret.</p>

<h2>si li agrada l'ordre, la precisió i els reptes: clàssic</h2>
<p>El <a href="/ballet-classic/">ballet clàssic</a> és l'estil de la tècnica i el detall: cada posició té nom, cada exercici té una manera correcta de fer-se. Als nens que gaudeixen fent les coses ben fetes — els que acaben el puzle, els que repeteixen fins que surt — el clàssic els dona una escala per pujar tota la vida: de la iniciació fins a les puntes i els exàmens oficials.</p>

<h2>si vessa energia i li agrada la música que sona a la ràdio: jazz o hip-hop</h2>
<p>El <a href="/jazz/">jazz</a> és energia coreografiada: ritme, salts i cançons que reconeixen. El <a href="/hip-hop/">hip-hop</a> hi afegeix l'actitud del carrer i una cultura que els encanta a partir dels 8-10 anys. Tots dos són la porta d'entrada perfecta per a nens que «no pararien mai de moure's» — aquí aquesta energia no és un problema: és la matèria primera.</p>

<h2>si és expressiu, sensible o teatral: contemporani o musical</h2>
<p>Hi ha nens que quan ballen expliquen coses. Per a ells, el contemporani (moviment lliure, emocions, creació) o el <a href="/musical-interpretacio/">musical i interpretació</a> — on es balla, es canta i s'actua — són un regal: no només aprenen passos, aprenen a dir coses amb el cos.</p>

<h2>si no es decideix: tastar abans de triar</h2>
<p>Per als indecisos (o els que ho volen tot), la millor manera de triar és provar-ho: la primera classe és gratuïta. Parleu-ne amb nosaltres i us ajudarem a trobar l'estil que li escau.</p>

<h2>el mètode que no falla mai</h2>
<p>Tot l'anterior són orientacions; la decisió de veritat es pren a la sala. El nostre consell de sempre: <strong>tria dues opcions i prova-les</strong>. La primera classe de cada estil és gratuïta, així que el «test» no costa res. I una última cosa, potser la més important: <strong>que triï ell o ella</strong>. L'estil que un nen tria és l'estil al qual torna cada setmana amb ganes — i les ganes són el 90% de tot.</p>
""",
        "faqs": [
            ("pot fer més d'un estil alhora?",
             "Sí, i és molt habitual: moltes alumnes combinen clàssic amb jazz o contemporani, i les quotes per 2, 3 o 4 dies per setmana estan pensades exactament per a això."),
            ("i si comença un estil i després vol canviar?",
             "Cap problema — passa sovint i és sa. La base que s'emporta d'un estil serveix per al següent, i canviar de grup és tan fàcil com dir-nos-ho."),
            ("el ballet és només per a nenes? i el hip-hop per a nens?",
             "No i no. Tenim nens a clàssic i nenes a hip-hop, i tant de bo cada cop més: els estils no tenen gènere, tenen música."),
        ],

        "title_es": "¿ballet, jazz o hip-hop? cómo elegir el estilo de tu hijo · escola de dansa cristina colomé",
        "desc_es": "Guía práctica para elegir el estilo de danza de un niño o niña según su carácter: ballet clásico, jazz, hip-hop, contemporáneo o musical. Y el método que nunca falla: la clase de prueba.",
        "h1_es": "¿ballet, jazz o hip-hop? cómo elegir el estilo de tu hijo",
        "intro_es": "No hay estilos buenos y malos: hay estilos que encajan con cada criatura. Una guía rápida según el carácter de tu hijo — y el método infalible para acertar.",
        "excerpt_es": "No hay estilos buenos y malos: hay estilos que encajan con cada criatura. Guía rápida según el carácter de tu hijo y el método infalible para acertar.",
        "cos_es": """
<p>«¿Y cuál le irá mejor?» es la segunda pregunta que más oímos, justo después de la de la edad. La respuesta honesta: depende menos del estilo y más del niño. En la escuela hacemos una docena de disciplinas y hemos visto de todo: la tímida que floreció con el hip-hop, el movido que encontró la calma en el clásico. Pero sí hay pistas que ayudan a acertar el primer tiro.</p>

<h2>si le gusta el orden, la precisión y los retos: clásico</h2>
<p>El <a href="/es/ballet-clasico/">ballet clásico</a> es el estilo de la técnica y el detalle: cada posición tiene nombre, cada ejercicio tiene una manera correcta de hacerse. A los niños que disfrutan haciendo las cosas bien hechas — los que terminan el puzle, los que repiten hasta que sale — el clásico les da una escalera para subir toda la vida: de la iniciación hasta las puntas y los exámenes oficiales.</p>

<h2>si desborda energía y le gusta la música de la radio: jazz o hip-hop</h2>
<p>El <a href="/es/jazz/">jazz</a> es energía coreografiada: ritmo, saltos y canciones que reconocen. El <a href="/es/hip-hop/">hip-hop</a> añade la actitud de la calle y una cultura que les encanta a partir de los 8-10 años. Ambos son la puerta de entrada perfecta para niños que «no pararían nunca de moverse» — aquí esa energía no es un problema: es la materia prima.</p>

<h2>si es expresivo, sensible o teatral: contemporáneo o musical</h2>
<p>Hay niños que cuando bailan cuentan cosas. Para ellos, el contemporáneo (movimiento libre, emociones, creación) o el <a href="/es/musical-interpretacion/">musical e interpretación</a> — donde se baila, se canta y se actúa — son un regalo: no solo aprenden pasos, aprenden a decir cosas con el cuerpo.</p>

<h2>si no se decide: probar antes de elegir</h2>
<p>Para los indecisos (o los que lo quieren todo), la mejor manera de elegir es probarlo: la primera clase es gratuita. Habladlo con nosotros y os ayudaremos a encontrar el estilo que le va.</p>

<h2>el método que no falla nunca</h2>
<p>Todo lo anterior son orientaciones; la decisión de verdad se toma en la sala. Nuestro consejo de siempre: <strong>elige dos opciones y pruébalas</strong>. La primera clase de cada estilo es gratuita, así que el «test» no cuesta nada. Y una última cosa, quizá la más importante: <strong>que elija él o ella</strong>. El estilo que un niño elige es el estilo al que vuelve cada semana con ganas — y las ganas son el 90% de todo.</p>
""",
        "faqs_es": [
            ("¿puede hacer más de un estilo a la vez?",
             "Sí, y es muy habitual: muchas alumnas combinan clásico con jazz o contemporáneo, y las cuotas por 2, 3 o 4 días por semana están pensadas exactamente para eso."),
            ("¿y si empieza un estilo y luego quiere cambiar?",
             "Ningún problema — pasa a menudo y es sano. La base que se lleva de un estilo sirve para el siguiente, y cambiar de grupo es tan fácil como decírnoslo."),
            ("¿el ballet es solo para niñas? ¿y el hip-hop para niños?",
             "No y no. Tenemos niños en clásico y niñas en hip-hop, y ojalá cada vez más: los estilos no tienen género, tienen música."),
        ],
    },
    {
        "slug": "primer-dia-classe-dansa",
        "slug_es": "primer-dia-clase-danza",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-07-22",
        "data_ca": "22 de juliol de 2026",
        "data_es": "22 de julio de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-primer-dia.jpg",
        "img": "blog-primer-dia.jpg",
        "img_alt": "Una bossa de dansa oberta sobre un banc de fusta amb sabatilles, roba i una ampolla d'aigua",
        "img_alt_es": "Una bolsa de danza abierta sobre un banco de madera con zapatillas, ropa y una botella de agua",
        "related_pagines": ["dansa-infantil", "horaris", "preus"],
        "related_posts": ["a-quina-edat-comencar-dansa", "classe-de-prova-gratuita"],

        "title": "què cal portar el primer dia de classe de dansa · escola de dansa cristina colomé",
        "desc": "La llista del primer dia de classe de dansa: què posar a la bossa, què no cal comprar encara, com anar pentinades i els consells que donem a totes les famílies noves de l'escola.",
        "h1": "què cal portar el primer dia de classe de dansa",
        "intro": "La bona notícia: molt menys del que et penses. La llista completa de la bossa del primer dia — i, sobretot, el que NO has de comprar encara.",
        "excerpt": "Molt menys del que et penses: la llista completa de la bossa del primer dia — i, sobretot, el que NO has de comprar encara.",
        "cos": """
<p>Cada setembre veiem arribar famílies amb la bossa a vessar: maillot nou, mitges noves, sabatilles de mitja punta, faldilleta, malla d'hivern per si de cas... i la meitat, sense estrenar, acaba al fons de l'armari. Aquest article és per estalviar-te aquest viatge. La regla d'or del primer dia és senzilla: <strong>primer prova, després compra</strong>.</p>

<h2>la llista del primer dia (de veritat)</h2>
<ul>
<li><strong>Roba còmoda i ajustadeta.</strong> Uns leggings o malles i una samarreta que no balli gaire: la professora ha de poder veure com es col·loca el cos. No cal que sigui «roba de dansa».</li>
<li><strong>Mitjons o sabatilles que ja tingui.</strong> Per a la primera classe, amb mitjons antilliscants o unes vambes netes n'hi ha prou, segons l'estil.</li>
<li><strong>Una ampolla d'aigua petita.</strong> Ballar dona set, i les pauses per beure formen part de la classe.</li>
<li><strong>Cabells recollits</strong> si els porta llargs: una cua o trena ben feta. El monyo de ballarina ja arribarà — el primer dia, que no li estiri!</li>
</ul>

<h2>el que no has de comprar (encara)</h2>
<p>Ni maillot, ni mitges de ballet, ni sabatilles de disciplina, ni faldilles. Per dos motius: primer, perquè fins que no sapiguem l'estil i el grup definitius no sabreu què cal exactament; i segon, perquè cada disciplina té el seu material i és una pena duplicar. Quan l'alumna es quedi, <strong>us donarem la llista exacta del seu grup</strong> — i us direm on comprar-ho sense pagar de més.</p>

<h2>els nervis també venen a la primera classe</h2>
<p>És normal que el primer dia hi hagi una mica de vertigen — seu, i potser teu i tot. Us ho posem fàcil: arribeu 10 minuts abans, la professora els rep pel seu nom, i tu pots esperar a fora tranquil·lament. La immensa majoria de «no vull entrar-hi» es converteixen en «quan hi tornem?» abans que s'acabi la música. I si un dia no surt bé, no passa res: es torna a provar un altre dia, sense pressió.</p>

<h2>on i quan</h2>
<p>Som al carrer Craywinckel, 25 (Sant Gervasi, a dos minuts de l'FGC Av. Tibidabo). Mira la <a href="/horaris/">graella d'horaris</a> per trobar el grup que toca per edat, i recorda que la <a href="/preus/">primera classe és gratuïta</a>: el primer dia, l'única cosa imprescindible a la bossa són les ganes.</p>
""",
        "faqs": [
            ("cal comprar roba de dansa per a la classe de prova?",
             "No: roba còmoda i ajustada, mitjons o vambes netes i una ampolla d'aigua. La llista de material de veritat us la donem quan l'alumna ja té grup definitiu."),
            ("els pares podem quedar-nos a mirar la classe?",
             "Els primers minuts del primer dia, si el nen ho necessita, sí. Després els alumnes treballen millor sols — i us ho expliquen tot sortint, que és encara més bonic."),
            ("què passa si arriba tard o es perd un dia?",
             "No passa res: ens avises i llestos. I si un dia no pot venir al seu horari, mirem si pot recuperar la classe amb un altre grup del seu nivell."),
        ],

        "title_es": "qué llevar el primer día de clase de danza · escola de dansa cristina colomé",
        "desc_es": "La lista del primer día de clase de danza: qué poner en la bolsa, qué no hace falta comprar todavía, cómo ir peinadas y los consejos que damos a todas las familias nuevas de la escuela.",
        "h1_es": "qué llevar el primer día de clase de danza",
        "intro_es": "La buena noticia: mucho menos de lo que crees. La lista completa de la bolsa del primer día — y, sobre todo, lo que NO tienes que comprar todavía.",
        "excerpt_es": "Mucho menos de lo que crees: la lista completa de la bolsa del primer día — y, sobre todo, lo que NO tienes que comprar todavía.",
        "cos_es": """
<p>Cada septiembre vemos llegar familias con la bolsa a rebosar: maillot nuevo, medias nuevas, zapatillas de media punta, faldita, malla de invierno por si acaso... y la mitad, sin estrenar, acaba en el fondo del armario. Este artículo es para ahorrarte ese viaje. La regla de oro del primer día es sencilla: <strong>primero prueba, después compra</strong>.</p>

<h2>la lista del primer día (de verdad)</h2>
<ul>
<li><strong>Ropa cómoda y ajustadita.</strong> Unos leggings o mallas y una camiseta que no baile mucho: la profesora tiene que poder ver cómo se coloca el cuerpo. No hace falta que sea «ropa de danza».</li>
<li><strong>Calcetines o zapatillas que ya tenga.</strong> Para la primera clase, con calcetines antideslizantes o unas deportivas limpias es suficiente, según el estilo.</li>
<li><strong>Una botella de agua pequeña.</strong> Bailar da sed, y las pausas para beber forman parte de la clase.</li>
<li><strong>Pelo recogido</strong> si lo lleva largo: una coleta o trenza bien hecha. El moño de bailarina ya llegará — ¡el primer día, que no le tire!</li>
</ul>

<h2>lo que no tienes que comprar (todavía)</h2>
<p>Ni maillot, ni medias de ballet, ni zapatillas de disciplina, ni faldas. Por dos motivos: primero, porque hasta que no sepamos el estilo y el grupo definitivos no sabréis qué hace falta exactamente; y segundo, porque cada disciplina tiene su material y es una pena duplicar. Cuando la alumna se quede, <strong>os daremos la lista exacta de su grupo</strong> — y os diremos dónde comprarlo sin pagar de más.</p>

<h2>los nervios también vienen a la primera clase</h2>
<p>Es normal que el primer día haya algo de vértigo — suyo, y puede que tuyo también. Os lo ponemos fácil: llegad 10 minutos antes, la profesora los recibe por su nombre, y tú puedes esperar fuera tranquilamente. La inmensa mayoría de «no quiero entrar» se convierten en «¿cuándo volvemos?» antes de que termine la música. Y si un día no sale bien, no pasa nada: se vuelve a probar otro día, sin presión.</p>

<h2>dónde y cuándo</h2>
<p>Estamos en la calle Craywinckel, 25 (Sant Gervasi, a dos minutos del FGC Av. Tibidabo). Mira la <a href="/es/horarios/">parrilla de horarios</a> para encontrar el grupo que toca por edad, y recuerda que la <a href="/es/precios/">primera clase es gratuita</a>: el primer día, lo único imprescindible en la bolsa son las ganas.</p>
""",
        "faqs_es": [
            ("¿hay que comprar ropa de danza para la clase de prueba?",
             "No: ropa cómoda y ajustada, calcetines o deportivas limpias y una botella de agua. La lista de material de verdad os la damos cuando la alumna ya tiene grupo definitivo."),
            ("¿los padres podemos quedarnos a mirar la clase?",
             "Los primeros minutos del primer día, si el niño lo necesita, sí. Después los alumnos trabajan mejor solos — y os lo cuentan todo al salir, que es aún más bonito."),
            ("¿qué pasa si llega tarde o se pierde un día?",
             "No pasa nada: nos avisas y listo. Y si un día no puede venir en su horario, miramos si puede recuperar la clase con otro grupo de su nivel."),
        ],
    },
    {
        "slug": "beneficis-dansa-nens",
        "slug_es": "beneficios-danza-ninos",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-07-29",
        "data_ca": "29 de juliol de 2026",
        "data_es": "29 de julio de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-beneficis-nens.jpg",
        "img": "blog-beneficis-nens.jpg",
        "img_alt": "Cames d'una nena amb mitges i sabatilles de ballet posant-se de puntetes a terra d'una sala de dansa",
        "img_alt_es": "Piernas de una niña con medias y zapatillas de ballet poniéndose de puntillas en el suelo de una sala de danza",
        "related_pagines": ["dansa-infantil", "ballet-classic", "musical-interpretacio"],
        "related_posts": ["a-quina-edat-comencar-dansa", "dansa-i-timidesa"],

        "title": "beneficis de la dansa per a nens, segons la ciència · escola de dansa cristina colomé",
        "desc": "Què diu la recerca sobre la dansa en la infància: desenvolupament motor, memòria i funcions executives, gestió emocional, confiança i vincle social. I com ho veiem cada dia a la sala.",
        "h1": "els beneficis de la dansa per a nens, segons la ciència",
        "intro": "Fa més de 25 anys que veiem què fa la dansa a les criatures. Ara la recerca hi posa noms: motricitat, memòria, emocions, confiança. T'ho expliquem sense bata blanca.",
        "excerpt": "Motricitat, memòria, gestió emocional, confiança: el que la recerca diu de la dansa en la infància — i com ho veiem cada dia a la sala.",
        "cos": """
<p>A l'escola no ens calen estudis per saber que la dansa transforma els nens: ho veiem cada tarda. Però és bonic comprovar que, quan els investigadors s'hi posen, troben exactament el que nosaltres observem des de fa dècades. Aquí va el resum — la ciència en cursiva, la sala de dansa en negreta.</p>

<h2>un cos que aprèn a fer-se seu</h2>
<p>La dansa és de les activitats més completes que existeixen per al desenvolupament motor: treballa equilibri, coordinació, lateralitat, postura i consciència corporal alhora — i ho fa amb música, que ho fa tot més fàcil. En una època de pantalles i estones assegudes, una hora de dansa és una hora de moviment de qualitat, variat i progressiu. <strong>A la sala es veu així:</strong> la nena que al setembre ensopegava amb els seus propis peus, al festival de final de curs gira, salta i aterra on toca.</p>

<h2>un cervell que balla</h2>
<p>Aprendre coreografies és un exercici cognitiu de primera: memòria de seqüències, atenció sostinguda, anticipació, adaptació als errors en temps real. Els estudis sobre dansa i desenvolupament infantil apunten a millores en la memòria de treball i les funcions executives — les mateixes que després fan servir per estudiar. <strong>A la sala es veu així:</strong> «t'has après la coreo sencera?» és, sense que ho sembli, un entrenament de concentració de vuit minuts seguits.</p>

<h2>emocions amb sortida</h2>
<p>Ballar és un llenguatge: permet expressar alegria, ràbia, por o tendresa sense necessitat de paraules. Per als nens — que sovint senten més del que saben explicar — això és una vàlvula i una eina. La dansa s'associa a menys estrès i més benestar emocional a totes les edats. <strong>A la sala es veu així:</strong> hi ha nens que entren carregats del dia d'escola i surten lleugers. Les famílies ho descriuen igual: «surt diferent».</p>

<h2>confiança que es construeix pas a pas</h2>
<p>Cada setmana hi ha un petit repte assolible: un pas nou, un gir que ahir no sortia. Aquesta acumulació de «me n'he sortit» és la matèria de què està feta l'autoestima. I un cop l'any, l'escenari: assajar, posar-se el vestuari i ballar davant del públic és una lliçó de valentia que es queda per sempre. <strong>A la sala es veu així:</strong> les cares en acabar el festival ho diuen tot.</p>

<h2>un grup on pertànyer</h2>
<p>La dansa d'escola és una activitat d'equip encoberta: es balla junts, es compta amb l'altra, es celebra en grup. Els companys de dansa sovint es converteixen en la colla de tota la infància — a l'escola tenim amistats que han crescut de la <a href="/dansa-infantil/">iniciació</a> fins als grups juvenils. I això, que no surt a cap estudi, potser és el benefici més gran de tots.</p>
""",
        "faqs": [
            ("la dansa és prou exercici físic per a un nen?",
             "Sí: una classe de dansa treballa resistència, força, flexibilitat i coordinació — i compta com l'activitat física regular que recomanen els pediatres, amb l'avantatge que als nens no els sembla «fer exercici», els sembla jugar amb música."),
            ("la dansa pot ajudar un nen amb poca confiança?",
             "És un dels casos on més es nota: els reptes petits i assolibles de cada setmana, el grup estable i l'experiència de l'escenari construeixen seguretat de manera natural. En parlem més a fons a l'article sobre dansa i timidesa."),
            ("i si només ve a passar-s'ho bé, sense cap objectiu?",
             "Perfecte — aquest és exactament el pla. Tots els beneficis d'aquest article arriben sols, de propina, mentre es diverteixen. La dansa no cal que porti enlloc: ja és el lloc."),
        ],

        "title_es": "beneficios de la danza para niños, según la ciencia · escola de dansa cristina colomé",
        "desc_es": "Qué dice la investigación sobre la danza en la infancia: desarrollo motor, memoria y funciones ejecutivas, gestión emocional, confianza y vínculo social. Y cómo lo vemos cada día en la sala.",
        "h1_es": "los beneficios de la danza para niños, según la ciencia",
        "intro_es": "Llevamos más de 25 años viendo qué hace la danza en las criaturas. Ahora la investigación le pone nombres: motricidad, memoria, emociones, confianza. Te lo contamos sin bata blanca.",
        "excerpt_es": "Motricidad, memoria, gestión emocional, confianza: lo que la investigación dice de la danza en la infancia — y cómo lo vemos cada día en la sala.",
        "cos_es": """
<p>En la escuela no necesitamos estudios para saber que la danza transforma a los niños: lo vemos cada tarde. Pero es bonito comprobar que, cuando los investigadores se ponen, encuentran exactamente lo que nosotros observamos desde hace décadas. Aquí va el resumen — la ciencia en cursiva, la sala de danza en negrita.</p>

<h2>un cuerpo que aprende a hacerse suyo</h2>
<p>La danza es de las actividades más completas que existen para el desarrollo motor: trabaja equilibrio, coordinación, lateralidad, postura y conciencia corporal a la vez — y lo hace con música, que lo hace todo más fácil. En una época de pantallas y ratos sentados, una hora de danza es una hora de movimiento de calidad, variado y progresivo. <strong>En la sala se ve así:</strong> la niña que en septiembre tropezaba con sus propios pies, en el festival de final de curso gira, salta y aterriza donde toca.</p>

<h2>un cerebro que baila</h2>
<p>Aprender coreografías es un ejercicio cognitivo de primera: memoria de secuencias, atención sostenida, anticipación, adaptación a los errores en tiempo real. Los estudios sobre danza y desarrollo infantil apuntan a mejoras en la memoria de trabajo y las funciones ejecutivas — las mismas que luego usan para estudiar. <strong>En la sala se ve así:</strong> «¿te has aprendido la coreo entera?» es, sin que lo parezca, un entrenamiento de concentración de ocho minutos seguidos.</p>

<h2>emociones con salida</h2>
<p>Bailar es un lenguaje: permite expresar alegría, rabia, miedo o ternura sin necesidad de palabras. Para los niños — que a menudo sienten más de lo que saben explicar — eso es una válvula y una herramienta. La danza se asocia a menos estrés y más bienestar emocional a todas las edades. <strong>En la sala se ve así:</strong> hay niños que entran cargados del día de colegio y salen ligeros. Las familias lo describen igual: «sale diferente».</p>

<h2>confianza que se construye paso a paso</h2>
<p>Cada semana hay un pequeño reto alcanzable: un paso nuevo, un giro que ayer no salía. Esa acumulación de «lo he conseguido» es la materia de la que está hecha la autoestima. Y una vez al año, el escenario: ensayar, ponerse el vestuario y bailar ante el público es una lección de valentía que se queda para siempre. <strong>En la sala se ve así:</strong> las caras al terminar el festival lo dicen todo.</p>

<h2>un grupo al que pertenecer</h2>
<p>La danza de escuela es una actividad de equipo encubierta: se baila juntos, se cuenta con la otra, se celebra en grupo. Las compañeras de danza a menudo se convierten en la pandilla de toda la infancia — en la escuela tenemos amistades que han crecido de la <a href="/es/danza-infantil/">iniciación</a> hasta los grupos juveniles. Y eso, que no sale en ningún estudio, quizá es el beneficio más grande de todos.</p>
""",
        "faqs_es": [
            ("¿la danza es suficiente ejercicio físico para un niño?",
             "Sí: una clase de danza trabaja resistencia, fuerza, flexibilidad y coordinación — y cuenta como la actividad física regular que recomiendan los pediatras, con la ventaja de que a los niños no les parece «hacer ejercicio», les parece jugar con música."),
            ("¿la danza puede ayudar a un niño con poca confianza?",
             "Es uno de los casos donde más se nota: los retos pequeños y alcanzables de cada semana, el grupo estable y la experiencia del escenario construyen seguridad de manera natural. Hablamos de ello a fondo en el artículo sobre danza y timidez."),
            ("¿y si solo viene a pasarlo bien, sin ningún objetivo?",
             "Perfecto — ese es exactamente el plan. Todos los beneficios de este artículo llegan solos, de propina, mientras se divierten. La danza no hace falta que lleve a ningún sitio: ya es el sitio."),
        ],
    },
    {
        "slug": "examens-rad-ballet",
        "slug_es": "examenes-rad-ballet",
        "categoria": "l'escola",
        "categoria_es": "la escuela",
        "data": "2026-08-05",
        "data_ca": "5 d'agost de 2026",
        "data_es": "5 de agosto de 2026",
        "minuts": 5,
        "nom_wa": "ballet clàssic",
        "nom_wa_es": "ballet clásico",
        "og": "blog-examens-rad.jpg",
        "img": "blog-examens-rad.jpg",
        "img_alt": "Puntes de ballet de setí rosa al costat d'un certificat amb llaç granat a terra d'una sala de dansa",
        "img_alt_es": "Puntas de ballet de satén rosa junto a un certificado con lazo granate en el suelo de una sala de danza",
        "related_pagines": ["ballet-classic", "dansa-infantil", "horaris"],
        "related_posts": ["triar-estil-dansa-fill", "a-quina-edat-comencar-dansa"],

        "title": "què són els exàmens RAD de ballet i com els preparem · escola de dansa cristina colomé",
        "desc": "Els exàmens de la Royal Academy of Dance (RAD) explicats per a famílies: què són, què aporten a l'alumna, com és el dia de l'examen i com preparem els grups a l'escola. Sense mites.",
        "h1": "què són els exàmens RAD i com els preparem",
        "intro": "Un títol de ballet reconegut a tot el món, explicat sense solemnitat: què són els exàmens de la Royal Academy of Dance, què hi guanya l'alumna i com ho vivim a l'escola.",
        "excerpt": "Els exàmens de la Royal Academy of Dance explicats per a famílies: què aporten, com és el gran dia i com els preparem — sense mites ni solemnitat.",
        "cos": """
<p>Quan diem a una família que la seva filla pot preparar «els RAD», la primera reacció sol ser una barreja d'orgull i pànic. Tranquils: no és una oposició, és una de les experiències més formatives que pot viure una alumna de clàssic. Us ho expliquem com ho expliquem a les mares i pares a recepció.</p>

<h2>què és la RAD</h2>
<p>La <strong>Royal Academy of Dance</strong> és una de les institucions de dansa més prestigioses del món, fundada a Londres el 1920, amb presència a desenes de països. El seu programa d'exàmens estableix nivells progressius amb un temari precís, i els avaluen <strong>examinadores oficials de la RAD</strong>. El certificat que se n'obté és el mateix a Barcelona que a Londres o a Sydney: un estàndard internacional.</p>

<h2>què hi guanya l'alumna (a banda del títol)</h2>
<ul>
<li><strong>Un objectiu amb data.</strong> Preparar un examen dona sentit al curs: cada exercici té un perquè, i l'esforç té una meta visible.</li>
<li><strong>Tècnica polida de veritat.</strong> El temari obliga a treballar cada detall fins que està madur — el salt de qualitat d'un curs d'examen es nota anys després.</li>
<li><strong>Serenitat sota pressió.</strong> Presentar-se davant d'una examinadora, sola o en grup petit, és un entrenament d'aplom que serveix per a la dansa i per a la vida.</li>
<li><strong>Un reconeixement objectiu.</strong> La nota no la posa la seva professora que se l'estima: la posa una experta externa. Aprovar té un gust especial.</li>
</ul>

<h2>com ho preparem a l'escola</h2>
<p>La preparació s'integra al curs de <a href="/ballet-classic/">ballet clàssic</a>: les alumnes dels grups d'examen treballen el temari del seu nivell dins les classes habituals, amb intensificació els mesos previs. La decisió de presentar-se es pren conjuntament — professora, alumna i família — i mai per pressió: <strong>l'examen és una oportunitat, no una obligació</strong>. Qui no s'examina segueix el curs amb tota normalitat.</p>

<h2>com és el gran dia</h2>
<p>L'examen dura uns 20-40 minuts segons el nivell: les alumnes entren en grups petits, amb l'uniforme del seu nivell i el número prendat, i executen el programa treballat. Setmanes després arriba el resultat amb el certificat i el desglossament de l'avaluació. I sí: els nervis del dia abans i l'abraçada de després formen part del ritual — com a totes les coses que valen la pena.</p>
""",
        "faqs": [
            ("l'examen RAD és obligatori per fer ballet a l'escola?",
             "No, en absolut: és una oportunitat per a qui la vol. Les alumnes que no s'examinen segueixen les classes amb tota normalitat, i la decisió es pren sempre entre professora, alumna i família."),
            ("a partir de quina edat o nivell es pot examinar?",
             "La RAD té nivells des d'infantil fins a graus avançats: la professora proposa el moment en què cada alumna té el nivell madur. No hi ha pressa — l'examen es fa quan pot ser una bona experiència."),
            ("serveix d'alguna cosa el certificat RAD?",
             "És un estàndard internacional: acredita el nivell de ballet en qualsevol país i és la base per a qui més endavant vulgui fer el camí de la dansa amb més serietat. I encara que no es vagi per aquest camí, el que queda — tècnica, disciplina, aplom — ja ha valgut la pena."),
        ],

        "title_es": "qué son los exámenes RAD de ballet y cómo los preparamos · escola de dansa cristina colomé",
        "desc_es": "Los exámenes de la Royal Academy of Dance (RAD) explicados para familias: qué son, qué aportan a la alumna, cómo es el día del examen y cómo preparamos los grupos en la escuela. Sin mitos.",
        "h1_es": "qué son los exámenes RAD y cómo los preparamos",
        "intro_es": "Un título de ballet reconocido en todo el mundo, explicado sin solemnidad: qué son los exámenes de la Royal Academy of Dance, qué gana la alumna y cómo lo vivimos en la escuela.",
        "excerpt_es": "Los exámenes de la Royal Academy of Dance explicados para familias: qué aportan, cómo es el gran día y cómo los preparamos — sin mitos ni solemnidad.",
        "cos_es": """
<p>Cuando le decimos a una familia que su hija puede preparar «los RAD», la primera reacción suele ser una mezcla de orgullo y pánico. Tranquilos: no es una oposición, es una de las experiencias más formativas que puede vivir una alumna de clásico. Os lo contamos como se lo contamos a las madres y padres en recepción.</p>

<h2>qué es la RAD</h2>
<p>La <strong>Royal Academy of Dance</strong> es una de las instituciones de danza más prestigiosas del mundo, fundada en Londres en 1920, con presencia en decenas de países. Su programa de exámenes establece niveles progresivos con un temario preciso, y los evalúan <strong>examinadoras oficiales de la RAD</strong>. El certificado que se obtiene es el mismo en Barcelona que en Londres o en Sídney: un estándar internacional.</p>

<h2>qué gana la alumna (además del título)</h2>
<ul>
<li><strong>Un objetivo con fecha.</strong> Preparar un examen da sentido al curso: cada ejercicio tiene un porqué, y el esfuerzo tiene una meta visible.</li>
<li><strong>Técnica pulida de verdad.</strong> El temario obliga a trabajar cada detalle hasta que está maduro — el salto de calidad de un curso de examen se nota años después.</li>
<li><strong>Serenidad bajo presión.</strong> Presentarse ante una examinadora, sola o en grupo pequeño, es un entrenamiento de aplomo que sirve para la danza y para la vida.</li>
<li><strong>Un reconocimiento objetivo.</strong> La nota no la pone su profesora que la quiere: la pone una experta externa. Aprobar tiene un sabor especial.</li>
</ul>

<h2>cómo lo preparamos en la escuela</h2>
<p>La preparación se integra en el curso de <a href="/es/ballet-clasico/">ballet clásico</a>: las alumnas de los grupos de examen trabajan el temario de su nivel dentro de las clases habituales, con intensificación los meses previos. La decisión de presentarse se toma conjuntamente — profesora, alumna y familia — y nunca por presión: <strong>el examen es una oportunidad, no una obligación</strong>. Quien no se examina sigue el curso con total normalidad.</p>

<h2>cómo es el gran día</h2>
<p>El examen dura unos 20-40 minutos según el nivel: las alumnas entran en grupos pequeños, con el uniforme de su nivel y el número prendido, y ejecutan el programa trabajado. Semanas después llega el resultado con el certificado y el desglose de la evaluación. Y sí: los nervios del día antes y el abrazo de después forman parte del ritual — como en todas las cosas que valen la pena.</p>
""",
        "faqs_es": [
            ("¿el examen RAD es obligatorio para hacer ballet en la escuela?",
             "No, en absoluto: es una oportunidad para quien la quiere. Las alumnas que no se examinan siguen las clases con total normalidad, y la decisión se toma siempre entre profesora, alumna y familia."),
            ("¿a partir de qué edad o nivel se puede examinar?",
             "La RAD tiene niveles desde infantil hasta grados avanzados: la profesora propone el momento en que cada alumna tiene el nivel maduro. No hay prisa — el examen se hace cuando puede ser una buena experiencia."),
            ("¿sirve de algo el certificado RAD?",
             "Es un estándar internacional: acredita el nivel de ballet en cualquier país y es la base para quien más adelante quiera tomarse el camino de la danza más en serio. Y aunque no se vaya por ese camino, lo que queda — técnica, disciplina, aplomo — ya ha valido la pena."),
        ],
    },
    {
        "slug": "dansa-i-timidesa",
        "slug_es": "danza-y-timidez",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-08-12",
        "data_ca": "12 d'agost de 2026",
        "data_es": "12 de agosto de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-timidesa-escenari.jpg",
        "img": "blog-timidesa-escenari.jpg",
        "img_alt": "Un teló de vellut granat entreobert amb un feix de llum càlida que il·lumina l'escenari de fusta",
        "img_alt_es": "Un telón de terciopelo granate entreabierto con un haz de luz cálida que ilumina el escenario de madera",
        "related_pagines": ["dansa-infantil", "musical-interpretacio", "formacio-escenica"],
        "related_posts": ["beneficis-dansa-nens", "a-quina-edat-comencar-dansa"],

        "title": "dansa i timidesa: un nen vergonyós dalt de l'escenari · escola de dansa cristina colomé",
        "desc": "Per què la dansa és una de les millors eines per a nens tímids: grup estable, llenguatge sense paraules, reptes petits i l'experiència transformadora de l'escenari. Explicat des de la sala.",
        "h1": "dansa i timidesa: quan un nen vergonyós puja a l'escenari",
        "intro": "«És que la meva filla és molt tímida...» — ens ho diuen com un dubte, i és el millor motiu per venir. El que hem après en 25 anys de veure nens vergonyosos trobar el seu lloc.",
        "excerpt": "«És que és molt tímida...» — ens ho diuen com un dubte i és el millor motiu per venir. El que passa quan un nen vergonyós troba el seu lloc a la sala.",
        "cos": """
<p>Hi ha una escena que es repeteix cada curs: una família a recepció, un nen mig amagat darrere la cama del pare, i la frase — «és que és molt tímid, no sé si això és per a ell». La nostra resposta, després de dècades veient-ho, és sempre la mateixa: la dansa no és <em>malgrat</em> la timidesa; sovint és <em>la millor resposta</em> a la timidesa. I no perquè la «curi» — la timidesa no és cap malaltia — sinó perquè li dona al nen exactament el que necessita per estar bé sent com és.</p>

<h2>un lloc on no cal parlar</h2>
<p>La majoria d'activitats socials demanen paraules, i és just on el nen tímid pateix. A la sala de dansa la conversa és una altra: la música mana, el cos respon, i ningú no espera que diguis res enginyós. Molts nens vergonyosos descobreixen ballant que <strong>tenen moltes coses a dir — només que no eren amb paraules</strong>.</p>

<h2>un grup petit, estable i previsible</h2>
<p>El que espanta la timidesa és la incertesa social: gent nova, situacions obertes. Una classe de dansa és el contrari — les mateixes companyes cada setmana, la mateixa professora, una estructura que es repeteix i es domina. Aquesta previsibilitat és un matalàs: quan l'entorn és segur, el nen tímid es desplega. A vegades triga tres setmanes; a vegades, tres mesos. Sempre arriba.</p>

<h2>la confiança no es predica: s'acumula</h2>
<p>A un nen insegur no li serveix que li diguin «tu pots!». Li serveix comprovar-ho. La dansa és una màquina de petites comprovacions: aquesta setmana el gir, l'altra el pas nou, després la coreografia sencera. Cada «m'ha sortit» és un maó. No es nota de un dia per l'altre — es nota al cap d'un curs, quan la mateixa criatura que no aixecava la mirada demana posar-se a primera fila.</p>

<h2>i llavors arriba l'escenari</h2>
<p>El festival de final de curs és el capítol que cap família tímida no es creu per endavant. Setmanes d'assaig, un vestuari, el teló, els llums — i el nen que «no parlava amb ningú» ballant davant de centenars de persones. No perquè hagi deixat de ser tímid: <strong>perquè dalt de l'escenari no hi puja sol — hi puja amb el seu grup, fent una cosa que domina</strong>. I l'ovació que ve després val per mil xerrades motivacionals. Les mares ens ho diuen amb llàgrimes als ulls cada juny, i cada juny els responem el mateix: nosaltres només hem posat la música; això ho ha fet ell.</p>

<h2>per on començar</h2>
<p>Si el teu fill o filla és dels de darrere la cama, comença suau: una <a href="/dansa-infantil/">classe del seu grup d'edat</a>, sense pressa i sense públic. La primera classe és gratuïta, i si el primer dia només mira, també val: mirar és la primera manera de participar dels tímids. La resta arriba sola — nosaltres ho hem vist centenars de vegades.</p>
""",
        "faqs": [
            ("i si arriba el dia del festival i no vol sortir a l'escenari?",
             "No passa gairebé mai — el grup i la coreografia dominada fan de xarxa — però si passa, no es força: pot mirar des de dins amb les companyes. Sovint qui no volia sortir al desembre és qui més gaudeix al juny."),
            ("millor una activitat individual o de grup per a un nen tímid?",
             "El grup petit i estable de la dansa dona el millor dels dos mons: treball personal dins d'un col·lectiu segur, sense l'exposició d'un esport de competició ni la solitud d'una activitat individual."),
            ("quant triga a «obrir-se» un nen tímid a dansa?",
             "Cada nen té el seu ritme: n'hi ha que a la tercera classe ja canten, d'altres que necessiten un trimestre. La clau és no tenir pressa — la constància setmanal fa la feina sola."),
        ],

        "title_es": "danza y timidez: un niño vergonzoso sobre el escenario · escola de dansa cristina colomé",
        "desc_es": "Por qué la danza es una de las mejores herramientas para niños tímidos: grupo estable, lenguaje sin palabras, retos pequeños y la experiencia transformadora del escenario. Contado desde la sala.",
        "h1_es": "danza y timidez: cuando un niño vergonzoso sube al escenario",
        "intro_es": "«Es que mi hija es muy tímida...» — nos lo dicen como una duda, y es el mejor motivo para venir. Lo que hemos aprendido en 25 años viendo a niños vergonzosos encontrar su lugar.",
        "excerpt_es": "«Es que es muy tímida...» — nos lo dicen como una duda y es el mejor motivo para venir. Lo que pasa cuando un niño vergonzoso encuentra su lugar en la sala.",
        "cos_es": """
<p>Hay una escena que se repite cada curso: una familia en recepción, un niño medio escondido detrás de la pierna del padre, y la frase — «es que es muy tímido, no sé si esto es para él». Nuestra respuesta, después de décadas viéndolo, es siempre la misma: la danza no es <em>a pesar de</em> la timidez; a menudo es <em>la mejor respuesta</em> a la timidez. Y no porque la «cure» — la timidez no es ninguna enfermedad — sino porque le da al niño exactamente lo que necesita para estar bien siendo como es.</p>

<h2>un lugar donde no hace falta hablar</h2>
<p>La mayoría de actividades sociales piden palabras, y es justo donde el niño tímido sufre. En la sala de danza la conversación es otra: la música manda, el cuerpo responde, y nadie espera que digas nada ingenioso. Muchos niños vergonzosos descubren bailando que <strong>tienen muchas cosas que decir — solo que no eran con palabras</strong>.</p>

<h2>un grupo pequeño, estable y previsible</h2>
<p>Lo que asusta a la timidez es la incertidumbre social: gente nueva, situaciones abiertas. Una clase de danza es lo contrario — las mismas compañeras cada semana, la misma profesora, una estructura que se repite y se domina. Esa previsibilidad es un colchón: cuando el entorno es seguro, el niño tímido se despliega. A veces tarda tres semanas; a veces, tres meses. Siempre llega.</p>

<h2>la confianza no se predica: se acumula</h2>
<p>A un niño inseguro no le sirve que le digan «¡tú puedes!». Le sirve comprobarlo. La danza es una máquina de pequeñas comprobaciones: esta semana el giro, la otra el paso nuevo, después la coreografía entera. Cada «me ha salido» es un ladrillo. No se nota de un día para otro — se nota al cabo de un curso, cuando la misma criatura que no levantaba la mirada pide ponerse en primera fila.</p>

<h2>y entonces llega el escenario</h2>
<p>El festival de final de curso es el capítulo que ninguna familia tímida se cree de antemano. Semanas de ensayo, un vestuario, el telón, las luces — y el niño que «no hablaba con nadie» bailando delante de cientos de personas. No porque haya dejado de ser tímido: <strong>porque al escenario no sube solo — sube con su grupo, haciendo algo que domina</strong>. Y la ovación que viene después vale por mil charlas motivacionales. Las madres nos lo dicen con lágrimas en los ojos cada junio, y cada junio les respondemos lo mismo: nosotros solo hemos puesto la música; esto lo ha hecho él.</p>

<h2>por dónde empezar</h2>
<p>Si tu hijo o hija es de los de detrás de la pierna, empieza suave: una <a href="/es/danza-infantil/">clase de su grupo de edad</a>, sin prisa y sin público. La primera clase es gratuita, y si el primer día solo mira, también vale: mirar es la primera manera de participar de los tímidos. El resto llega solo — nosotros lo hemos visto cientos de veces.</p>
""",
        "faqs_es": [
            ("¿y si llega el día del festival y no quiere salir al escenario?",
             "No pasa casi nunca — el grupo y la coreografía dominada hacen de red — pero si pasa, no se fuerza: puede mirar desde dentro con las compañeras. A menudo quien no quería salir en diciembre es quien más disfruta en junio."),
            ("¿mejor una actividad individual o de grupo para un niño tímido?",
             "El grupo pequeño y estable de la danza da lo mejor de los dos mundos: trabajo personal dentro de un colectivo seguro, sin la exposición de un deporte de competición ni la soledad de una actividad individual."),
            ("¿cuánto tarda en «abrirse» un niño tímido en danza?",
             "Cada niño tiene su ritmo: hay quien a la tercera clase ya canta, y quien necesita un trimestre. La clave es no tener prisa — la constancia semanal hace el trabajo sola."),
        ],
    },
    {
        "slug": "barre-entrenament-ballet",
        "slug_es": "barre-entrenamiento-ballet",
        "categoria": "adults",
        "categoria_es": "adultos",
        "data": "2026-08-19",
        "data_ca": "19 d'agost de 2026",
        "data_es": "19 de agosto de 2026",
        "minuts": 4,
        "nom_wa": "barre",
        "nom_wa_es": "barre",
        "og": "blog-barre.jpg",
        "img": "blog-barre.jpg",
        "img_alt": "Peus d'una adulta amb mitjons antilliscants posant-se de puntetes al costat d'una barra de ballet amb llum de matí",
        "img_alt_es": "Pies de una adulta con calcetines antideslizantes poniéndose de puntillas junto a una barra de ballet con luz de mañana",
        "related_pagines": ["cos-benestar", "dansa-adults", "horaris"],
        "related_posts": ["comencar-dansa-adults"],

        "title": "barre: exercicis de dansa per tonificar (i 5 per fer a casa) · escola de dansa cristina colomé",
        "desc": "Exercicis de dansa per tonificar i millorar la postura sense impacte: què és el barre, 5 exercicis per fer a casa amb una cadira i les classes de matí a la nostra escola de Barcelona.",
        "h1": "barre: exercicis de dansa per tonificar (i 5 per fer a casa)",
        "intro": "Tonifica com el gimnàs, allarga com el ioga i s'entrena amb música vora una barra de ballet. El barre és l'entrenament de moda a mig món — i tenim els matins reservats per a ell.",
        "excerpt": "Tonifica com el gimnàs, allarga com el ioga i s'entrena vora una barra de ballet. Què és el barre, com és una classe i per què enganxa tant.",
        "cos": """
<p>Si has sentit a parlar del barre i t'imagines una classe de ballet per a experts, esborra la imatge: el barre és un <strong>entrenament físic</strong> que agafa del ballet la barra, la música i l'elegància — i deixa fora les coreografies i la pressió. No cal haver ballat mai. Cal tenir ganes de sortir de la classe més llarg, més fort i més recte del que has entrat.</p>

<h2>què és exactament</h2>
<p>El barre combina exercicis de força inspirats en la tècnica del ballet (pliés, relevés, treball de cames i glutis a la barra) amb pilates, estiraments i treball de centre. La fórmula és característica: <strong>moviments petits, moltes repeticions, zero impacte</strong>. Aquella tremolor de cames del minut quinze és la firma de la casa — i el motiu que funcioni.</p>

<h2>què hi guanyaràs</h2>
<ul>
<li><strong>To muscular sense volum:</strong> cames, glutis, abdomen i braços treballats amb el pes del cos, a l'estil allargat de les ballarines.</li>
<li><strong>Postura:</strong> el treball a la barra recol·loca esquena i espatlles — ho notaràs assegut a la feina.</li>
<li><strong>Flexibilitat i equilibri:</strong> cada sessió acaba estirant el que has enfortit; el cos ho agraeix amb anys de propina.</li>
<li><strong>Articulacions contentes:</strong> en ser de baix impacte, és ideal si véns de lesions, del sedentarisme o simplement no vols castigar genolls.</li>
</ul>

<h2>per a qui és</h2>
<p>Per a tothom, i ho diem literalment: dels 20 als 70 i escaig, gent que no ha fet mai exercici i esportistes que busquen complement. Cada exercici té versions per a cada nivell, així que la classe s'adapta a tu i no al revés. I si t'agrada la música i l'estètica de la dansa però «ballar» et fa mandra o vergonya, el barre és la teva porta: <strong>tot el bo del ballet, sense haver de ballar</strong>.</p>

<h2>5 exercicis de dansa per fer a casa</h2>
<p>Per tastar-ho no et cal res més que una <strong>cadira amb respatller</strong> (farà de barra), uns mitjons i deu minuts. Fes-los a poc a poc, amb l'esquena llarga i respirant. Si alguna cosa fa mal, para.</p>
<ul>
<li><strong>Pliés.</strong> Dret, amb una mà al respatller, els talons junts i les puntes cap enfora. Doblega els genolls cap als costats, sense aixecar els talons, i torna a pujar estirant les cames. 2 sèries de 10.</li>
<li><strong>Relevés.</strong> Amb els peus en paral·lel, puja a mitja punta, aguanta dos segons i baixa a poc a poc, sense deixar caure el pes. 2 sèries de 12. Treballa turmells, bessons i equilibri.</li>
<li><strong>Tendus.</strong> Llisca un peu cap endavant per terra fins que només toqui la punta, i torna a tancar. Després cap al costat i cap enrere. 8 de cada, i canvia de cama.</li>
<li><strong>Passé amb equilibri.</strong> Puja un peu fins al genoll de l'altra cama, amb el genoll obert cap al costat, i intenta deixar anar la cadira uns segons. 5 per cama.</li>
<li><strong>Port de bras i estirament.</strong> Per acabar, aixeca un braç per sobre del cap i inclina el tronc cap al costat contrari, respirant a fons. Fes-ho 4 vegades per costat.</li>
</ul>
<p>Són exercicis de base de qualsevol classe de ballet, i justament per això funcionen: <strong>petits, controlats i repetits</strong>. A classe la professora et corregeix la col·locació, i és aquí on fan de debò l'efecte.</p>

<h2>quan i on</h2>
<p>A l'escola el barre viu als <strong>matins: dilluns i dimecres a les 10 h</strong> — l'hora perfecta si tens els vespres ocupats o vols començar el dia amb el cos posat a lloc. Forma part de la família de <a href="/cos-benestar/">cos i benestar</a>, juntament amb el ioga i la zumba, i com tot a l'escola, <strong>la primera classe és gratuïta</strong>. Vine amb roba còmoda i mitjons: la barra t'espera.</p>
""",
        "faqs": [
            ("cal haver fet ballet per fer barre?",
             "No, gens: el barre agafa la barra i l'estil del ballet, però és un entrenament físic sense coreografies. La majoria d'alumnes no han ballat mai."),
            ("el barre és un exercici complet o cal combinar-lo amb res més?",
             "És molt complet: força, flexibilitat, equilibri i postura en una mateixa sessió. Dues classes per setmana (dilluns i dimecres) són una rutina rodona per si sola."),
            ("estic embarassada o em recupero d'una lesió: puc fer barre?",
             "En ser de baix impacte, el barre sol ser una gran opció en aquestes situacions — sempre amb el vistiplau del teu metge i avisant la professora, que t'adaptarà els exercicis."),
            ("quins exercicis de dansa puc fer a casa?",
             "Els de base del ballet, amb una cadira com a barra: pliés, relevés, tendus, passé amb equilibri i un estirament de braços per acabar. Deu minuts, a poc a poc i amb l'esquena llarga. A classe la professora et corregeix la col·locació, i és on fan de debò l'efecte."),
        ],

        "title_es": "barre: ejercicios de danza para tonificar (y 5 para casa) · escola de dansa cristina colomé",
        "desc_es": "Ejercicios de danza para tonificar y mejorar la postura sin impacto: qué es el barre, 5 ejercicios para hacer en casa con una silla y las clases de mañana en nuestra escuela de Barcelona.",
        "h1_es": "barre: ejercicios de danza para tonificar (y 5 para hacer en casa)",
        "intro_es": "Tonifica como el gimnasio, alarga como el yoga y se entrena con música junto a una barra de ballet. El barre es el entrenamiento de moda en medio mundo — y tenemos las mañanas reservadas para él.",
        "excerpt_es": "Tonifica como el gimnasio, alarga como el yoga y se entrena junto a una barra de ballet. Qué es el barre, cómo es una clase y por qué engancha tanto.",
        "cos_es": """
<p>Si has oído hablar del barre y te imaginas una clase de ballet para expertos, borra la imagen: el barre es un <strong>entrenamiento físico</strong> que toma del ballet la barra, la música y la elegancia — y deja fuera las coreografías y la presión. No hace falta haber bailado nunca. Hace falta tener ganas de salir de la clase más largo, más fuerte y más recto de lo que has entrado.</p>

<h2>qué es exactamente</h2>
<p>El barre combina ejercicios de fuerza inspirados en la técnica del ballet (pliés, relevés, trabajo de piernas y glúteos en la barra) con pilates, estiramientos y trabajo de centro. La fórmula es característica: <strong>movimientos pequeños, muchas repeticiones, cero impacto</strong>. Ese temblor de piernas del minuto quince es la firma de la casa — y el motivo de que funcione.</p>

<h2>qué ganarás</h2>
<ul>
<li><strong>Tono muscular sin volumen:</strong> piernas, glúteos, abdomen y brazos trabajados con el peso del cuerpo, al estilo alargado de las bailarinas.</li>
<li><strong>Postura:</strong> el trabajo en la barra recoloca espalda y hombros — lo notarás sentado en el trabajo.</li>
<li><strong>Flexibilidad y equilibrio:</strong> cada sesión termina estirando lo que has fortalecido; el cuerpo lo agradece con años de propina.</li>
<li><strong>Articulaciones contentas:</strong> al ser de bajo impacto, es ideal si vienes de lesiones, del sedentarismo o simplemente no quieres castigar rodillas.</li>
</ul>

<h2>para quién es</h2>
<p>Para todo el mundo, y lo decimos literalmente: de los 20 a los 70 y pico, gente que no ha hecho nunca ejercicio y deportistas que buscan complemento. Cada ejercicio tiene versiones para cada nivel, así que la clase se adapta a ti y no al revés. Y si te gusta la música y la estética de la danza pero «bailar» te da pereza o vergüenza, el barre es tu puerta: <strong>todo lo bueno del ballet, sin tener que bailar</strong>.</p>

<h2>5 ejercicios de danza para hacer en casa</h2>
<p>Para probarlo no necesitas nada más que una <strong>silla con respaldo</strong> (hará de barra), unos calcetines y diez minutos. Hazlos despacio, con la espalda larga y respirando. Si algo duele, para.</p>
<ul>
<li><strong>Pliés.</strong> De pie, con una mano en el respaldo, los talones juntos y las puntas hacia fuera. Dobla las rodillas hacia los lados, sin levantar los talones, y vuelve a subir estirando las piernas. 2 series de 10.</li>
<li><strong>Relevés.</strong> Con los pies en paralelo, sube a media punta, aguanta dos segundos y baja despacio, sin dejar caer el peso. 2 series de 12. Trabaja tobillos, gemelos y equilibrio.</li>
<li><strong>Tendus.</strong> Desliza un pie hacia delante por el suelo hasta que solo toque la punta, y vuelve a cerrar. Después hacia el lado y hacia atrás. 8 de cada, y cambia de pierna.</li>
<li><strong>Passé con equilibrio.</strong> Sube un pie hasta la rodilla de la otra pierna, con la rodilla abierta hacia el lado, e intenta soltar la silla unos segundos. 5 por pierna.</li>
<li><strong>Port de bras y estiramiento.</strong> Para terminar, levanta un brazo por encima de la cabeza e inclina el tronco hacia el lado contrario, respirando a fondo. Hazlo 4 veces por lado.</li>
</ul>
<p>Son ejercicios de base de cualquier clase de ballet, y precisamente por eso funcionan: <strong>pequeños, controlados y repetidos</strong>. En clase la profesora te corrige la colocación, y es ahí donde hacen efecto de verdad.</p>

<h2>cuándo y dónde</h2>
<p>En la escuela el barre vive en las <strong>mañanas: lunes y miércoles a las 10 h</strong> — la hora perfecta si tienes las tardes ocupadas o quieres empezar el día con el cuerpo puesto en su sitio. Forma parte de la familia de <a href="/es/cuerpo-bienestar/">cuerpo y bienestar</a>, junto con el yoga y la zumba, y como todo en la escuela, <strong>la primera clase es gratuita</strong>. Ven con ropa cómoda y calcetines: la barra te espera.</p>
""",
        "faqs_es": [
            ("¿hay que haber hecho ballet para hacer barre?",
             "No, para nada: el barre toma la barra y el estilo del ballet, pero es un entrenamiento físico sin coreografías. La mayoría de alumnas no han bailado nunca."),
            ("¿el barre es un ejercicio completo o hay que combinarlo con algo más?",
             "Es muy completo: fuerza, flexibilidad, equilibrio y postura en una misma sesión. Dos clases por semana (lunes y miércoles) son una rutina redonda por sí sola."),
            ("estoy embarazada o me recupero de una lesión: ¿puedo hacer barre?",
             "Al ser de bajo impacto, el barre suele ser una gran opción en estas situaciones — siempre con el visto bueno de tu médico y avisando a la profesora, que te adaptará los ejercicios."),
            ("¿qué ejercicios de danza puedo hacer en casa?",
             "Los de base del ballet, con una silla como barra: pliés, relevés, tendus, passé con equilibrio y un estiramiento de brazos para terminar. Diez minutos, despacio y con la espalda larga. En clase la profesora te corrige la colocación, y es donde hacen efecto de verdad."),
        ],
    },
    {
        "slug": "classe-de-prova-gratuita",
        "slug_es": "clase-de-prueba-gratuita",
        "categoria": "l'escola",
        "categoria_es": "la escuela",
        "data": "2026-08-26",
        "data_ca": "26 d'agost de 2026",
        "data_es": "26 de agosto de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-classe-prova.jpg",
        "img": "blog-classe-prova.jpg",
        "img_alt": "Una jaqueta de punt granat penjada a la barra de ballet de fusta, amb llum càlida de finestra",
        "img_alt_es": "Una chaqueta de punto granate colgada en la barra de ballet de madera, con luz cálida de ventana",
        "related_pagines": ["horaris", "dansa-infantil", "dansa-adults"],
        "related_posts": ["primer-dia-classe-dansa", "comencar-dansa-adults"],

        "title": "com és la classe de prova gratuïta (i per què la fem) · escola de dansa cristina colomé",
        "desc": "La primera classe a la nostra escola de dansa de Barcelona és gratuïta i sense compromís: com reservar-la, què passa quan arribes, què valorar en sortir i per què fa 25 anys que la regalem.",
        "h1": "com és la classe de prova (i per què és gratuïta)",
        "intro": "Cap decisió a cegues: a l'escola, la primera classe de qualsevol disciplina és gratis. T'expliquem com va, què mirar-hi — i el motiu de fons pel qual fa dècades que la regalem.",
        "excerpt": "Cap decisió a cegues: la primera classe de qualsevol disciplina és gratis. Com va, què mirar-hi i el motiu de fons pel qual fa dècades que la regalem.",
        "cos": """
<p>Hi ha coses que no es poden triar per catàleg, i una escola de dansa n'és una. Pots llegir-te tota la web (gràcies!), mirar els horaris i comparar preus — però la decisió de veritat es pren en un sol lloc: <strong>dins de la sala</strong>. Per això la primera classe a l'escola és gratuïta des de sempre. No és una promoció: és la nostra manera d'entendre com s'ha de començar.</p>

<h2>com es reserva</h2>
<p>Fàcil: truca'ns, escriu-nos per WhatsApp o pel formulari, digue'ns l'edat i què us ve de gust provar, i et proposem el grup i l'horari que toca. Si no ho teniu clar, us orientem — «té 7 anys i no para quieta» és tota la informació que necessitem per proposar-vos bé. Mira la <a href="/horaris/">graella d'horaris</a> per fer-te una idea, però no cal que vinguis amb els deures fets.</p>

<h2>què passa quan arribes</h2>
<p>Vine 10 minuts abans amb roba còmoda. Et rebem, et presentem la professora i el grup, i fas <strong>la classe sencera, de dins</strong> — no una exhibició ni una versió descafeïnada: la classe real, amb el grup real que seria el teu. Els nens s'incorporen al joc de seguida; els adults tenen permís explícit per equivocar-se tot el que calgui. En acabar, la professora us comenta com ho ha vist: nivell, grup recomanat, i qualsevol dubte.</p>

<h2>què val la pena observar</h2>
<ul>
<li><strong>La cara en sortir.</strong> El termòmetre infal·lible. Si surt il·luminat, ja tens la resposta.</li>
<li><strong>El grup.</strong> T'hi has sentit còmode? Els companys tenen una edat i nivell semblants?</li>
<li><strong>La professora.</strong> Com tracta els alumnes, com corregeix, com anima. És amb qui passaràs una hora cada setmana.</li>
<li><strong>La logística.</strong> L'horari encaixa amb la vida real? (Som a dos minuts de l'FGC Av. Tibidabo — això ajuda.)</li>
</ul>

<h2>i si no t'agrada?</h2>
<p>Doncs no passa absolutament res: ens ho dius (o no ens dius res) i aquí s'acaba, sense compromís ni trucades insistents. De vegades la resposta és «un altre estil» — i llavors proves aquell, també gratis. La classe de prova funciona en les dues direccions: tu ens proves a nosaltres, i nosaltres ens assegurem que quedis al grup on estaràs bé. <strong>Per això la regalem: perquè quan algú es queda, es queda de veritat.</strong> I fa més de 25 anys que ens funciona.</p>
""",
        "faqs": [
            ("la classe de prova és gratuïta per a totes les disciplines?",
             "Sí: qualsevol estil, qualsevol edat, qualsevol grup. I si després vols provar una segona disciplina diferent, aquella primera classe també és gratuïta."),
            ("he de portar alguna cosa o pagar alguna cosa per la prova?",
             "Res de res: roba còmoda, aigua i ganes. Sense matrícula, sense compromís i sense lletra petita — si no et quedes, no has gastat ni un euro."),
            ("puc fer la classe de prova a mig curs?",
             "Sí — s'hi pot entrar tot l'any, sempre que quedin places al grup. Al setembre hi ha més tria d'horaris, però els grups acullen alumnes nous a qualsevol mes."),
        ],

        "title_es": "cómo es la clase de prueba gratuita (y por qué la hacemos) · escola de dansa cristina colomé",
        "desc_es": "La primera clase en nuestra escuela de danza de Barcelona es gratuita y sin compromiso: cómo reservarla, qué pasa cuando llegas, qué valorar al salir y por qué llevamos 25 años regalándola.",
        "h1_es": "cómo es la clase de prueba (y por qué es gratuita)",
        "intro_es": "Ninguna decisión a ciegas: en la escuela, la primera clase de cualquier disciplina es gratis. Te contamos cómo va, qué mirar — y el motivo de fondo por el que llevamos décadas regalándola.",
        "excerpt_es": "Ninguna decisión a ciegas: la primera clase de cualquier disciplina es gratis. Cómo va, qué mirar y el motivo de fondo por el que llevamos décadas regalándola.",
        "cos_es": """
<p>Hay cosas que no se pueden elegir por catálogo, y una escuela de danza es una de ellas. Puedes leerte toda la web (¡gracias!), mirar los horarios y comparar precios — pero la decisión de verdad se toma en un solo sitio: <strong>dentro de la sala</strong>. Por eso la primera clase en la escuela es gratuita desde siempre. No es una promoción: es nuestra manera de entender cómo se debe empezar.</p>

<h2>cómo se reserva</h2>
<p>Fácil: llámanos, escríbenos por WhatsApp o por el formulario, dinos la edad y qué os apetece probar, y te proponemos el grupo y el horario que toca. Si no lo tenéis claro, os orientamos — «tiene 7 años y no para quieta» es toda la información que necesitamos para proponeros bien. Mira la <a href="/es/horarios/">parrilla de horarios</a> para hacerte una idea, pero no hace falta que vengas con los deberes hechos.</p>

<h2>qué pasa cuando llegas</h2>
<p>Ven 10 minutos antes con ropa cómoda. Te recibimos, te presentamos a la profesora y al grupo, y haces <strong>la clase entera, desde dentro</strong> — no una exhibición ni una versión descafeinada: la clase real, con el grupo real que sería el tuyo. Los niños se incorporan al juego enseguida; los adultos tienen permiso explícito para equivocarse todo lo que haga falta. Al terminar, la profesora os comenta cómo lo ha visto: nivel, grupo recomendado, y cualquier duda.</p>

<h2>qué vale la pena observar</h2>
<ul>
<li><strong>La cara al salir.</strong> El termómetro infalible. Si sale iluminado, ya tienes la respuesta.</li>
<li><strong>El grupo.</strong> ¿Te has sentido cómodo? ¿Los compañeros tienen una edad y nivel parecidos?</li>
<li><strong>La profesora.</strong> Cómo trata a los alumnos, cómo corrige, cómo anima. Es con quien pasarás una hora cada semana.</li>
<li><strong>La logística.</strong> ¿El horario encaja con la vida real? (Estamos a dos minutos del FGC Av. Tibidabo — eso ayuda.)</li>
</ul>

<h2>¿y si no te gusta?</h2>
<p>Pues no pasa absolutamente nada: nos lo dices (o no nos dices nada) y aquí se acaba, sin compromiso ni llamadas insistentes. A veces la respuesta es «otro estilo» — y entonces pruebas aquel, también gratis. La clase de prueba funciona en las dos direcciones: tú nos pruebas a nosotros, y nosotros nos aseguramos de que te quedes en el grupo donde estarás bien. <strong>Por eso la regalamos: porque cuando alguien se queda, se queda de verdad.</strong> Y llevamos más de 25 años comprobando que funciona.</p>
""",
        "faqs_es": [
            ("¿la clase de prueba es gratuita para todas las disciplinas?",
             "Sí: cualquier estilo, cualquier edad, cualquier grupo. Y si después quieres probar una segunda disciplina diferente, esa primera clase también es gratuita."),
            ("¿tengo que llevar algo o pagar algo por la prueba?",
             "Nada de nada: ropa cómoda, agua y ganas. Sin matrícula, sin compromiso y sin letra pequeña — si no te quedas, no has gastado ni un euro."),
            ("¿puedo hacer la clase de prueba a mitad de curso?",
             "Sí — se puede entrar todo el año, siempre que queden plazas en el grupo. En septiembre hay más donde elegir, pero los grupos acogen alumnos nuevos en cualquier mes."),
        ],
    },
    {
        "slug": "historia-escola-25-anys",
        "slug_es": "historia-escuela-25-anos",
        "categoria": "l'escola",
        "categoria_es": "la escuela",
        "data": "2026-09-02",
        "data_ca": "2 de setembre de 2026",
        "data_es": "2 de septiembre de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-historia-escola.jpg",
        "img": "blog-historia-escola.jpg",
        "img_alt": "Unes sabatilles de ballet velles i gastades al costat d'unes de noves, a terra d'una sala de dansa",
        "img_alt_es": "Unas zapatillas de ballet viejas y gastadas junto a unas nuevas, en el suelo de una sala de danza",
        "related_pagines": ["dansa-infantil", "dansa-adults", "horaris"],
        "related_posts": ["classe-de-prova-gratuita", "a-quina-edat-comencar-dansa"],

        "title": "més de 25 anys movent Sant Gervasi: la història de l'escola · escola de dansa cristina colomé",
        "desc": "La història de l'Escola de Dansa Cristina Colomé, al carrer Craywinckel de Sant Gervasi (Barcelona): més de 25 anys, generacions d'alumnes, 3 sales i una manera pròpia d'ensenyar a ballar.",
        "h1": "més de 25 anys movent Sant Gervasi",
        "intro": "Hi ha alumnes que van venir de petites i ara hi porten les seves filles. Aquesta és la història — i la manera de fer — d'una escola de barri que fa més d'un quart de segle que balla.",
        "excerpt": "Hi ha alumnes que van venir de petites i ara hi porten les seves filles. La història i la manera de fer d'una escola de barri que fa més d'un quart de segle que balla.",
        "cos": """
<p>Al món de les extraescolars, on tot canvia cada setembre, durar més de 25 anys no és un detall: és una declaració. L'Escola de Dansa Cristina Colomé fa més d'un quart de segle que obre cada tarda al <strong>carrer Craywinckel, 25</strong>, a Sant Gervasi — a dos minuts de l'FGC Av. Tibidabo — i si haguéssim de resumir per què seguim aquí, ho faríem amb una escena: una antiga alumna entrant per la porta amb la seva filla de la mà, dient «jo venia aquí de petita».</p>

<h2>una escola amb nom i cognoms</h2>
<p>L'escola porta el nom de la seva fundadora i ànima, la <strong>Cristina Colomé</strong>, i això ho explica gairebé tot: no som una franquícia ni un gimnàs amb classes de ball — som una escola de barri en el millor sentit de la paraula. Aquí les professores saben com et dius, com et va l'escola i quin pas se't resisteix. Aquesta escala humana no és una estratègia: és l'única manera que coneixem de fer-ho.</p>

<h2>el que ha canviat (i el que no)</h2>
<p>En 25 anys la dansa ha viscut revolucions: el hip-hop va entrar a les escoles, els musicals van tornar a omplir teatres, el K-pop va arribar de Corea i el barre va posar les barres de ballet de moda als gimnasos de mig món. L'escola ho ha anat abraçant tot — avui tenim <strong>una dotzena de disciplines, dels 3 als 99 anys, en 3 sales condicionades i insonoritzades</strong> — però el nucli no s'ha mogut mai: tècnica ben ensenyada, grups per edat i nivell, i la convicció que ballar ha de fer feliç. Primer la persona, després el pas.</p>

<h2>generacions dalt del mateix escenari</h2>
<p>Si una cosa mesura la vida d'una escola, són els seus festivals: dècades de coreografies, vestuaris, nervis entre bastidors i ovacions de famílies. Pel nostre escenari hi han passat milers d'alumnes — nenes que van fer aquí les primeres puntes, adolescents que van descobrir el claqué, adults que van perdre la vergonya passats els quaranta. Alguns han acabat dedicant-se a la dansa; la immensa majoria se n'han endut una cosa igual de valuosa: <strong>un lloc on el cos i la música van ser seus una estona cada setmana</strong>.</p>

<h2>el capítol que ve</h2>
<p>La història continua escrivint-se cada tarda: la graella del curs <a href="/horaris/">2026–27</a> és plena de vida, dels grups d'<a href="/dansa-infantil/">iniciació</a> als vespres d'<a href="/dansa-adults/">adults</a>. I la porta segueix fent el que ha fet sempre: obrir-se. Si mai has pensat que t'agradaria ballar — o que li agradaria a algú de casa — ja saps com comença tot aquí: amb una primera classe gratuïta. Fa més de 25 anys que la regalem, i pensem seguir fent-ho.</p>
""",
        "faqs": [
            ("qui és la Cristina Colomé?",
             "La fundadora i directora de l'escola: la persona que fa més de 25 anys la va posar en marxa a Sant Gervasi i que n'ha marcat la manera de fer — tècnica seriosa, tracte proper i la convicció que ballar ha de fer feliç."),
            ("què vol dir que sou una «escola de barri»?",
             "Que les professores coneixen cada alumne pel nom, que les famílies es coneixen entre elles, i que moltes alumnes d'avui són filles d'alumnes d'ahir. La dansa s'ensenya millor a escala humana."),
            ("les sales també es lloguen?",
             "Sí: les 3 sales, condicionades i insonoritzades, es lloguen per a assajos i activitats — i també fem celebracions especials, dels aniversaris als balls de núvis."),
        ],

        "title_es": "más de 25 años en Sant Gervasi: la historia de la escuela · escola de dansa cristina colomé",
        "desc_es": "La historia de la Escola de Dansa Cristina Colomé, en la calle Craywinckel de Sant Gervasi (Barcelona): más de 25 años, generaciones de alumnos, 3 salas y una manera propia de enseñar a bailar.",
        "h1_es": "más de 25 años moviendo Sant Gervasi",
        "intro_es": "Hay alumnas que vinieron de pequeñas y ahora traen a sus hijas. Esta es la historia — y la manera de hacer — de una escuela de barrio que lleva más de un cuarto de siglo bailando.",
        "excerpt_es": "Hay alumnas que vinieron de pequeñas y ahora traen a sus hijas. La historia y la manera de hacer de una escuela de barrio que lleva más de un cuarto de siglo bailando.",
        "cos_es": """
<p>En el mundo de las extraescolares, donde todo cambia cada septiembre, durar más de 25 años no es un detalle: es una declaración. La Escola de Dansa Cristina Colomé lleva más de un cuarto de siglo abriendo cada tarde en la <strong>calle Craywinckel, 25</strong>, en Sant Gervasi — a dos minutos del FGC Av. Tibidabo — y si tuviéramos que resumir por qué seguimos aquí, lo haríamos con una escena: una antigua alumna entrando por la puerta con su hija de la mano, diciendo «yo venía aquí de pequeña».</p>

<h2>una escuela con nombre y apellidos</h2>
<p>La escuela lleva el nombre de su fundadora y alma, <strong>Cristina Colomé</strong>, y eso lo explica casi todo: no somos una franquicia ni un gimnasio con clases de baile — somos una escuela de barrio en el mejor sentido de la palabra. Aquí las profesoras saben cómo te llamas, cómo te va el colegio y qué paso se te resiste. Esa escala humana no es una estrategia: es la única manera que conocemos de hacerlo.</p>

<h2>lo que ha cambiado (y lo que no)</h2>
<p>En 25 años la danza ha vivido revoluciones: el hip-hop entró en las escuelas, los musicales volvieron a llenar teatros, el K-pop llegó de Corea y el barre puso las barras de ballet de moda en los gimnasios de medio mundo. La escuela lo ha ido abrazando todo — hoy tenemos <strong>una docena de disciplinas, de los 3 a los 99 años, en 3 salas acondicionadas e insonorizadas</strong> — pero el núcleo no se ha movido nunca: técnica bien enseñada, grupos por edad y nivel, y la convicción de que bailar debe hacer feliz. Primero la persona, después el paso.</p>

<h2>generaciones sobre el mismo escenario</h2>
<p>Si algo mide la vida de una escuela, son sus festivales: décadas de coreografías, vestuarios, nervios entre bastidores y ovaciones de familias. Por nuestro escenario han pasado miles de alumnos — niñas que hicieron aquí sus primeras puntas, adolescentes que descubrieron el claqué, adultos que perdieron la vergüenza pasados los cuarenta. Algunos han acabado dedicándose a la danza; la inmensa mayoría se han llevado algo igual de valioso: <strong>un lugar donde el cuerpo y la música fueron suyos un rato cada semana</strong>.</p>

<h2>el capítulo que viene</h2>
<p>La historia sigue escribiéndose cada tarde: la parrilla del curso <a href="/es/horarios/">2026–27</a> está llena de vida, de los grupos de <a href="/es/danza-infantil/">iniciación</a> a las noches de <a href="/es/danza-adultos/">adultos</a>. Y la puerta sigue haciendo lo que ha hecho siempre: abrirse. Si alguna vez has pensado que te gustaría bailar — o que le gustaría a alguien de casa — ya sabes cómo empieza todo aquí: con una primera clase gratuita. Llevamos más de 25 años regalándola, y pensamos seguir haciéndolo.</p>
""",
        "faqs_es": [
            ("¿quién es Cristina Colomé?",
             "La fundadora y directora de la escuela: la persona que hace más de 25 años la puso en marcha en Sant Gervasi y que ha marcado su manera de hacer — técnica seria, trato cercano y la convicción de que bailar debe hacer feliz."),
            ("¿qué significa que sois una «escuela de barrio»?",
             "Que las profesoras conocen a cada alumno por su nombre, que las familias se conocen entre ellas, y que muchas alumnas de hoy son hijas de alumnas de ayer. La danza se enseña mejor a escala humana."),
            ("¿las salas también se alquilan?",
             "Sí: las 3 salas, acondicionadas e insonorizadas, se alquilan para ensayos y actividades — y también hacemos celebraciones especiales, de los cumpleaños a los bailes de novios."),
        ],
    },

    {
        "slug": "roba-dansa-que-portar",
        "slug_es": "ropa-danza-que-llevar",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-06-24",
        "data_ca": "24 de juny de 2026",
        "data_es": "24 de junio de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-roba-dansa.jpg",
        "img": "blog-roba-dansa.jpg",
        "img_alt": "Una bossa de dansa oberta sobre el parquet amb sabatilles, mitges i una gometa de cabell",
        "img_alt_es": "Una bolsa de danza abierta sobre el parquet con zapatillas, medias y una goma de pelo",
        "related_pagines": ["dansa-infantil", "ballet-classic", "hip-hop", "preus"],
        "related_posts": ["primer-dia-classe-dansa"],

        "title": "què cal portar a la bossa de dansa? guia per disciplines · escola de dansa cristina colomé",
        "desc": "Sabatilles, mitges, roba còmoda... què cal per a cada disciplina de dansa i què no cal comprar el primer dia. La guia pràctica que donem a totes les famílies noves de l'escola.",
        "h1": "què ha de portar a la bossa de dansa? la guia per disciplines",
        "intro": "El primer dubte pràctic de tota família nova: què comprem? La resposta que donem sempre: de moment, gairebé res. Aquí tens la guia sencera, disciplina per disciplina.",
        "excerpt": "Sabatilles, mitges, roba còmoda... què cal per a cada disciplina i què no cal comprar el primer dia. La guia pràctica per no gastar de més.",
        "cos": """
<p>Cada setembre veiem famílies que arriben el primer dia amb l'equip complet: maillot nou, mitges noves, sabatilles de mitja punta acabades d'estrenar. I ens sap greu dir-los que potser han corregut massa. El nostre consell de sempre és el contrari: <strong>vine amb roba còmoda, prova, i compra després</strong>. Aquí tens què cal de debò per a cada disciplina.</p>

<h2>el primer dia: roba còmoda i prou</h2>
<p>Per a la <a href="/blog/classe-de-prova-gratuita/">classe de prova</a> i les primeres setmanes, amb uns leggings o pantalons elàstics, una samarreta que no balli massa i mitjons n'hi ha prou. Volem que el nen o la nena decideixi si li agrada la dansa, no que estreni vestuari. Quan la plaça ja és seva, la professora us dirà exactament què necessita el seu grup — i us estalviareu compres equivocades.</p>

<h2>clàssic: el ritual més bonic</h2>
<p>Al <a href="/ballet-classic/">ballet clàssic</a> el vestuari és part de l'aprenentatge: maillot, mitges i sabatilles de mitja punta (les puntes arriben molt més endavant, quan el peu i la tècnica estan a punt — mai abans). El cabell recollit en un monyo no és mania: és seguretat i és tradició. Tot plegat costa menys del que sembla i dura cursos sencers.</p>

<h2>urbanes i modernes: llibertat amb criteri</h2>
<p>Per a <a href="/hip-hop/">hip-hop</a>, jazz o k-pop, roba amb què es puguin moure de gust i <strong>sabatilles esportives netes d'ús exclusiu per a la sala</strong> — aquest detall importa: el parquet ho agraeix i els turmells també. Per al contemporani es balla descalç o amb mitjons: el més barat de tots els equips!</p>

<h2>el que no cal comprar mai (d'entrada)</h2>
<ul>
<li><strong>Puntes.</strong> Les decideix la professora quan toca, ni un dia abans.</li>
<li><strong>Roba de marca de dansa.</strong> Als 6 anys, el maillot bàsic fa exactament el mateix servei.</li>
<li><strong>Dues talles de tot «perquè creixerà».</strong> La roba de dansa és elàstica: compra la seva talla.</li>
</ul>

<h2>el truc de la bossa</h2>
<p>Una bossa petita que sigui només de dansa, preparada sempre amb el mateix: sabatilles, ampolla d'aigua, gometa de recanvi. Els nens que porten la seva bossa «de ballarina» des del primer dia se senten part de l'escola abans i que no falti mai res a dins es converteix en responsabilitat seva. Petita, però seva. Si teniu dubtes amb el vestuari del vostre grup, pregunteu-nos al taulell — us ho resolem en un minut.</p>
""",
        "faqs": [
            ("cal comprar l'equip abans de la primera classe?",
             "No. Per a la classe de prova i les primeres setmanes n'hi ha prou amb roba còmoda i mitjons. Quan la plaça sigui seva, la professora us dirà exactament què necessita el grup."),
            ("quan es comencen a portar puntes al ballet?",
             "Quan la professora ho indica, mai abans: cal que el peu, el turmell i la tècnica estiguin preparats. Avançar les puntes per il·lusió és la manera més ràpida de fer-se mal."),
            ("les sabatilles esportives del carrer valen per al hip-hop?",
             "Millor que no: demanem esportives netes d'ús exclusiu per a la sala. El parquet es conserva millor i l'adherència és la correcta per ballar."),
        ],

        "title_es": "¿qué llevar en la bolsa de danza? guía por disciplinas · escola de dansa cristina colomé",
        "desc_es": "Zapatillas, medias, ropa cómoda... qué hace falta para cada disciplina de danza y qué no hay que comprar el primer día. La guía práctica que damos a todas las familias nuevas de la escuela.",
        "h1_es": "¿qué tiene que llevar en la bolsa de danza? la guía por disciplinas",
        "intro_es": "La primera duda práctica de toda familia nueva: ¿qué compramos? La respuesta que damos siempre: de momento, casi nada. Aquí tienes la guía entera, disciplina por disciplina.",
        "excerpt_es": "Zapatillas, medias, ropa cómoda... qué hace falta para cada disciplina y qué no hay que comprar el primer día. La guía práctica para no gastar de más.",
        "cos_es": """
<p>Cada septiembre vemos familias que llegan el primer día con el equipo completo: maillot nuevo, medias nuevas, zapatillas de media punta recién estrenadas. Y nos sabe mal decirles que quizá han corrido demasiado. Nuestro consejo de siempre es el contrario: <strong>ven con ropa cómoda, prueba, y compra después</strong>. Aquí tienes qué hace falta de verdad para cada disciplina.</p>

<h2>el primer día: ropa cómoda y punto</h2>
<p>Para la <a href="/es/blog/clase-de-prueba-gratuita/">clase de prueba</a> y las primeras semanas, con unos leggings o pantalones elásticos, una camiseta que no baile demasiado y calcetines es suficiente. Queremos que el niño o la niña decida si le gusta la danza, no que estrene vestuario. Cuando la plaza ya sea suya, la profesora os dirá exactamente qué necesita su grupo — y os ahorraréis compras equivocadas.</p>

<h2>clásico: el ritual más bonito</h2>
<p>En el <a href="/es/ballet-clasico/">ballet clásico</a> el vestuario es parte del aprendizaje: maillot, medias y zapatillas de media punta (las puntas llegan mucho más adelante, cuando el pie y la técnica están a punto — nunca antes). El pelo recogido en un moño no es manía: es seguridad y es tradición. Todo junto cuesta menos de lo que parece y dura cursos enteros.</p>

<h2>urbanas y modernas: libertad con criterio</h2>
<p>Para <a href="/es/hip-hop/">hip-hop</a>, jazz o k-pop, ropa con la que se puedan mover a gusto y <strong>zapatillas deportivas limpias de uso exclusivo para la sala</strong> — este detalle importa: el parquet lo agradece y los tobillos también. Para el contemporáneo se baila descalzo o con calcetines: ¡el más barato de todos los equipos!</p>

<h2>lo que no hay que comprar nunca (de entrada)</h2>
<ul>
<li><strong>Puntas.</strong> Las decide la profesora cuando toca, ni un día antes.</li>
<li><strong>Ropa de marca de danza.</strong> A los 6 años, el maillot básico hace exactamente el mismo servicio.</li>
<li><strong>Dos tallas de todo «porque crecerá».</strong> La ropa de danza es elástica: compra su talla.</li>
</ul>

<h2>el truco de la bolsa</h2>
<p>Una bolsa pequeña que sea solo de danza, preparada siempre con lo mismo: zapatillas, botella de agua, goma de recambio. Los niños que llevan su bolsa «de bailarina» desde el primer día se sienten parte de la escuela antes, y que no falte nunca nada dentro se convierte en responsabilidad suya. Pequeña, pero suya. Si tenéis dudas con el vestuario de vuestro grupo, preguntadnos en recepción — os lo resolvemos en un minuto.</p>
""",
        "faqs_es": [
            ("¿hay que comprar el equipo antes de la primera clase?",
             "No. Para la clase de prueba y las primeras semanas basta con ropa cómoda y calcetines. Cuando la plaza sea suya, la profesora os dirá exactamente qué necesita el grupo."),
            ("¿cuándo se empiezan a llevar puntas en ballet?",
             "Cuando la profesora lo indica, nunca antes: el pie, el tobillo y la técnica deben estar preparados. Adelantar las puntas por ilusión es la manera más rápida de hacerse daño."),
            ("¿las deportivas de calle valen para el hip-hop?",
             "Mejor que no: pedimos deportivas limpias de uso exclusivo para la sala. El parquet se conserva mejor y la adherencia es la correcta para bailar."),
        ],
    },
    {
        "slug": "hip-hop-nens-adolescents",
        "slug_es": "hip-hop-ninos-adolescentes",
        "categoria": "estils",
        "categoria_es": "estilos",
        "data": "2026-06-17",
        "data_ca": "17 de juny de 2026",
        "data_es": "17 de junio de 2026",
        "minuts": 4,
        "nom_wa": "hip-hop",
        "nom_wa_es": "hip-hop",
        "og": "blog-hiphop-joves.jpg",
        "img": "blog-hiphop-joves.jpg",
        "img_alt": "Unes sabatilles esportives blanques i una gorra sobre el parquet d'una sala de dansa amb llum càlida",
        "img_alt_es": "Unas zapatillas deportivas blancas y una gorra sobre el parquet de una sala de danza con luz cálida",
        "related_pagines": ["hip-hop", "dansa-infantil", "k-pop-heels", "horaris"],
        "related_posts": ["triar-estil-dansa-fill"],

        "title": "hip-hop per a nens i adolescents: molt més que passos · escola de dansa cristina colomé",
        "desc": "Per què el hip-hop enganxa tant els nens i adolescents: energia, identitat, grup i una tècnica més seriosa del que sembla. Com són les classes de hip-hop per edats a l'escola.",
        "h1": "hip-hop per a nens i adolescents: molt més que passos",
        "intro": "És l'estil que més creix a l'escola des de fa anys. I no és casualitat: pocs llocs donen a un nen o a un adolescent tanta energia, tanta identitat i tant grup alhora.",
        "excerpt": "Per què el hip-hop enganxa tant: energia, identitat, grup i una tècnica més seriosa del que sembla. Com són les classes per edats.",
        "cos": """
<p>Quan una família ve a informar-se i el nen diu «jo vull fer hip-hop», sovint la mare o el pare ens mira com demanant disculpes. No cal: <strong>el hip-hop és una gran porta d'entrada a la dansa</strong>, amb tècnica seriosa, disciplina real i una cultura riquíssima al darrere. I sí: enganxa moltíssim.</p>

<h2>per què els enganxa tant</h2>
<p>Perquè és la seva música. La que sona als seus mòbils, als seus videojocs, a les seves xarxes. Quan la classe balla amb la banda sonora de la seva vida, la motivació ve de sèrie. I perquè el hip-hop premia allò que l'adolescència demana a crits: <strong>tenir un estil propi</strong>. Dins d'una mateixa coreografia, cadascú hi posa el seu accent.</p>

<h2>la tècnica que no es veu</h2>
<p>Des de fora sembla espontani; des de dins és feina fina: aïllaments, musicalitat, control del pes, memòria coreogràfica i una condició física que ja voldrien molts esports. Els nostres grups de <a href="/hip-hop/">hip-hop</a> van per edats i nivells — dels infantils que hi aprenen coordinació jugant fins als juvenils que preparen coreografies de festival que posen la pell de gallina.</p>

<h2>l'efecte grup</h2>
<p>Si hi ha una cosa que veiem curs rere curs és la colla que es forma a les classes de hip-hop. Ballar en grup, suar en grup, equivocar-se en grup i clavar-la en grup crea un vincle que va molt més enllà de la sala. Per a molts adolescents, la classe de la setmana és <strong>el seu lloc</strong> — i això, a segons quines edats, val or.</p>

<h2>com començar</h2>
<p>Com sempre a l'escola: <a href="/blog/classe-de-prova-gratuita/">amb una classe de prova gratuïta</a>. Roba còmoda, esportives netes i ganes de moure's. Mira els grups de hip-hop a la <a href="/horaris/">graella d'horaris</a> — n'hi ha des d'infantil fins a adults — i si el que t'estira és el k-pop o les heels, també <a href="/k-pop-heels/">tenim classe per a tu</a>.</p>
""",
        "faqs": [
            ("a partir de quina edat es pot fer hip-hop?",
             "A l'escola tenim grups de hip-hop des d'infantil: els més petits hi treballen coordinació i ritme jugant, i a mesura que creixen la tècnica i les coreografies pugen de nivell."),
            ("el hip-hop té tècnica o és ballar lliure?",
             "Té molta tècnica: aïllaments, musicalitat, control del pes i memòria coreogràfica. La sensació de llibertat és precisament el resultat de dominar aquesta base."),
            ("què cal portar a una classe de hip-hop?",
             "Roba còmoda i esportives netes d'ús exclusiu per a la sala. Per a la primera classe de prova, amb això n'hi ha prou."),
        ],

        "title_es": "hip-hop para niños y adolescentes: mucho más que pasos · escola de dansa cristina colomé",
        "desc_es": "Por qué el hip-hop engancha tanto a niños y adolescentes: energía, identidad, grupo y una técnica más seria de lo que parece. Cómo son las clases de hip-hop por edades en la escuela.",
        "h1_es": "hip-hop para niños y adolescentes: mucho más que pasos",
        "intro_es": "Es el estilo que más crece en la escuela desde hace años. Y no es casualidad: pocos lugares dan a un niño o a un adolescente tanta energía, tanta identidad y tanto grupo a la vez.",
        "excerpt_es": "Por qué el hip-hop engancha tanto: energía, identidad, grupo y una técnica más seria de lo que parece. Cómo son las clases por edades.",
        "cos_es": """
<p>Cuando una familia viene a informarse y el niño dice «yo quiero hacer hip-hop», a menudo la madre o el padre nos mira como pidiendo disculpas. No hace falta: <strong>el hip-hop es una gran puerta de entrada a la danza</strong>, con técnica seria, disciplina real y una cultura riquísima detrás. Y sí: engancha muchísimo.</p>

<h2>por qué les engancha tanto</h2>
<p>Porque es su música. La que suena en sus móviles, en sus videojuegos, en sus redes. Cuando la clase baila con la banda sonora de su vida, la motivación viene de serie. Y porque el hip-hop premia lo que la adolescencia pide a gritos: <strong>tener un estilo propio</strong>. Dentro de una misma coreografía, cada uno pone su acento.</p>

<h2>la técnica que no se ve</h2>
<p>Desde fuera parece espontáneo; desde dentro es trabajo fino: aislamientos, musicalidad, control del peso, memoria coreográfica y una condición física que ya quisieran muchos deportes. Nuestros grupos de <a href="/es/hip-hop/">hip-hop</a> van por edades y niveles — desde los infantiles que aprenden coordinación jugando hasta los juveniles que preparan coreografías de festival que ponen la piel de gallina.</p>

<h2>el efecto grupo</h2>
<p>Si hay algo que vemos curso tras curso es la pandilla que se forma en las clases de hip-hop. Bailar en grupo, sudar en grupo, equivocarse en grupo y clavarla en grupo crea un vínculo que va mucho más allá de la sala. Para muchos adolescentes, la clase de la semana es <strong>su lugar</strong> — y eso, a según qué edades, vale oro.</p>

<h2>cómo empezar</h2>
<p>Como siempre en la escuela: <a href="/es/blog/clase-de-prueba-gratuita/">con una clase de prueba gratuita</a>. Ropa cómoda, deportivas limpias y ganas de moverse. Mira los grupos de hip-hop en la <a href="/es/horarios/">parrilla de horarios</a> — los hay desde infantil hasta adultos — y si lo que te tira es el k-pop o las heels, también <a href="/es/k-pop-heels/">tenemos clase para ti</a>.</p>
""",
        "faqs_es": [
            ("¿a partir de qué edad se puede hacer hip-hop?",
             "En la escuela tenemos grupos de hip-hop desde infantil: los más pequeños trabajan coordinación y ritmo jugando, y a medida que crecen la técnica y las coreografías suben de nivel."),
            ("¿el hip-hop tiene técnica o es bailar libre?",
             "Tiene mucha técnica: aislamientos, musicalidad, control del peso y memoria coreográfica. La sensación de libertad es precisamente el resultado de dominar esa base."),
            ("¿qué hay que llevar a una clase de hip-hop?",
             "Ropa cómoda y deportivas limpias de uso exclusivo para la sala. Para la primera clase de prueba, con eso es suficiente."),
        ],
    },
    {
        "slug": "claque-el-ball-que-sona",
        "slug_es": "claque-el-baile-que-suena",
        "categoria": "estils",
        "categoria_es": "estilos",
        "data": "2026-06-10",
        "data_ca": "10 de juny de 2026",
        "data_es": "10 de junio de 2026",
        "minuts": 4,
        "nom_wa": "claqué",
        "nom_wa_es": "claqué",
        "og": "blog-claque.jpg",
        "img": "blog-claque.jpg",
        "img_alt": "Un parell de sabates de claqué negres amb les plaques metàl·liques brillants sobre el parquet",
        "img_alt_es": "Un par de zapatos de claqué negros con las placas metálicas brillantes sobre el parquet",
        "related_pagines": ["claque", "jazz", "musical-interpretacio", "horaris"],
        "related_posts": ["claque-adults-primera-classe", "triar-estil-dansa-fill"],

        "title": "què és el claqué: el ball que també és música · escola de dansa cristina colomé",
        "desc": "El claqué és un ball en què els peus fan música: unes sabates amb plaques metàl·liques a la punta i al taló converteixen cada pas en un so. D'on ve, per a qui és i com són les classes a Barcelona.",
        "h1": "què és el claqué: el ball que també és música",
        "intro": "Hi ha una disciplina a l'escola on no només balles la música: la fas. Benvinguts al claqué, l'art de convertir els peus en un instrument de percussió.",
        "excerpt": "Al claqué els peus són l'instrument: cada pas és un so i cada coreografia, una partitura. Per què va bé a totes les edats.",
        "cos": """
<p><strong>El claqué (en anglès, <em>tap dance</em>) és un ball de percussió en què els peus fan música.</strong> Es balla amb unes sabates que porten plaques metàl·liques a la punta i al taló: cada cop a terra és un so, i combinant cops, silencis i ritmes es construeixen coreografies que s'escolten tant com es veuen. Va néixer als Estats Units i es va fer famós amb els musicals de Hollywood.</p>

<p>El primer dia de claqué passa sempre el mateix: algú fa el primer «tap» amb la placa metàl·lica i se li escapa el somriure. És un so que enganxa. Perquè el <a href="/claque/">claqué</a> té una cosa que cap altra disciplina de l'escola té: <strong>quan balles, sones</strong>.</p>

<h2>ballarins que són músics</h2>
<p>Al claqué cada pas és una nota: el taló i la punta fan sons diferents, els silencis compten tant com els cops i una coreografia és, literalment, una partitura. Per això treballa una musicalitat finíssima: qui fa claqué aprèn a escoltar el ritme per dins, i això després es nota en qualsevol altre ball — i en qualsevol instrument.</p>

<h2>d'on ve aquest art</h2>
<p>El claqué va néixer als Estats Units de la trobada entre les danses percudides irlandeses i els ritmes africans, i va viure la seva edat daurada amb el swing i els grans musicals de Hollywood. Fred Astaire, Ginger Rogers, Gene Kelly... Quan en fas, entres en una tradició de gairebé dos segles — i t'adones que aquella elegància de les pel·lícules en blanc i negre s'aprèn pas a pas.</p>

<h2>per a qui és?</h2>
<p>Aquesta és la millor part: <strong>per a gairebé tothom</strong>. Els nens hi aprenen ritme i coordinació d'una manera que sembla màgia; els adolescents hi troben una habilitat que ningú més té; i els adults el descobreixen com una gimnàstica mental i física fantàstica — memòria, ritme, cames i riures, tot alhora. A l'escola el fem en grups d'adults, i el nivell es construeix des de zero.</p>

<h2>prova-ho: el so et convencerà</h2>
<p>El claqué s'ha de sentir als peus. Vine a fer una <a href="/blog/classe-de-prova-gratuita/">classe de prova gratuïta</a> — les primeres classes es poden fer amb sabata de sola dura mentre decideixes — i mira els horaris dels grups a la <a href="/horaris/">graella</a>. T'avisem d'una cosa: el «tap-tap» és addictiu.</p>
<p>Tota la informació dels grups, els horaris i els preus és a la pàgina de <a href="/claque/">classes de claqué a Barcelona</a>. I si comences d'adult, llegeix <a href="/blog/claque-adults-primera-classe/">el que cal saber abans de la primera classe</a>.</p>
""",
        "faqs": [
            ("cal haver fet dansa abans per començar claqué?",
             "No. El claqué es construeix des de zero: primer els sons bàsics de taló i punta, després les combinacions. La musicalitat s'entrena a cada classe."),
            ("necessito sabates de claqué per provar?",
             "Per a la classe de prova no: unes sabates de sola dura serveixen per començar. Si t'hi quedes, t'orientem sobre quines comprar."),
            ("el claqué és per a nens o per a adults?",
             "A l'escola el fem en grups d'adults. És de les disciplines que millor envelleixen — es pot començar i gaudir a qualsevol edat."),
        ],

        "title_es": "qué es el claqué: el baile que también es música · escola de dansa cristina colomé",
        "desc_es": "El claqué es un baile en el que los pies hacen música: unos zapatos con placas metálicas en la punta y el tacón convierten cada paso en un sonido. De dónde viene, para quién es y cómo son las clases en Barcelona.",
        "h1_es": "qué es el claqué: el baile que también es música",
        "intro_es": "Hay una disciplina en la escuela donde no solo bailas la música: la haces. Bienvenidos al claqué, el arte de convertir los pies en un instrumento de percusión.",
        "excerpt_es": "En el claqué los pies son el instrumento: cada paso es un sonido y cada coreografía, una partitura. Por qué va bien a todas las edades.",
        "cos_es": """
<p><strong>El claqué (en inglés, <em>tap dance</em>) es un baile de percusión en el que los pies hacen música.</strong> Se baila con unos zapatos que llevan placas metálicas en la punta y en el tacón: cada golpe en el suelo es un sonido, y combinando golpes, silencios y ritmos se construyen coreografías que se escuchan tanto como se ven. Nació en Estados Unidos y se hizo famoso con los musicales de Hollywood.</p>

<p>El primer día de claqué pasa siempre lo mismo: alguien hace el primer «tap» con la placa metálica y se le escapa la sonrisa. Es un sonido que engancha. Porque el <a href="/es/claque/">claqué</a> tiene algo que ninguna otra disciplina de la escuela tiene: <strong>cuando bailas, suenas</strong>.</p>

<h2>bailarines que son músicos</h2>
<p>En el claqué cada paso es una nota: el tacón y la punta hacen sonidos distintos, los silencios cuentan tanto como los golpes y una coreografía es, literalmente, una partitura. Por eso trabaja una musicalidad finísima: quien hace claqué aprende a escuchar el ritmo por dentro, y eso luego se nota en cualquier otro baile — y en cualquier instrumento.</p>

<h2>de dónde viene este arte</h2>
<p>El claqué nació en Estados Unidos del encuentro entre las danzas percutidas irlandesas y los ritmos africanos, y vivió su edad dorada con el swing y los grandes musicales de Hollywood. Fred Astaire, Ginger Rogers, Gene Kelly... Cuando lo practicas, entras en una tradición de casi dos siglos — y descubres que aquella elegancia de las películas en blanco y negro se aprende paso a paso.</p>

<h2>¿para quién es?</h2>
<p>Esta es la mejor parte: <strong>para casi todo el mundo</strong>. Los niños aprenden ritmo y coordinación de una manera que parece magia; los adolescentes encuentran una habilidad que nadie más tiene; y los adultos lo descubren como una gimnasia mental y física fantástica — memoria, ritmo, piernas y risas, todo a la vez. En la escuela lo hacemos en grupos de adultos, y el nivel se construye desde cero.</p>

<h2>pruébalo: el sonido te convencerá</h2>
<p>El claqué hay que sentirlo en los pies. Ven a hacer una <a href="/es/blog/clase-de-prueba-gratuita/">clase de prueba gratuita</a> — las primeras clases se pueden hacer con zapato de suela dura mientras decides — y mira los horarios de los grupos en la <a href="/es/horarios/">parrilla</a>. Te avisamos de una cosa: el «tap-tap» es adictivo.</p>
<p>Toda la información de los grupos, los horarios y los precios está en la página de <a href="/es/claque/">clases de claqué en Barcelona</a>. Y si empiezas de adulto, lee <a href="/es/blog/claque-adultos-primera-clase/">lo que hay que saber antes de la primera clase</a>.</p>
""",
        "faqs_es": [
            ("¿hay que haber hecho danza antes de empezar claqué?",
             "No. El claqué se construye desde cero: primero los sonidos básicos de tacón y punta, después las combinaciones. La musicalidad se entrena en cada clase."),
            ("¿necesito zapatos de claqué para probar?",
             "Para la clase de prueba no: unos zapatos de suela dura sirven para empezar. Si te quedas, te orientamos sobre cuáles comprar."),
            ("¿el claqué es para niños o para adultos?",
             "En la escuela lo hacemos en grupos de adultos. Es de las disciplinas que mejor envejecen — se puede empezar y disfrutar a cualquier edad."),
        ],
    },

    {
        "slug": "classic-o-contemporani",
        "slug_es": "clasico-o-contemporaneo",
        "categoria": "estils",
        "categoria_es": "estilos",
        "data": "2026-06-03",
        "data_ca": "3 de juny de 2026",
        "data_es": "3 de junio de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-classic-contemporani.jpg",
        "img": "blog-classic-contemporani.jpg",
        "img_alt": "Unes sabatilles de mitja punta rosades al costat d'uns mitjons de dansa, sobre el parquet amb llum de tarda",
        "img_alt_es": "Unas zapatillas de media punta rosadas junto a unos calcetines de danza, sobre el parquet con luz de tarde",
        "related_pagines": ["ballet-classic", "dansa-contemporania", "dansa-adults", "horaris"],
        "related_posts": ["triar-estil-dansa-fill"],

        "title": "clàssic o contemporani? les diferències explicades fàcil · escola de dansa cristina colomé",
        "desc": "El ballet clàssic i la dansa contemporània comparteixen base però parlen llengües diferents: forma i codi contra pes i llibertat. Les diferències explicades fàcil per ajudar-te a triar — o a fer tots dos.",
        "h1": "clàssic o contemporani? les diferències explicades fàcil",
        "intro": "És una de les preguntes que més sentim quan algú vol començar: «i quina diferència hi ha?». Aquí la tens sense tecnicismes — i amb un secret final: no cal triar.",
        "excerpt": "Ballet clàssic i dansa contemporània comparteixen base però parlen llengües diferents: forma i codi contra pes i llibertat. Explicat fàcil.",
        "cos": """
<p>Imagina dues maneres de dir la mateixa frase: una recitada amb una dicció perfecta, cada síl·laba al seu lloc; l'altra dita a cau d'orella, amb pauses i respiracions pròpies. Doncs això són, si fa no fa, el <a href="/ballet-classic/">clàssic</a> i el <a href="/dansa-contemporania/">contemporani</a>: la mateixa llengua — el cos — parlada amb dos accents molt diferents.</p>

<h2>el clàssic: la bellesa del codi</h2>
<p>El ballet clàssic és un llenguatge codificat des de fa més de tres segles: les cinc posicions, el vocabulari en francès, la verticalitat, la lleugeresa. La seva gràcia és precisament aquesta: <strong>tothom al món balla el mateix plié</strong>, i la bellesa surt de polir-lo tota la vida. Dona una base tècnica que serveix per a qualsevol altre estil, postura per al dia a dia i una disciplina que ordena el cap.</p>

<h2>el contemporani: el pes i la veritat</h2>
<p>El contemporani va néixer precisament per trencar el codi: ballar descalç, treballar amb el pes del cos en lloc de contra ell, baixar a terra i tornar-se a aixecar, respirar el moviment. Aquí no es busca la forma perfecta sinó <strong>el moviment veritat</strong>: què vol dir aquest gest, d'on surt, cap on va. És físic, és emocional i és profundament creatiu.</p>

<h2>quin em convé?</h2>
<p>Depèn més del caràcter que del cos. Si t'ordena la vida tenir un marc clar i gaudir del detall, el clàssic t'enamorarà. Si el que et crida és expressar, explorar i que cada classe sigui un viatge diferent, el contemporani és casa teva. Els nens solen començar pel clàssic (la base ho agraeix); els adolescents i adults sovint es reparteixen per pura afinitat de pell.</p>

<h2>el secret: es multipliquen</h2>
<p>La resposta que donem més sovint és «per què no tots dos?». El clàssic dona al contemporani la tècnica; el contemporani dona al clàssic la llibertat. Les nostres alumnes que en fan tots dos ho noten en setmanes. Mira els grups de cada disciplina a la <a href="/horaris/">graella d'horaris</a> i, si dubtes, comença amb una <a href="/blog/classe-de-prova-gratuita/">classe de prova gratuïta</a> de cadascun: el cos et dirà quin li toca — o si li toquen tots dos.</p>
""",
        "faqs": [
            ("puc fer contemporani sense haver fet mai clàssic?",
             "Sí. La base clàssica ajuda, però els grups de contemporani treballen la seva pròpia tècnica des de zero: pes, terra, respiració i qualitat de moviment."),
            ("quin és millor per a un nen que comença?",
             "Per als més petits solem recomanar començar pel clàssic o la iniciació a la dansa, perquè construeixen una base que després serveix per a tot. A partir dels 8-10 anys, l'afinitat personal mana."),
            ("es poden combinar les dues disciplines?",
             "És la combinació estrella: el clàssic aporta tècnica i el contemporani, llibertat. Moltes alumnes de l'escola fan totes dues i el progrés es multiplica."),
        ],

        "title_es": "¿clásico o contemporáneo? las diferencias explicadas fácil · escola de dansa cristina colomé",
        "desc_es": "El ballet clásico y la danza contemporánea comparten base pero hablan lenguas distintas: forma y código contra peso y libertad. Las diferencias explicadas fácil para ayudarte a elegir — o a hacer ambos.",
        "h1_es": "¿clásico o contemporáneo? las diferencias explicadas fácil",
        "intro_es": "Es una de las preguntas que más oímos cuando alguien quiere empezar: «¿y qué diferencia hay?». Aquí la tienes sin tecnicismos — y con un secreto final: no hace falta elegir.",
        "excerpt_es": "Ballet clásico y danza contemporánea comparten base pero hablan lenguas distintas: forma y código contra peso y libertad. Explicado fácil.",
        "cos_es": """
<p>Imagina dos maneras de decir la misma frase: una recitada con una dicción perfecta, cada sílaba en su sitio; la otra dicha al oído, con pausas y respiraciones propias. Pues eso son, más o menos, el <a href="/es/ballet-clasico/">clásico</a> y el <a href="/es/danza-contemporanea/">contemporáneo</a>: la misma lengua — el cuerpo — hablada con dos acentos muy distintos.</p>

<h2>el clásico: la belleza del código</h2>
<p>El ballet clásico es un lenguaje codificado desde hace más de tres siglos: las cinco posiciones, el vocabulario en francés, la verticalidad, la ligereza. Su gracia es precisamente esa: <strong>todo el mundo baila el mismo plié</strong>, y la belleza sale de pulirlo toda la vida. Da una base técnica que sirve para cualquier otro estilo, postura para el día a día y una disciplina que ordena la cabeza.</p>

<h2>el contemporáneo: el peso y la verdad</h2>
<p>El contemporáneo nació precisamente para romper el código: bailar descalzo, trabajar con el peso del cuerpo en lugar de contra él, bajar al suelo y volver a levantarse, respirar el movimiento. Aquí no se busca la forma perfecta sino <strong>el movimiento verdad</strong>: qué significa este gesto, de dónde sale, hacia dónde va. Es físico, es emocional y es profundamente creativo.</p>

<h2>¿cuál me conviene?</h2>
<p>Depende más del carácter que del cuerpo. Si te ordena la vida tener un marco claro y disfrutar del detalle, el clásico te enamorará. Si lo que te llama es expresar, explorar y que cada clase sea un viaje distinto, el contemporáneo es tu casa. Los niños suelen empezar por el clásico (la base lo agradece); los adolescentes y adultos a menudo se reparten por pura afinidad de piel.</p>

<h2>el secreto: se multiplican</h2>
<p>La respuesta que damos más a menudo es «¿por qué no ambos?». El clásico da al contemporáneo la técnica; el contemporáneo da al clásico la libertad. Nuestras alumnas que hacen los dos lo notan en semanas. Mira los grupos de cada disciplina en la <a href="/es/horarios/">parrilla de horarios</a> y, si dudas, empieza con una <a href="/es/blog/clase-de-prueba-gratuita/">clase de prueba gratuita</a> de cada uno: el cuerpo te dirá cuál le toca — o si le tocan los dos.</p>
""",
        "faqs_es": [
            ("¿puedo hacer contemporáneo sin haber hecho nunca clásico?",
             "Sí. La base clásica ayuda, pero los grupos de contemporáneo trabajan su propia técnica desde cero: peso, suelo, respiración y calidad de movimiento."),
            ("¿cuál es mejor para un niño que empieza?",
             "Para los más pequeños solemos recomendar empezar por el clásico o la iniciación a la danza, porque construyen una base que luego sirve para todo. A partir de los 8-10 años, manda la afinidad personal."),
            ("¿se pueden combinar las dos disciplinas?",
             "Es la combinación estrella: el clásico aporta técnica y el contemporáneo, libertad. Muchas alumnas de la escuela hacen ambas y el progreso se multiplica."),
        ],
    },
    {
        "slug": "ballar-en-familia",
        "slug_es": "bailar-en-familia",
        "categoria": "l'escola",
        "categoria_es": "la escuela",
        "data": "2026-05-27",
        "data_ca": "27 de maig de 2026",
        "data_es": "27 de mayo de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-familia.jpg",
        "img": "blog-familia.jpg",
        "img_alt": "Dues bosses de dansa penjades una al costat de l'altra, una de petita i una de gran, amb llum càlida",
        "img_alt_es": "Dos bolsas de danza colgadas una junto a la otra, una pequeña y una grande, con luz cálida",
        "related_pagines": ["dansa-adults", "dansa-infantil", "cos-benestar", "horaris"],
        "related_posts": ["comencar-dansa-adults"],

        "title": "ballar en família: quan mares i filles comparteixen escola · escola de dansa cristina colomé",
        "desc": "A l'escola és cada cop més habitual: la filla fa clàssic a una sala i la mare fa barre o ioga a l'altra. Per què compartir escola (que no classe) enforteix el vincle i simplifica la logística familiar.",
        "h1": "ballar en família: quan mares i filles comparteixen escola",
        "intro": "Una de les escenes que més ens agraden: la nena entra a la seva classe, i la mare — en lloc de fer temps en un banc — entra a la seva. Mateixa hora, mateixa escola, cadascuna al seu món.",
        "excerpt": "La filla fa clàssic a una sala i la mare fa barre o ioga a l'altra. Compartir escola (que no classe) enforteix el vincle i arregla la logística.",
        "cos": """
<p>Fa anys, la imatge típica de la porta de l'escola era una filera de mares i pares esperant amb el mòbil a la mà. Cada cop més, aquella espera s'ha convertit en una altra cosa: <strong>la seva pròpia classe</strong>. Mentre la petita fa clàssic infantil, la mare fa <a href="/cos-benestar/">barre o ioga</a>; mentre l'adolescent sua al hip-hop, el pare descobreix que el claqué era el seu ball secret.</p>

<h2>la logística que es resol sola</h2>
<p>El primer avantatge és pràctic i és enorme: <strong>un sol viatge, dues activitats</strong>. La conciliació és el gran enemic de l'exercici dels adults — «no tinc temps» quasi sempre vol dir «no tinc una hora que quadri». Si la teva hora quadra exactament amb la de la teva filla, l'excusa s'evapora. Mireu junts la <a href="/horaris/">graella</a>: hi ha més coincidències de les que us penseu.</p>

<h2>el vincle que es crea</h2>
<p>Hi ha alguna cosa especial a compartir el camí de l'escola: sortir de casa amb les bosses de dansa, comentar la classe de tornada, entendre de què parla l'altra quan diu que avui «li ha sortit el gir». No cal ballar juntes ni fer el mateix estil — de fet, gairebé millor que no: <strong>cadascuna té el seu espai</strong>, i el que es comparteix és la passió, no la sala.</p>

<h2>l'exemple silenciós</h2>
<p>I hi ha un efecte més profund que veiem sovint: quan una nena veu que la seva mare també va a classe, també s'equivoca, també repeteix i també progressa, el missatge que rep no és cap sermó — és un exemple. L'esforç, la constància i el gust per aprendre <strong>es transmeten millor ballant que dient-los</strong>.</p>

<h2>com quadrar-ho</h2>
<p>Digueu-nos els horaris de la criatura i us busquem les classes d'adults que hi encaixen — o al revés. I si fa temps que no us moveu, cap por: els grups d'<a href="/dansa-adults/">adults</a> tenen nivells d'iniciació de veritat, i la primera classe, com sempre, <a href="/blog/classe-de-prova-gratuita/">és gratuïta</a>. Potser d'aquí a uns mesos, la conversa del sopar serà quina de les dues té el festival més a punt.</p>
""",
        "faqs": [
            ("hi ha classes d'adults a la mateixa hora que les infantils?",
             "Moltes: la graella està pensada perquè les franges de tarda tinguin alhora grups infantils i d'adults (barre, ioga, clàssic, contemporani...). Digueu-nos l'horari del vostre fill i us busquem la coincidència."),
            ("mare i filla poden anar a la mateixa classe?",
             "Els grups van per edats, així que normalment cadascuna té el seu. És part de la gràcia: compartir escola i passió, cadascuna al seu espai."),
            ("fa anys que no faig exercici: puc començar igualment?",
             "I tant. Els grups d'adults d'iniciació comencen de zero de debò, i disciplines com el barre o el ioga són una porta d'entrada amable per a qualsevol condició física."),
        ],

        "title_es": "bailar en familia: cuando madres e hijas comparten escuela · escola de dansa cristina colomé",
        "desc_es": "En la escuela es cada vez más habitual: la hija hace clásico en una sala y la madre hace barre o yoga en la otra. Por qué compartir escuela (que no clase) refuerza el vínculo y simplifica la logística familiar.",
        "h1_es": "bailar en familia: cuando madres e hijas comparten escuela",
        "intro_es": "Una de las escenas que más nos gustan: la niña entra a su clase, y la madre — en lugar de hacer tiempo en un banco — entra a la suya. Misma hora, misma escuela, cada una en su mundo.",
        "excerpt_es": "La hija hace clásico en una sala y la madre hace barre o yoga en la otra. Compartir escuela (que no clase) refuerza el vínculo y arregla la logística.",
        "cos_es": """
<p>Hace años, la imagen típica de la puerta de la escuela era una fila de madres y padres esperando con el móvil en la mano. Cada vez más, esa espera se ha convertido en otra cosa: <strong>su propia clase</strong>. Mientras la pequeña hace clásico infantil, la madre hace <a href="/es/cuerpo-bienestar/">barre o yoga</a>; mientras el adolescente suda en el hip-hop, el padre descubre que el claqué era su baile secreto.</p>

<h2>la logística que se resuelve sola</h2>
<p>La primera ventaja es práctica y es enorme: <strong>un solo viaje, dos actividades</strong>. La conciliación es el gran enemigo del ejercicio de los adultos — «no tengo tiempo» casi siempre significa «no tengo una hora que cuadre». Si tu hora cuadra exactamente con la de tu hija, la excusa se evapora. Mirad juntos la <a href="/es/horarios/">parrilla</a>: hay más coincidencias de las que pensáis.</p>

<h2>el vínculo que se crea</h2>
<p>Hay algo especial en compartir el camino de la escuela: salir de casa con las bolsas de danza, comentar la clase a la vuelta, entender de qué habla la otra cuando dice que hoy «le ha salido el giro». No hace falta bailar juntas ni hacer el mismo estilo — de hecho, casi mejor que no: <strong>cada una tiene su espacio</strong>, y lo que se comparte es la pasión, no la sala.</p>

<h2>el ejemplo silencioso</h2>
<p>Y hay un efecto más profundo que vemos a menudo: cuando una niña ve que su madre también va a clase, también se equivoca, también repite y también progresa, el mensaje que recibe no es ningún sermón — es un ejemplo. El esfuerzo, la constancia y el gusto por aprender <strong>se transmiten mejor bailando que diciéndolos</strong>.</p>

<h2>cómo cuadrarlo</h2>
<p>Decidnos los horarios de la criatura y os buscamos las clases de adultos que encajan — o al revés. Y si hace tiempo que no os movéis, sin miedo: los grupos de <a href="/es/danza-adultos/">adultos</a> tienen niveles de iniciación de verdad, y la primera clase, como siempre, <a href="/es/blog/clase-de-prueba-gratuita/">es gratuita</a>. Quizá dentro de unos meses, la conversación de la cena sea cuál de las dos tiene el festival más a punto.</p>
""",
        "faqs_es": [
            ("¿hay clases de adultos a la misma hora que las infantiles?",
             "Muchas: la parrilla está pensada para que las franjas de tarde tengan a la vez grupos infantiles y de adultos (barre, yoga, clásico, contemporáneo...). Decidnos el horario de vuestro hijo y os buscamos la coincidencia."),
            ("¿madre e hija pueden ir a la misma clase?",
             "Los grupos van por edades, así que normalmente cada una tiene el suyo. Es parte de la gracia: compartir escuela y pasión, cada una en su espacio."),
            ("hace años que no hago ejercicio: ¿puedo empezar igualmente?",
             "Por supuesto. Los grupos de adultos de iniciación empiezan de cero de verdad, y disciplinas como el barre o el yoga son una puerta de entrada amable para cualquier condición física."),
        ],
    },
    {
        "slug": "musica-a-les-classes",
        "slug_es": "musica-en-las-clases",
        "categoria": "l'escola",
        "categoria_es": "la escuela",
        "data": "2026-05-20",
        "data_ca": "20 de maig de 2026",
        "data_es": "20 de mayo de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-musica.jpg",
        "img": "blog-musica.jpg",
        "img_alt": "Un altaveu antic i una llibreta de notes sobre una tauleta de fusta en una sala de dansa",
        "img_alt_es": "Un altavoz antiguo y una libreta de notas sobre una mesita de madera en una sala de danza",
        "related_pagines": ["ballet-classic", "hip-hop", "dansa-contemporania", "horaris"],
        "related_posts": ["dansa-i-timidesa"],

        "title": "la música de les classes: com la triem i per què importa · escola de dansa cristina colomé",
        "desc": "Del piano del clàssic a les llistes que demanen els adolescents de hip-hop: com es tria la música de cada classe de dansa, i per què és la meitat invisible de l'aprenentatge.",
        "h1": "la música de les classes: com la triem i per què importa tant",
        "intro": "Si preguntes a una alumna què recorda de fa tres cursos, potser no recordarà la coreografia — però taral·lejarà la cançó. La música és la meitat invisible de cada classe, i triar-la és un ofici.",
        "excerpt": "Del piano del clàssic a les llistes que demanen els adolescents: com es tria la música de cada classe i per què és la meitat de l'aprenentatge.",
        "cos": """
<p>Hi ha una feina que les professores fan cada setmana i que gairebé ningú veu: <strong>triar la música</strong>. Sembla un detall, però qui es dedica a ensenyar dansa sap que una classe amb la música ben triada funciona sola — i una amb la música equivocada costa el doble.</p>

<h2>al clàssic, la música és estructura</h2>
<p>Una classe de <a href="/ballet-classic/">ballet clàssic</a> té una arquitectura musical mil·limetrada: cada exercici demana el seu tempo, el seu compàs i el seu caràcter — un plié no respira igual que un gran allegro. Per això el repertori de piano per a classe és tot un gènere en ell mateix, i per això les alumnes de clàssic acaben tenint, sense adonar-se'n, una cultura musical clàssica que ja voldrien molts adults.</p>

<h2>al contemporani, la música és paisatge</h2>
<p>Al <a href="/dansa-contemporania/">contemporani</a> la música fa una altra feina: crea l'atmosfera on el moviment pren sentit. Un dia és un piano minimalista, l'altre una electrònica ambient, l'altre el silenci i la pròpia respiració. Aprendre a ballar «dins» de músiques tan diferents és part de la formació: el cos aprèn a escoltar.</p>

<h2>a les urbanes, la música és el pacte</h2>
<p>I al <a href="/hip-hop/">hip-hop</a> i al k-pop passa una cosa preciosa: la música és el pacte entre professora i alumnes. Les professores escolten què porta el grup — la cançó del moment, l'artista que els té el cap girat — i ho converteixen en coreografia. Quan un adolescent balla la seva música, la classe deixa de ser una activitat i passa a ser <strong>el seu moment de la setmana</strong>.</p>

<h2>un consell per a casa</h2>
<p>Si el teu fill o filla surt de classe cantussejant, aprofita-ho: pregunta-li quina cançó és, poseu-la a casa, deixa que t'ensenyi els passos. Aquell moment de cuina i sofà és or: consolida el que ha après i us regala una estona junts. I si la cançó se t'enganxa a tu també... ja saps <a href="/horaris/">on som</a>.</p>
""",
        "faqs": [
            ("les classes de clàssic es fan amb música en directe?",
             "Treballem amb el gran repertori de piano per a classe de ballet, triat exercici a exercici. L'estructura musical del clàssic és part fonamental del que s'aprèn."),
            ("els alumnes poden demanar cançons?",
             "A les disciplines urbanes, i tant: les professores escolten què porta el grup i ho incorporen a les coreografies. És part del que fa que les classes enganxin."),
            ("la dansa ajuda a l'educació musical?",
             "Moltíssim: ritme, compàs, fraseig, estils... Ballar és escoltar amb tot el cos, i aquesta escolta es queda per sempre."),
        ],

        "title_es": "la música de las clases: cómo la elegimos y por qué importa · escola de dansa cristina colomé",
        "desc_es": "Del piano del clásico a las listas que piden los adolescentes de hip-hop: cómo se elige la música de cada clase de danza, y por qué es la mitad invisible del aprendizaje.",
        "h1_es": "la música de las clases: cómo la elegimos y por qué importa tanto",
        "intro_es": "Si preguntas a una alumna qué recuerda de hace tres cursos, quizá no recuerde la coreografía — pero tarareará la canción. La música es la mitad invisible de cada clase, y elegirla es un oficio.",
        "excerpt_es": "Del piano del clásico a las listas que piden los adolescentes: cómo se elige la música de cada clase y por qué es la mitad del aprendizaje.",
        "cos_es": """
<p>Hay un trabajo que las profesoras hacen cada semana y que casi nadie ve: <strong>elegir la música</strong>. Parece un detalle, pero quien se dedica a enseñar danza sabe que una clase con la música bien elegida funciona sola — y una con la música equivocada cuesta el doble.</p>

<h2>en el clásico, la música es estructura</h2>
<p>Una clase de <a href="/es/ballet-clasico/">ballet clásico</a> tiene una arquitectura musical milimetrada: cada ejercicio pide su tempo, su compás y su carácter — un plié no respira igual que un gran allegro. Por eso el repertorio de piano para clase es todo un género en sí mismo, y por eso las alumnas de clásico acaban teniendo, sin darse cuenta, una cultura musical clásica que ya quisieran muchos adultos.</p>

<h2>en el contemporáneo, la música es paisaje</h2>
<p>En el <a href="/es/danza-contemporanea/">contemporáneo</a> la música hace otro trabajo: crea la atmósfera donde el movimiento cobra sentido. Un día es un piano minimalista, otro una electrónica ambient, otro el silencio y la propia respiración. Aprender a bailar «dentro» de músicas tan distintas es parte de la formación: el cuerpo aprende a escuchar.</p>

<h2>en las urbanas, la música es el pacto</h2>
<p>Y en el <a href="/es/hip-hop/">hip-hop</a> y el k-pop pasa algo precioso: la música es el pacto entre profesora y alumnos. Las profesoras escuchan qué trae el grupo — la canción del momento, el artista que les tiene la cabeza girada — y lo convierten en coreografía. Cuando un adolescente baila su música, la clase deja de ser una actividad y pasa a ser <strong>su momento de la semana</strong>.</p>

<h2>un consejo para casa</h2>
<p>Si tu hijo o hija sale de clase canturreando, aprovéchalo: pregúntale qué canción es, ponedla en casa, deja que te enseñe los pasos. Ese momento de cocina y sofá es oro: consolida lo aprendido y os regala un rato juntos. Y si la canción se te pega a ti también... ya sabes <a href="/es/horarios/">dónde estamos</a>.</p>
""",
        "faqs_es": [
            ("¿las clases de clásico se hacen con música en directo?",
             "Trabajamos con el gran repertorio de piano para clase de ballet, elegido ejercicio a ejercicio. La estructura musical del clásico es parte fundamental de lo que se aprende."),
            ("¿los alumnos pueden pedir canciones?",
             "En las disciplinas urbanas, por supuesto: las profesoras escuchan qué trae el grupo y lo incorporan a las coreografías. Es parte de lo que hace que las clases enganchen."),
            ("¿la danza ayuda a la educación musical?",
             "Muchísimo: ritmo, compás, fraseo, estilos... Bailar es escuchar con todo el cuerpo, y esa escucha se queda para siempre."),
        ],
    },

    {
        "slug": "dansa-oriental-forca-elegancia",
        "slug_es": "danza-oriental-fuerza-elegancia",
        "categoria": "estils",
        "categoria_es": "estilos",
        "data": "2026-05-13",
        "data_ca": "13 de maig de 2026",
        "data_es": "13 de mayo de 2026",
        "minuts": 4,
        "nom_wa": "dansa del ventre",
        "nom_wa_es": "danza del vientre",
        "og": "blog-oriental.jpg",
        "img": "blog-oriental.jpg",
        "img_alt": "Un mocador de dansa oriental amb monedes daurades sobre el parquet, amb llum càlida de tarda",
        "img_alt_es": "Un pañuelo de danza oriental con monedas doradas sobre el parquet, con luz cálida de tarde",
        "related_pagines": ["dansa-oriental", "dansa-adults", "cos-benestar", "horaris"],
        "related_posts": ["comencar-dansa-adults"],

        "title": "dansa oriental: la força que s'amaga darrere l'elegància · escola de dansa cristina colomé",
        "desc": "La dansa oriental (dansa del ventre) és una de les disciplines més completes per a adults: tècnica mil·lenària, treball profund del centre del cos i una relació amb el propi cos que canvia la mirada.",
        "h1": "dansa oriental: la força que s'amaga darrere l'elegància",
        "intro": "De fora es veu elegància: braços que onegen, malucs que dibuixen cercles, el dring de les monedes. De dins, és una de les disciplines més exigents i alliberadores que tenim a l'escola.",
        "excerpt": "La dansa oriental és de les disciplines més completes per a adults: tècnica mil·lenària, treball profund del centre i una nova relació amb el cos.",
        "cos": """
<p>Poques disciplines arrosseguen tants malentesos com la <a href="/dansa-oriental/">dansa oriental</a>. I poques sorprenen tant quan es prova: darrere de l'estètica hi ha una tècnica mil·lenària, un treball físic profund i — potser el més valuós — una manera nova de mirar-se el propi cos.</p>

<h2>una tècnica de precisió</h2>
<p>La dansa oriental es construeix sobre els <strong>aïllaments</strong>: moure el maluc sense moure les espatlles, dibuixar un vuit amb la cintura mentre els braços fan una altra frase. És feina de precisió quirúrgica que demana anys — i que enganxa precisament per això: sempre hi ha una capa més per polir. Els shimmies, els cercles, les ondulacions... cada element té la seva escola i la seva història.</p>

<h2>el centre del cos, despert</h2>
<p>Físicament és un entrenament esplèndid del <strong>core</strong>: tota la musculatura profunda de l'abdomen, l'esquena i el sòl pelvià treballa sense parar, però sense impacte. Per això és una disciplina tan agraïda a totes les edats adultes: enforteix allà on més ho necessitem, millora la postura i desperta zones del cos que la vida de cadira adorm.</p>

<h2>ballar per a una mateixa</h2>
<p>I hi ha l'efecte que les alumnes veteranes citen sempre: la dansa oriental <strong>reconcilia amb el propi cos</strong>. No hi ha un cos ideal per ballar-la — hi ha el teu, i la dansa el celebra tal com és. En un grup de dones de totes les edats i totes les formes, ballant una tradició que fa segles que celebra el moviment femení, passa una cosa difícil d'explicar i fàcil de sentir: una es fa amiga del mirall.</p>

<h2>vine a provar-ho</h2>
<p>Els grups d'oriental de l'escola van per nivells, del zero absolut a l'avançat, i el mocador de monedes — que fa tanta patxoca — te'l deixem el primer dia. <a href="/blog/classe-de-prova-gratuita/">La primera classe és gratuïta</a>: vine amb roba còmoda i deixa que els malucs facin la resta. Els horaris, com sempre, <a href="/horaris/">a la graella</a>.</p>
""",
        "faqs": [
            ("cal tenir bona forma física per començar dansa oriental?",
             "No: és una disciplina sense impacte que s'adapta a qualsevol punt de partida. La força del centre del cos es construeix a poc a poc, classe a classe."),
            ("la dansa oriental és només per a dones?",
             "Històricament la ballen persones de tots els gèneres i els nostres grups estan oberts a tothom. La majoria d'alumnes són dones, però la porta és oberta."),
            ("què em cal per a la primera classe?",
             "Roba còmoda que et deixi veure la cintura (o no, com et sentis bé) i peus descalços o mitjons. El mocador de monedes te'l deixem nosaltres."),
        ],

        "title_es": "danza oriental: la fuerza que se esconde tras la elegancia · escola de dansa cristina colomé",
        "desc_es": "La danza oriental (danza del vientre) es una de las disciplinas más completas para adultos: técnica milenaria, trabajo profundo del centro del cuerpo y una relación con el propio cuerpo que cambia la mirada.",
        "h1_es": "danza oriental: la fuerza que se esconde tras la elegancia",
        "intro_es": "Desde fuera se ve elegancia: brazos que ondean, caderas que dibujan círculos, el tintineo de las monedas. Desde dentro, es una de las disciplinas más exigentes y liberadoras que tenemos en la escuela.",
        "excerpt_es": "La danza oriental es de las disciplinas más completas para adultos: técnica milenaria, trabajo profundo del centro y una nueva relación con el cuerpo.",
        "cos_es": """
<p>Pocas disciplinas arrastran tantos malentendidos como la <a href="/es/danza-oriental/">danza oriental</a>. Y pocas sorprenden tanto cuando se prueba: detrás de la estética hay una técnica milenaria, un trabajo físico profundo y — quizá lo más valioso — una manera nueva de mirarse el propio cuerpo.</p>

<h2>una técnica de precisión</h2>
<p>La danza oriental se construye sobre los <strong>aislamientos</strong>: mover la cadera sin mover los hombros, dibujar un ocho con la cintura mientras los brazos hacen otra frase. Es trabajo de precisión quirúrgica que pide años — y que engancha precisamente por eso: siempre hay una capa más que pulir. Los shimmies, los círculos, las ondulaciones... cada elemento tiene su escuela y su historia.</p>

<h2>el centro del cuerpo, despierto</h2>
<p>Físicamente es un entrenamiento espléndido del <strong>core</strong>: toda la musculatura profunda del abdomen, la espalda y el suelo pélvico trabaja sin parar, pero sin impacto. Por eso es una disciplina tan agradecida a todas las edades adultas: fortalece donde más lo necesitamos, mejora la postura y despierta zonas del cuerpo que la vida de silla adormece.</p>

<h2>bailar para una misma</h2>
<p>Y está el efecto que las alumnas veteranas citan siempre: la danza oriental <strong>reconcilia con el propio cuerpo</strong>. No hay un cuerpo ideal para bailarla — está el tuyo, y la danza lo celebra tal como es. En un grupo de mujeres de todas las edades y todas las formas, bailando una tradición que lleva siglos celebrando el movimiento femenino, pasa algo difícil de explicar y fácil de sentir: una se hace amiga del espejo.</p>

<h2>ven a probarlo</h2>
<p>Los grupos de oriental de la escuela van por niveles, del cero absoluto al avanzado, y el pañuelo de monedas — que luce tanto — te lo dejamos el primer día. <a href="/es/blog/clase-de-prueba-gratuita/">La primera clase es gratuita</a>: ven con ropa cómoda y deja que las caderas hagan el resto. Los horarios, como siempre, <a href="/es/horarios/">en la parrilla</a>.</p>
""",
        "faqs_es": [
            ("¿hace falta buena forma física para empezar danza oriental?",
             "No: es una disciplina sin impacto que se adapta a cualquier punto de partida. La fuerza del centro del cuerpo se construye poco a poco, clase a clase."),
            ("¿la danza oriental es solo para mujeres?",
             "Históricamente la bailan personas de todos los géneros y nuestros grupos están abiertos a todo el mundo. La mayoría de alumnas son mujeres, pero la puerta está abierta."),
            ("¿qué necesito para la primera clase?",
             "Ropa cómoda que te deje ver la cintura (o no, como te sientas bien) y pies descalzos o calcetines. El pañuelo de monedas te lo dejamos nosotras."),
        ],
    },
    {
        "slug": "festival-fi-de-curs",
        "slug_es": "festival-fin-de-curso",
        "categoria": "l'escola",
        "categoria_es": "la escuela",
        "data": "2026-05-06",
        "data_ca": "6 de maig de 2026",
        "data_es": "6 de mayo de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-festival.jpg",
        "img": "blog-festival.jpg",
        "img_alt": "Un feix de llum d'escenari il·luminant el terra de fusta d'un teatre buit abans de la funció",
        "img_alt_es": "Un haz de luz de escenario iluminando el suelo de madera de un teatro vacío antes de la función",
        "related_pagines": ["formacio-escenica", "dansa-infantil", "musical-interpretacio", "horaris"],
        "related_posts": ["dansa-i-timidesa", "historia-escola-25-anys"],

        "title": "per què el festival de fi de curs és el cor de l'escola · escola de dansa cristina colomé",
        "desc": "El festival de fi de curs no és una exhibició: és el moment on tot l'aprenentatge de l'any pren sentit. Nervis, teló, famílies i el creixement que només dona un escenari de veritat.",
        "h1": "per què el festival de fi de curs és el cor de l'escola",
        "intro": "Cada juny, quan s'apaguen els llums del teatre i s'obre el teló, passa la cosa més important del curs. I no és la coreografia: és el que el escenari fa amb cada alumna.",
        "excerpt": "El festival no és una exhibició: és el moment on l'aprenentatge de l'any pren sentit. Nervis, teló i el creixement que només dona un escenari.",
        "cos": """
<p>Si ens preguntes quin dia de l'any resumeix millor què és l'escola, no et direm cap dimarts de classe: et direm <strong>el dia del festival</strong>. El teatre ple, les bambolines nervioses, les professores repassant entrades i sortides, i tres-centes famílies esperant que s'obri el teló.</p>

<h2>l'escenari ho canvia tot</h2>
<p>Es pot assajar una coreografia cent vegades a la sala, però l'escenari és una altra dimensió: els llums que t'encenen la pell, el públic que respira a les fosques, aquell silenci d'un segon abans que comenci la música. <strong>Cap classe pot ensenyar el que ensenya aquest moment</strong>: sortir, fer-ho, i descobrir que en eres capaç.</p>

<h2>els nervis són part del regal</h2>
<p>Sempre hi ha famílies que pateixen pels nervis de les criatures. El nostre missatge: els nervis són exactament el que hem vingut a treballar. Aprendre que la por escènica es transforma en energia, que l'equip et sosté i que després del teló hi ha l'aplaudiment — això és una lliçó de vida disfressada de ballet. Les alumnes de <a href="/formacio-escenica/">formació escènica</a> ho saben bé: l'escenari s'entrena, com tot.</p>

<h2>la feina invisible</h2>
<p>Un festival són mesos de feina que no es veu: triar músiques, cosir vestuaris, quadrar entrades de dues-centes criatures perquè tot flueixi, assajos generals on tot surt malament perquè el dia bo surti tot bé. És l'obra col·lectiva de tota l'escola — professores, famílies i alumnes — i per això el vincle que crea dura anys.</p>

<h2>un motiu per començar al setembre</h2>
<p>Si esteu dubtant si apuntar el vostre fill o filla, penseu-ho així: <strong>el curs és un viatge que acaba en un escenari</strong>. Començar al setembre vol dir tenir tot l'any per preparar aquell moment. I creieu-nos: la cara d'una nena saludant al públic amb el seu grup és de les coses que una família no oblida. <a href="/horaris/">Els horaris són aquí</a> — el teló del juny vinent, també.</p>
""",
        "faqs": [
            ("tots els alumnes participen al festival?",
             "Tots els grups hi tenen el seu número, dels més petits als adults. Participar és molt recomanable — és el gran moment del curs — però sempre es parla amb cada família."),
            ("i si al meu fill li fa por l'escenari?",
             "És normal i és part del procés: els nervis es treballen durant el curs i el grup sosté molt. La immensa majoria de pors escèniques es fonen quan s'obre el teló — i la sensació d'haver-ho fet val un tresor."),
            ("les famílies poden veure el festival?",
             "És clar: el festival es fa en un teatre amb entrades per a les famílies. És el dia que l'escola surt de Craywinckel i es planta davant del seu públic."),
        ],

        "title_es": "el festival de fin de curso, el corazón de la escuela · escola de dansa cristina colomé",
        "desc_es": "El festival de fin de curso no es una exhibición: es el momento donde todo el aprendizaje del año cobra sentido. Nervios, telón, familias y el crecimiento que solo da un escenario de verdad.",
        "h1_es": "por qué el festival de fin de curso es el corazón de la escuela",
        "intro_es": "Cada junio, cuando se apagan las luces del teatro y se abre el telón, pasa lo más importante del curso. Y no es la coreografía: es lo que el escenario hace con cada alumna.",
        "excerpt_es": "El festival no es una exhibición: es el momento donde el aprendizaje del año cobra sentido. Nervios, telón y el crecimiento que solo da un escenario.",
        "cos_es": """
<p>Si nos preguntas qué día del año resume mejor qué es la escuela, no te diremos ningún martes de clase: te diremos <strong>el día del festival</strong>. El teatro lleno, los bastidores nerviosos, las profesoras repasando entradas y salidas, y trescientas familias esperando que se abra el telón.</p>

<h2>el escenario lo cambia todo</h2>
<p>Se puede ensayar una coreografía cien veces en la sala, pero el escenario es otra dimensión: las luces que te encienden la piel, el público que respira en la oscuridad, ese silencio de un segundo antes de que empiece la música. <strong>Ninguna clase puede enseñar lo que enseña ese momento</strong>: salir, hacerlo, y descubrir que eras capaz.</p>

<h2>los nervios son parte del regalo</h2>
<p>Siempre hay familias que sufren por los nervios de las criaturas. Nuestro mensaje: los nervios son exactamente lo que hemos venido a trabajar. Aprender que el miedo escénico se transforma en energía, que el equipo te sostiene y que después del telón está el aplauso — eso es una lección de vida disfrazada de ballet. Las alumnas de <a href="/es/formacion-escenica/">formación escénica</a> lo saben bien: el escenario se entrena, como todo.</p>

<h2>el trabajo invisible</h2>
<p>Un festival son meses de trabajo que no se ve: elegir músicas, coser vestuarios, cuadrar entradas de doscientas criaturas para que todo fluya, ensayos generales donde todo sale mal para que el día bueno salga todo bien. Es la obra colectiva de toda la escuela — profesoras, familias y alumnas — y por eso el vínculo que crea dura años.</p>

<h2>un motivo para empezar en septiembre</h2>
<p>Si estáis dudando si apuntar a vuestro hijo o hija, pensadlo así: <strong>el curso es un viaje que termina en un escenario</strong>. Empezar en septiembre significa tener todo el año para preparar ese momento. Y creednos: la cara de una niña saludando al público con su grupo es de las cosas que una familia no olvida. <a href="/es/horarios/">Los horarios están aquí</a> — el telón del próximo junio, también.</p>
""",
        "faqs_es": [
            ("¿todos los alumnos participan en el festival?",
             "Todos los grupos tienen su número, de los más pequeños a los adultos. Participar es muy recomendable — es el gran momento del curso — pero siempre se habla con cada familia."),
            ("¿y si a mi hijo le da miedo el escenario?",
             "Es normal y es parte del proceso: los nervios se trabajan durante el curso y el grupo sostiene mucho. La inmensa mayoría de miedos escénicos se funden cuando se abre el telón — y la sensación de haberlo hecho vale un tesoro."),
            ("¿las familias pueden ver el festival?",
             "Claro: el festival se hace en un teatro con entradas para las familias. Es el día que la escuela sale de Craywinckel y se planta ante su público."),
        ],
    },

    {
        "slug": "ballar-als-50-i-mes",
        "slug_es": "bailar-a-los-50-y-mas",
        "categoria": "adults",
        "categoria_es": "adultos",
        "data": "2026-04-29",
        "data_ca": "29 d'abril de 2026",
        "data_es": "29 de abril de 2026",
        "minuts": 4,
        "nom_wa": "dansa per a adults",
        "nom_wa_es": "danza para adultos",
        "og": "blog-adults-grans.jpg",
        "img": "blog-adults-grans.jpg",
        "img_alt": "Unes sabatilles de dansa clares amb una tovallola i una ampolla d'aigua sobre un banc de fusta",
        "img_alt_es": "Unas zapatillas de danza claras con una toalla y una botella de agua sobre un banco de madera",
        "related_pagines": ["dansa-adults", "cos-benestar", "ball-espanyol", "horaris"],
        "related_posts": ["comencar-dansa-adults", "barre-entrenament-ballet"],

        "title": "classes de dansa per a més grans de 50 i 60 anys · escola de dansa cristina colomé",
        "desc": "Classes de dansa per a més grans de 50 i 60 anys a Sant Gervasi (Barcelona): barre els matins, clàssic, espanyol i més, amb grups d'iniciació. Per què mai no és tard i per on començar.",
        "h1": "ballar als 50, als 60 i més enllà: el cos ho agraeix",
        "intro": "Hi ha una idea que voldríem esborrar per sempre: que la dansa és cosa de joves. A les nostres sales hi ha alumnes que van començar amb els cabells ja blancs — i són de les més constants de l'escola.",
        "excerpt": "La dansa és de les millors activitats a partir dels 50: memòria, equilibri, força i vida social en una sola hora. Mai no és tard.",
        "cos": """
<p>«Jo ja no tinc edat.» Si ens donessin un euro per cada cop que ho hem sentit a recepció — i un altre per cada cop que la mateixa persona, tres mesos després, surt de classe radiant — tindríem el parquet fet d'or. La veritat, avalada per l'experiència i per la ciència: <strong>a partir dels 50, ballar és de les millors coses que pots fer pel teu cos i pel teu cap</strong>.</p>

<h2>el que diu la ciència</h2>
<p>Ballar és de les poques activitats que entrena el cos i el cervell alhora: memòria (les coreografies), coordinació, equilibri, ritme i decisió en temps real. Els estudis que comparen activitats en persones grans donen a la dansa un lloc d'honor precisament per aquesta combinació — i els metges la recomanen cada cop més per mantenir l'agilitat física i mental.</p>

<h2>el que diu l'experiència</h2>
<p>El que veiem nosaltres cada setmana: millora la postura en poques setmanes, els equilibris guanyen seguretat, l'esquena es queixa menys i — potser el més important — <strong>la setmana té una cita fixa amb una mateixa</strong>. La classe és una hora on el cap només pot ser allà: comptant, escoltant, ballant. La millor desconnexió que existeix.</p>

<h2>per on començar</h2>
<p>Depèn del que et demani el cos. El <a href="/cos-benestar/">barre i el ioga</a> són portes d'entrada suaus i molt completes; el <a href="/ball-espanyol/">ball espanyol</a> i la dansa oriental tenen una riquesa i una alegria que enganxen; i el clàssic per a adults — sí, es pot començar clàssic de gran — és elegància pura a foc lent. Tots els grups d'<a href="/dansa-adults/">adults</a> tenen nivells d'iniciació on ningú no espera que sàpigues res.</p>

<h2>classes concretes per començar passats els 60</h2>
<ul>
<li><strong>Barre, dilluns i dimecres a les 10 del matí.</strong> És la porta d'entrada que més recomanem a partir dels 60: es treballa a la barra, amb suport, i combina força, equilibri i postura. A més, és en horari de matí, quan la sala és tranquil·la.</li>
<li><strong>Ioga, dimarts i dijous a les 20.45.</strong> Per a qui busca flexibilitat i calma al vespre.</li>
<li><strong>Grups d'adults d'iniciació als vespres</strong>, entre les 18.30 i les 21.45: clàssic, ball espanyol i més, per nivells. Els trobaràs tots a <a href="/dansa-adults/">dansa per a adults</a>.</li>
</ul>
<p>Si tens alguna limitació (genolls, esquena, una operació recent), explica-la a la professora el primer dia: els exercicis s'adapten.</p>

<h2>l'única condició</h2>
<p>Venir. La resta — el nivell, la forma, la vergonya dels primers dies — es resol sol amb les setmanes. La primera classe <a href="/blog/classe-de-prova-gratuita/">és gratuïta</a> i sense compromís, i els horaris de matí i vespre són a la <a href="/horaris/">graella</a>. El cos que tens és el cos perfecte per començar: és l'únic que necessites portar.</p>
""",
        "faqs": [
            ("puc començar a ballar dels 50 en amunt sense haver ballat mai?",
             "I tant: tenim alumnes que van començar de zero passats els 50 i els 60. Els grups d'iniciació per a adults comencen des del principi de debò, i el progrés arriba abans del que et penses."),
            ("quina disciplina va millor per començar de gran?",
             "El barre i el ioga són les portes més suaus; el ball espanyol, l'oriental i el clàssic per a adults, les més riques en tècnica i tradició. La millor és la que et faci venir de gust tornar."),
            ("i si tinc alguna limitació física?",
             "Explica-nos-la i adaptem: les professores ajusten exercicis contínuament. La dansa ben ensenyada suma salut, mai en resta."),
            ("hi ha classes de dansa al matí per a gent gran?",
             "Sí: el barre, els dilluns i els dimecres a les 10 del matí. És una classe a la barra, amb suport, pensada per treballar força, equilibri i postura, i és de les preferides de qui comença passats els 60."),
        ],

        "title_es": "clases de baile para mayores de 50 y 60 años · escola de dansa cristina colomé",
        "desc_es": "Clases de baile para mayores de 50 y de 60 en Sant Gervasi (Barcelona): barre por la mañana, clásico, español y más, con grupos de iniciación. Por qué nunca es tarde y por dónde empezar.",
        "h1_es": "bailar a los 50, a los 60 y más allá: el cuerpo lo agradece",
        "intro_es": "Hay una idea que querríamos borrar para siempre: que la danza es cosa de jóvenes. En nuestras salas hay alumnas que empezaron con el pelo ya blanco — y son de las más constantes de la escuela.",
        "excerpt_es": "La danza es de las mejores actividades a partir de los 50: memoria, equilibrio, fuerza y vida social en una sola hora. Nunca es tarde.",
        "cos_es": """
<p>«Yo ya no tengo edad.» Si nos dieran un euro por cada vez que lo hemos oído en recepción — y otro por cada vez que la misma persona, tres meses después, sale de clase radiante — tendríamos el parquet hecho de oro. La verdad, avalada por la experiencia y por la ciencia: <strong>a partir de los 50, bailar es de las mejores cosas que puedes hacer por tu cuerpo y por tu cabeza</strong>.</p>

<h2>lo que dice la ciencia</h2>
<p>Bailar es de las pocas actividades que entrena el cuerpo y el cerebro a la vez: memoria (las coreografías), coordinación, equilibrio, ritmo y decisión en tiempo real. Los estudios que comparan actividades en personas mayores dan a la danza un lugar de honor precisamente por esta combinación — y los médicos la recomiendan cada vez más para mantener la agilidad física y mental.</p>

<h2>lo que dice la experiencia</h2>
<p>Lo que vemos nosotras cada semana: mejora la postura en pocas semanas, los equilibrios ganan seguridad, la espalda se queja menos y — quizá lo más importante — <strong>la semana tiene una cita fija con una misma</strong>. La clase es una hora donde la cabeza solo puede estar allí: contando, escuchando, bailando. La mejor desconexión que existe.</p>

<h2>por dónde empezar</h2>
<p>Depende de lo que te pida el cuerpo. El <a href="/es/cuerpo-bienestar/">barre y el yoga</a> son puertas de entrada suaves y muy completas; el <a href="/es/baile-espanol/">baile español</a> y la danza oriental tienen una riqueza y una alegría que enganchan; y el clásico para adultos — sí, se puede empezar clásico de mayor — es elegancia pura a fuego lento. Todos los grupos de <a href="/es/danza-adultos/">adultos</a> tienen niveles de iniciación donde nadie espera que sepas nada.</p>

<h2>clases concretas para empezar pasados los 60</h2>
<ul>
<li><strong>Barre, lunes y miércoles a las 10 de la mañana.</strong> Es la puerta de entrada que más recomendamos a partir de los 60: se trabaja en la barra, con apoyo, y combina fuerza, equilibrio y postura. Además, es por la mañana, cuando la sala está tranquila.</li>
<li><strong>Yoga, martes y jueves a las 20.45.</strong> Para quien busca flexibilidad y calma por la noche.</li>
<li><strong>Grupos de adultos de iniciación por la tarde-noche</strong>, entre las 18.30 y las 21.45: clásico, baile español y más, por niveles. Los encontrarás todos en <a href="/es/danza-adultos/">danza para adultos</a>.</li>
</ul>
<p>Si tienes alguna limitación (rodillas, espalda, una operación reciente), cuéntasela a la profesora el primer día: los ejercicios se adaptan.</p>

<h2>la única condición</h2>
<p>Venir. El resto — el nivel, la forma, la vergüenza de los primeros días — se resuelve solo con las semanas. La primera clase <a href="/es/blog/clase-de-prueba-gratuita/">es gratuita</a> y sin compromiso, y los horarios de mañana y tarde están en la <a href="/es/horarios/">parrilla</a>. El cuerpo que tienes es el cuerpo perfecto para empezar: es lo único que necesitas traer.</p>
""",
        "faqs_es": [
            ("¿puedo empezar a bailar de los 50 en adelante sin haber bailado nunca?",
             "Por supuesto: tenemos alumnas que empezaron de cero pasados los 50 y los 60. Los grupos de iniciación para adultos empiezan desde el principio de verdad, y el progreso llega antes de lo que crees."),
            ("¿qué disciplina va mejor para empezar de mayor?",
             "El barre y el yoga son las puertas más suaves; el baile español, la oriental y el clásico para adultos, las más ricas en técnica y tradición. La mejor es la que te dé ganas de volver."),
            ("¿y si tengo alguna limitación física?",
             "Cuéntanosla y adaptamos: las profesoras ajustan ejercicios continuamente. La danza bien enseñada suma salud, nunca resta."),
            ("¿hay clases de baile por la mañana para mayores?",
             "Sí: el barre, los lunes y los miércoles a las 10 de la mañana. Es una clase en la barra, con apoyo, pensada para trabajar fuerza, equilibrio y postura, y es de las preferidas de quien empieza pasados los 60."),
        ],
    },
    {
        "slug": "kpop-heels-joves",
        "slug_es": "kpop-heels-jovenes",
        "categoria": "estils",
        "categoria_es": "estilos",
        "data": "2026-04-22",
        "data_ca": "22 d'abril de 2026",
        "data_es": "22 de abril de 2026",
        "minuts": 4,
        "nom_wa": "k-pop",
        "nom_wa_es": "k-pop",
        "og": "blog-kpop.jpg",
        "img": "blog-kpop.jpg",
        "img_alt": "Unes sabates de taló per ballar heels sobre el parquet d'una sala amb llum càlida de tarda",
        "img_alt_es": "Unos zapatos de tacón para bailar heels sobre el parquet de una sala con luz cálida de tarde",
        "related_pagines": ["k-pop-heels", "hip-hop", "jazz", "horaris"],
        "related_posts": ["hip-hop-nens-adolescents"],

        "title": "k-pop i heels: les classes que fan venir els joves corrent · escola de dansa cristina colomé",
        "desc": "El k-pop i les heels són les disciplines que més creixen entre adolescents i joves adults: coreografies virals, point dance, empoderament i molta més tècnica de la que sembla.",
        "h1": "k-pop i heels: les classes que fan venir els joves corrents",
        "intro": "Hi ha dues paraules que fan brillar els ulls de mitja adolescència: k-pop i heels. I darrere del fenomen viral hi ha el que més ens agrada: tècnica, treball i una confiança que es veu créixer setmana a setmana.",
        "excerpt": "K-pop i heels són les disciplines que més creixen entre joves: coreografies virals, point dance, empoderament i més tècnica de la que sembla.",
        "cos": """
<p>Quan vam obrir els grups de <a href="/k-pop-heels/">k-pop i heels</a>, sabíem que agradarien. El que no sabíem és que es convertirien en la porta per on tota una generació entraria a la dansa. Adolescents que mai no s'haurien apuntat a ballet arriben pel k-pop — i acaben descobrint que ballar era el seu lloc.</p>

<h2>k-pop: la coreografia com a idioma</h2>
<p>El k-pop ha fet una cosa única: ha tornat a posar la coreografia al centre de la música pop. Cada cançó té el seu <strong>point dance</strong> — aquell pas signatura pensat perquè milions de fans l'imitin — i les formacions canvien amb una precisió mil·limètrica. A classe aprenem les coreografies dels grups del moment tal com són, i això vol dir treballar neteja, sincronia i memòria a un nivell que sorprendria qualsevol escèptic.</p>

<h2>heels: força sobre talons</h2>
<p>Les heels són una altra història i el mateix destí: ballar amb talons no és un caprici estètic, és <strong>un treball de força, equilibri i presència</strong> que transforma la manera de moure's — i de plantar-se al món. És una classe d'empoderament pur: esquena recta, mirada endavant i una seguretat que se'n va cap a la vida de fora de la sala.</p>

<h2>més tècnica de la que sembla</h2>
<p>Totes dues disciplines beuen del jazz, del hip-hop i fins i tot del vogue: aïllaments, línies, musicalitat, actitud. Qui ve «només» a ballar la cançó del moment s'emporta, sense adonar-se'n, una formació de dansa contemporània urbana molt completa. I qui vulgui anar més enllà té el <a href="/hip-hop/">hip-hop</a> i el <a href="/jazz/">jazz</a> a un passadís de distància.</p>

<h2>vine amb la cançó al cap</h2>
<p>Si tens (o tens a casa) algú que es passa el dia imitant coreografies davant del mirall, ja saps què li has de dir: que això, ben après i amb grup, és mil vegades millor. <a href="/blog/classe-de-prova-gratuita/">Primera classe gratuïta</a>, horaris <a href="/horaris/">a la graella</a>, i els talons — per a heels — quan la professora digui que els peus estan a punt.</p>
""",
        "faqs": [
            ("a partir de quina edat es pot fer k-pop?",
             "Els grups de k-pop són juvenils: pensats per a adolescents i joves. Els més petits poden començar per hip-hop o jazz infantil i fer el salt quan toqui."),
            ("cal portar talons a la primera classe de heels?",
             "No: es comença treballant la tècnica amb esportives, i els talons s'incorporen quan la base de força i equilibri està construïda. La professora t'orientarà sobre quins talons comprar."),
            ("les coreografies són les originals dels grups de k-pop?",
             "Sí: aprenem les coreografies reals dels grups del moment, adaptant la dificultat al nivell del grup. La satisfacció de clavar el point dance de la teva cançó no té preu."),
        ],

        "title_es": "k-pop y heels: las clases que más gustan a los jóvenes · escola de dansa cristina colomé",
        "desc_es": "El k-pop y las heels son las disciplinas que más crecen entre adolescentes y jóvenes adultos: coreografías virales, point dance, empoderamiento y mucha más técnica de la que parece.",
        "h1_es": "k-pop y heels: las clases que hacen venir corriendo a los jóvenes",
        "intro_es": "Hay dos palabras que hacen brillar los ojos de media adolescencia: k-pop y heels. Y detrás del fenómeno viral está lo que más nos gusta: técnica, trabajo y una confianza que se ve crecer semana a semana.",
        "excerpt_es": "K-pop y heels son las disciplinas que más crecen entre jóvenes: coreografías virales, point dance, empoderamiento y más técnica de la que parece.",
        "cos_es": """
<p>Cuando abrimos los grupos de <a href="/es/k-pop-heels/">k-pop y heels</a>, sabíamos que gustarían. Lo que no sabíamos es que se convertirían en la puerta por donde toda una generación entraría a la danza. Adolescentes que nunca se habrían apuntado a ballet llegan por el k-pop — y acaban descubriendo que bailar era su lugar.</p>

<h2>k-pop: la coreografía como idioma</h2>
<p>El k-pop ha hecho algo único: ha vuelto a poner la coreografía en el centro de la música pop. Cada canción tiene su <strong>point dance</strong> — ese paso firma pensado para que millones de fans lo imiten — y las formaciones cambian con una precisión milimétrica. En clase aprendemos las coreografías de los grupos del momento tal como son, y eso significa trabajar limpieza, sincronía y memoria a un nivel que sorprendería a cualquier escéptico.</p>

<h2>heels: fuerza sobre tacones</h2>
<p>Las heels son otra historia y el mismo destino: bailar con tacones no es un capricho estético, es <strong>un trabajo de fuerza, equilibrio y presencia</strong> que transforma la manera de moverse — y de plantarse en el mundo. Es una clase de empoderamiento puro: espalda recta, mirada al frente y una seguridad que se va hacia la vida de fuera de la sala.</p>

<h2>más técnica de la que parece</h2>
<p>Ambas disciplinas beben del jazz, del hip-hop e incluso del vogue: aislamientos, líneas, musicalidad, actitud. Quien viene «solo» a bailar la canción del momento se lleva, sin darse cuenta, una formación de danza urbana contemporánea muy completa. Y quien quiera ir más allá tiene el <a href="/es/hip-hop/">hip-hop</a> y el <a href="/es/jazz/">jazz</a> a un pasillo de distancia.</p>

<h2>ven con la canción en la cabeza</h2>
<p>Si tienes (o tienes en casa) a alguien que se pasa el día imitando coreografías delante del espejo, ya sabes qué decirle: que eso, bien aprendido y con grupo, es mil veces mejor. <a href="/es/blog/clase-de-prueba-gratuita/">Primera clase gratuita</a>, horarios <a href="/es/horarios/">en la parrilla</a>, y los tacones — para heels — cuando la profesora diga que los pies están a punto.</p>
""",
        "faqs_es": [
            ("¿a partir de qué edad se puede hacer k-pop?",
             "Los grupos de k-pop son juveniles: pensados para adolescentes y jóvenes. Los más pequeños pueden empezar por hip-hop o jazz infantil y dar el salto cuando toque."),
            ("¿hay que llevar tacones a la primera clase de heels?",
             "No: se empieza trabajando la técnica con deportivas, y los tacones se incorporan cuando la base de fuerza y equilibrio está construida. La profesora te orientará sobre qué tacones comprar."),
            ("¿las coreografías son las originales de los grupos de k-pop?",
             "Sí: aprendemos las coreografías reales de los grupos del momento, adaptando la dificultad al nivel del grupo. La satisfacción de clavar el point dance de tu canción no tiene precio."),
        ],
    },
    {
        "slug": "primeres-setmanes-de-curs",
        "slug_es": "primeras-semanas-de-curso",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-09-08",
        "data_ca": "8 de setembre de 2026",
        "data_es": "8 de septiembre de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-primeres-setmanes.jpg",
        "img": "blog-primeres-setmanes.jpg",
        "img_alt": "Una bossa de dansa i una jaqueta granat penjades a la barra d'una sala, amb unes sabatilles roses a terra",
        "img_alt_es": "Una bolsa de danza y una chaqueta granate colgadas en la barra de una sala, con unas zapatillas rosas en el suelo",
        "related_pagines": ["dansa-infantil", "horaris", "hip-hop"],
        "related_posts": ["triar-estil-dansa-fill", "dansa-i-timidesa"],

        "title": "primeres setmanes de curs: com saber si la classe li encaixa · escola de dansa cristina colomé",
        "desc": "El setembre enganya: l'adaptació a una extraescolar nova dura entre dues i quatre setmanes. Els senyals que la classe de dansa encaixa, els que demanen un ajust, i com ho resolem a l'escola sense drames.",
        "h1": "les primeres setmanes de curs: com saber si la classe li encaixa",
        "excerpt": "El setembre enganya: l'adaptació dura entre dues i quatre setmanes. Els senyals que la classe encaixa, els que demanen un ajust, i com ho resolem sense drames.",
        "intro": "Primera setmana de classes: uns surten de la sala volant, altres arrufen el nas. Abans de treure conclusions, llegeix això — l'adaptació té els seus temps, i gairebé tot té solució fàcil.",
        "cos": """
<p>Cada setembre es repeteix la mateixa escena a recepció: una mare ens explica, una mica angoixada, que la seva filla «no ho té clar». Que el primer dia va sortir contenta però el segon no volia entrar. Que potser s'han equivocat d'extraescolar. La nostra resposta, després de més de 25 anys de setembres, és gairebé sempre la mateixa: <strong>encara és aviat per saber-ho</strong>. L'adaptació a una activitat nova — grup nou, professora nova, llenguatge nou — dura entre dues i quatre setmanes. Jutjar una classe pel primer dia és com jutjar un llibre per la primera pàgina.</p>

<h2>els senyals que sí: la classe li encaixa</h2>
<p>No cal que surti cada dia eufòric. Els senyals bons són més discrets:</p>
<ul>
<li><strong>Parla de la classe a casa</strong> — encara que sigui per explicar una tonteria: com es diu la professora, què ha fet una companya, un pas amb un nom graciós.</li>
<li><strong>El cos se'n recorda</strong> — assaja passos davant del mirall, balla la cançó de classe quan sona al cotxe.</li>
<li><strong>Pregunta quan hi torna</strong> — ni que sigui amb un «demà tinc dansa?» dit de passada.</li>
<li><strong>Dins la sala està connectat</strong> — mira la professora, ho intenta. Això les professores ho veuen de seguida, i és el senyal que més compta.</li>
</ul>

<h2>els senyals que demanen un ajust (que no és el mateix que plegar)</h2>
<p>De vegades la dansa encaixa però <em>aquella</em> classe no. Passa, i té solucions senzilles:</p>
<ul>
<li><strong>«S'avorreix»</strong> — sovint vol dir que el nivell del grup li queda curt o llarg. Un canvi de grup dins del mateix estil ho arregla en una setmana.</li>
<li><strong>«Diu que no és el que s'esperava»</strong> — potser va demanar hip-hop imaginant una cosa i la seva energia és més de <a href="/dansa-contemporania/">contemporani</a>, o al revés. Canviar d'estil a l'inici de curs és fàcil i no es perd res.</li>
<li><strong>«Li fa vergonya»</strong> — la timidesa a l'inici és normalíssima i la dansa és justament una de les millors eines per treballar-la. Donem-li les quatre setmanes senceres abans de decidir res.</li>
<li><strong>«No vol anar-hi mai»</strong> — si després d'un mes la resistència és sistemàtica i dins la sala està desconnectat, llavors sí: parlem-ne. Potser no és el moment, i no passa res. La porta queda oberta.</li>
</ul>

<h2>com ho resolem a l'escola</h2>
<p>El circuit és curt i sense drames: <strong>parla amb la professora o amb recepció</strong>. La professora ja té una opinió formada de com està el teu fill dins la sala — de fet, sovint és ella qui ens avisa primer que un alumne estaria millor en un altre grup. Els canvis de grup o d'estil a principi de curs són habituals, es fan en dos dies i el nen ho viu com una cosa natural, no com un fracàs. I si el que cal és provar una disciplina diferent, la <a href="/blog/classe-de-prova-gratuita/">classe de prova</a> torna a estar disponible: millor quinze minuts de conversa i un canvi a temps que un curs sencer a mig gas.</p>

<p>El que mai recomanem és plegar la segona setmana. No pel nostre interès — un alumne desmotivat tampoc no ens fa cap favor — sinó perquè l'experiència ens diu que la immensa majoria de «no ho tinc clar» de setembre es converteixen en «no vull que s'acabi» al juny. Doneu-li temps, mireu els senyals, i parlem.</p>
""",
        "faqs": [
            ("quant dura l'adaptació normal a una extraescolar nova?",
             "Entre dues i quatre setmanes. Grup nou, professora nova i rutina nova demanen temps: el primer dia gairebé mai és representatiu, ni quan va malament ni quan va molt bé."),
            ("la segona setmana no vol tornar-hi. Què faig?",
             "No decideixis encara: parla amb la professora, que veu com està el teu fill dins la sala. Sovint és cosa del grup (nivell) o de l'estil, i totes dues coses es canvien fàcilment a principi de curs."),
            ("podem canviar de grup o d'estil a mig curs?",
             "Sí, i a principi de curs encara més fàcilment: els canvis es fan en un parell de dies parlant amb recepció. La quota no canvia si el nombre d'activitats és el mateix."),
            ("i si definitivament no li agrada la dansa?",
             "No passa res: millor descobrir-ho havent-ho provat de veritat. Es pot donar de baixa sense penalització, i la porta queda oberta per tornar-ho a provar més endavant — passa més sovint del que et penses."),
        ],

        "title_es": "primeras semanas de curso: cómo saber si la clase le encaja · escola de dansa cristina colomé",
        "desc_es": "Septiembre engaña: la adaptación a una extraescolar nueva dura entre dos y cuatro semanas. Las señales de que la clase de danza encaja, las que piden un ajuste, y cómo lo resolvemos en la escuela sin dramas.",
        "h1_es": "las primeras semanas de curso: cómo saber si la clase le encaja",
        "excerpt_es": "Septiembre engaña: la adaptación dura entre dos y cuatro semanas. Las señales de que la clase encaja, las que piden un ajuste, y cómo lo resolvemos sin dramas.",
        "intro_es": "Primera semana de clases: unos salen de la sala volando, otros arrugan la nariz. Antes de sacar conclusiones, lee esto — la adaptación tiene sus tiempos, y casi todo tiene solución fácil.",
        "cos_es": """
<p>Cada septiembre se repite la misma escena en recepción: una madre nos cuenta, algo angustiada, que su hija «no lo tiene claro». Que el primer día salió contenta pero el segundo no quería entrar. Que quizá se han equivocado de extraescolar. Nuestra respuesta, después de más de 25 años de septiembres, es casi siempre la misma: <strong>todavía es pronto para saberlo</strong>. La adaptación a una actividad nueva — grupo nuevo, profesora nueva, lenguaje nuevo — dura entre dos y cuatro semanas. Juzgar una clase por el primer día es como juzgar un libro por la primera página.</p>

<h2>las señales de que sí: la clase le encaja</h2>
<p>No hace falta que salga cada día eufórico. Las señales buenas son más discretas:</p>
<ul>
<li><strong>Habla de la clase en casa</strong> — aunque sea para contar una tontería: cómo se llama la profesora, qué ha hecho una compañera, un paso con un nombre gracioso.</li>
<li><strong>El cuerpo se acuerda</strong> — ensaya pasos delante del espejo, baila la canción de clase cuando suena en el coche.</li>
<li><strong>Pregunta cuándo vuelve</strong> — aunque sea con un «¿mañana tengo danza?» dicho de pasada.</li>
<li><strong>Dentro de la sala está conectado</strong> — mira a la profesora, lo intenta. Eso las profesoras lo ven enseguida, y es la señal que más cuenta.</li>
</ul>

<h2>las señales que piden un ajuste (que no es lo mismo que dejarlo)</h2>
<p>A veces la danza encaja pero <em>esa</em> clase no. Pasa, y tiene soluciones sencillas:</p>
<ul>
<li><strong>«Se aburre»</strong> — a menudo significa que el nivel del grupo se le queda corto o largo. Un cambio de grupo dentro del mismo estilo lo arregla en una semana.</li>
<li><strong>«Dice que no es lo que esperaba»</strong> — quizá pidió hip-hop imaginando una cosa y su energía es más de <a href="/es/danza-contemporanea/">contemporáneo</a>, o al revés. Cambiar de estilo a principio de curso es fácil y no se pierde nada.</li>
<li><strong>«Le da vergüenza»</strong> — la timidez al principio es normalísima y la danza es justamente una de las mejores herramientas para trabajarla. Démosle las cuatro semanas enteras antes de decidir nada.</li>
<li><strong>«No quiere ir nunca»</strong> — si después de un mes la resistencia es sistemática y dentro de la sala está desconectado, entonces sí: hablemos. Quizá no es el momento, y no pasa nada. La puerta queda abierta.</li>
</ul>

<h2>cómo lo resolvemos en la escuela</h2>
<p>El circuito es corto y sin dramas: <strong>habla con la profesora o con recepción</strong>. La profesora ya tiene una opinión formada de cómo está tu hijo dentro de la sala — de hecho, a menudo es ella quien nos avisa primero de que un alumno estaría mejor en otro grupo. Los cambios de grupo o de estilo a principio de curso son habituales, se hacen en dos días y el niño lo vive como algo natural, no como un fracaso. Y si lo que hace falta es probar una disciplina diferente, la <a href="/es/blog/clase-de-prueba-gratuita/">clase de prueba</a> vuelve a estar disponible: mejor quince minutos de conversación y un cambio a tiempo que un curso entero a medio gas.</p>

<p>Lo que nunca recomendamos es dejarlo la segunda semana. No por nuestro interés — un alumno desmotivado tampoco nos hace ningún favor — sino porque la experiencia nos dice que la inmensa mayoría de «no lo tengo claro» de septiembre se convierten en «no quiero que se acabe» en junio. Dadle tiempo, mirad las señales, y hablamos.</p>
""",
        "faqs_es": [
            ("¿cuánto dura la adaptación normal a una extraescolar nueva?",
             "Entre dos y cuatro semanas. Grupo nuevo, profesora nueva y rutina nueva piden tiempo: el primer día casi nunca es representativo, ni cuando va mal ni cuando va muy bien."),
            ("la segunda semana no quiere volver. ¿Qué hago?",
             "No decidas todavía: habla con la profesora, que ve cómo está tu hijo dentro de la sala. A menudo es cosa del grupo (nivel) o del estilo, y ambas cosas se cambian fácilmente a principio de curso."),
            ("¿podemos cambiar de grupo o de estilo a mitad de curso?",
             "Sí, y a principio de curso todavía más fácilmente: los cambios se hacen en un par de días hablando con recepción. La cuota no cambia si el número de actividades es el mismo."),
            ("¿y si definitivamente no le gusta la danza?",
             "No pasa nada: mejor descubrirlo habiéndolo probado de verdad. Puede darse de baja sin penalización, y la puerta queda abierta para volver a intentarlo más adelante — pasa más a menudo de lo que crees."),
        ],
    },
    {
        "slug": "com-triar-escola-dansa-barcelona",
        "slug_es": "como-elegir-escuela-danza-barcelona",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-09-20",
        "data_ca": "20 de setembre de 2026",
        "data_es": "20 de septiembre de 2026",
        "minuts": 6,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-triar-escola.jpg",
        "img": "blog-triar-escola.jpg",
        "img_alt": "Unes sabatilles de ballet rosades amb les cintes descordades, damunt del panot de flor característic de les voreres de Barcelona",
        "img_alt_es": "Unas zapatillas de ballet rosas con las cintas sueltas, sobre el panot de flor característico de las aceras de Barcelona",
        "related_pagines": ["dansa-infantil", "dansa-adults", "horaris", "preus"],
        "related_posts": ["classe-de-prova-gratuita", "a-quina-edat-comencar-dansa", "examens-rad-ballet"],

        "title": "com triar escola de dansa a Barcelona: preguntes clau · escola de dansa cristina colomé",
        "desc": "Les preguntes que val la pena fer quan visites una escola de dansa a Barcelona: qui entrarà a la sala, quants alumnes hi ha dins, com és el terra, què passa durant el curs i què hi ha darrere del preu. Amb les nostres respostes, perquè les comparis.",
        "h1": "com triar escola de dansa a Barcelona: les preguntes que cal fer",
        "excerpt": "Qui entrarà a la sala, quants alumnes hi ha dins, com és el terra i què hi ha darrere del preu. Les preguntes que val la pena fer abans d'apuntar-hi ningú, i les nostres respostes.",
        "intro": "Totes les escoles diem el mateix al web: professorat titulat, ambient familiar, tots els nivells. Com que això no ajuda a decidir, aquí tens el que sí que ajuda: què mirar i què preguntar quan hi entris.",
        "cos": """
<p>A Barcelona hi ha desenes d'escoles de dansa i, al web, totes ens assemblem molt. Les frases fetes no ajuden ningú a triar. El que ajuda és entrar a la sala, mirar i preguntar — i saber què cal preguntar. Aquesta és la llista que faríem servir nosaltres si haguéssim de buscar escola per a un fill, ordenada de més a menys important. Al final hi trobaràs les nostres respostes, perquè les comparis amb les de qualsevol altra escola que visitis, la nostra inclosa.</p>

<h2>qui entrarà a la sala</h2>
<p>És el que més pesa, i el que menys es pregunta. Una escola són les seves professores: la resta és decoració. Val la pena saber <strong>qui farà classe al teu fill, quina formació té i quants anys fa que ensenya</strong>, no només qui dirigeix l'escola.</p>
<p>I una pregunta que gairebé ningú fa: <strong>serà la mateixa persona tot el curs?</strong> Els canvis constants de professor són el que més desorienta els nens petits, perquè cada professora té el seu llenguatge i la seva manera de corregir. Pregunta també qui la substitueix els dies que falta.</p>

<h2>quants alumnes hi ha dins</h2>
<p>La ràtio determina si el teu fill rebrà correccions amb nom i cognoms o si es passarà l'any imitant el que fa el del davant. No hi ha un número màgic — depèn de l'edat i de la disciplina —, però sí que hi ha una manera de comprovar-ho: <strong>mira si la professora corregeix un per un</strong>. Si en una classe sencera no toca l'esquena de ningú ni diu cap nom, hi ha massa gent a la sala.</p>
<p>Pregunta sempre el màxim d'alumnes per grup i què passa quan un grup s'omple: si n'obren un altre o si hi van encabint gent. Una escola que no sap dir-te aquest número ja t'està donant una resposta.</p>

<h2>la sala i, sobretot, el terra</h2>
<p>El terra és salut, no estètica. Ballar hores sobre ceràmica o formigó pintat passa factura als genolls i als turmells; el que es busca és <strong>fusta o linòleum sobre una estructura que amorteixi</strong>. Demana veure les sales, no fotos: comprova que hi hagi mirall i barra de debò, que es ventilin i que hi càpiga un desplaçament sencer sense xocar amb la paret.</p>
<p>Mentre hi ets, mira dues coses més: on esperen les famílies i com són els vestidors. Diuen molt de com s'hi viu cada tarda.</p>

<h2>què passarà durant el curs</h2>
<p>Un curs de dansa no són només les classes setmanals. Pregunta què hi ha al calendari i, sobretot, què implica per a vosaltres:</p>
<ul>
<li><strong>Festival o mostra de fi de curs</strong> — quan és, quants assajos extres demana i si té cost afegit.</li>
<li><strong>Vestuari</strong> — qui el compra, quant costa i si serveix per a més d'un any.</li>
<li><strong>Exàmens oficials</strong> — si l'escola prepara exàmens (els de la Royal Academy of Dance són els més habituals en clàssic), si són voluntaris i què costen.</li>
<li><strong>Comunicació</strong> — com us avisaran si un dia no hi ha classe, i si podreu parlar amb la professora quan calgui.</li>
</ul>

<h2>què hi ha darrere del preu</h2>
<p>El preu del web és el començament, no el final. Les preguntes que eviten sorpreses al gener són aquestes: quant costa cada activitat al mes i què passa si en fa dues o tres; si hi ha matrícula i quan es cobra; si cal comprometre's tot el curs o es pot plegar; i què més es paga al llarg de l'any. <strong>Una escola que publica els preus al web t'estalvia la conversa incòmoda</strong>, i sol ser bon senyal.</p>

<h2>si l'horari us encaixa de debò</h2>
<p>Aquí és on moltes matrícules s'espatllen al novembre. Compta el temps real des que surt de l'escola fins que entra a la sala, amb el berenar pel mig. Mira si hi ha més d'un grup de la mateixa disciplina per si un dia heu de canviar de dia, i pregunta si es pot canviar de grup a mig curs quan l'horari escolar es capgira.</p>

<h2>com et tracten abans de ser client</h2>
<p>L'últim filtre és el més fiable de tots: <strong>com et responen quan encara no ets ningú</strong>. Si et deixen provar una classe sense compromís, si contesten el WhatsApp el mateix dia, si et deixen entrar a veure la sala en lloc d'enviar-te un fullet. El tracte d'abans acostuma a ser el tracte de després.</p>

<h2>les nostres respostes</h2>
<p>Per no predicar en va, les nostres, curtes i comprovables:</p>
<ul>
<li><strong>Qui fa classe</strong> — la Cristina Colomé i el seu equip de professores. Fa més de 25 anys que l'escola és al mateix lloc de Sant Gervasi, al carrer de Craywinckel, 25.</li>
<li><strong>Què s'hi fa</strong> — dotze disciplines i més de 50 classes cada setmana, des dels 3 anys fins als adults, repartides en tres sales.</li>
<li><strong>Quan</strong> — tardes de dilluns a divendres, i barre al matí dilluns i dimecres. La graella sencera és a <a href="/horaris/">horaris</a>.</li>
<li><strong>Quant</strong> — ⟦m45.1⟧ € al mes una activitat de 45 minuts i ⟦m60.1⟧ € una d'1 hora (la tarifa la marca la durada de la classe); com més activitats, més econòmica surt cadascuna, i pagant per trimestres encara s'estalvia. Matrícula de ⟦renovacio⟧ € en renovar i ⟦nova⟧ € en una alta nova. Tot publicat a <a href="/preus/">preus</a>.</li>
<li><strong>Sense compromís</strong> — la <a href="/blog/classe-de-prova-gratuita/">classe de prova és gratuïta</a>, no hi ha permanència i es pot canviar de grup o d'estil parlant amb recepció.</li>
<li><strong>Durant el curs</strong> — festival de fi de curs per a qui vulgui pujar a l'escenari i preparació dels <a href="/blog/examens-rad-ballet/">exàmens de la Royal Academy of Dance</a> per a qui s'hi vulgui presentar.</li>
<li><strong>Ràtios i sales</strong> — te les diem quan ens ho preguntes, i a la classe de prova les veus amb els teus ulls. És la manera honesta de respondre-ho.</li>
</ul>

<p>Un consell per acabar: visita dues o tres escoles i prova-hi una classe. El que us quedarà no serà el fullet ni el web, sinó la cara amb què surt de la sala. Si ja hi vol tornar, has trobat l'escola. I si vols començar per nosaltres, mira què fem per als <a href="/dansa-infantil/">infants</a> o per als <a href="/dansa-adults/">adults</a> i vine a provar un dia.</p>
""",
        "faqs": [
            ("quantes escoles de dansa val la pena visitar abans de decidir?",
             "Amb dues o tres n'hi ha prou. Més enllà d'això es barregen i es decideix pitjor. El que sí que val la pena és provar-hi una classe: es nota molt més dins la sala que al taulell."),
            ("com sé si la professora està titulada?",
             "Pregunta-ho directament: formació, anys ensenyant i si serà ella tot el curs. Una escola que respon de seguida t'està dient molt, i una que defuig la pregunta, també."),
            ("quants alumnes per classe són massa?",
             "Depèn de l'edat i de la disciplina, però la prova és senzilla: si durant una classe sencera la professora no corregeix ningú pel seu nom, hi ha massa gent a la sala."),
            ("cal comprometre's per tot el curs?",
             "Varia molt d'una escola a l'altra i convé preguntar-ho abans d'apuntar-s'hi. A la nostra no hi ha permanència: es pot donar de baixa sense penalització i es pot canviar de grup o d'estil durant el curs."),
        ],

        "title_es": "cómo elegir escuela de danza en Barcelona: preguntas clave · escola de dansa cristina colomé",
        "desc_es": "Las preguntas que vale la pena hacer cuando visitas una escuela de danza en Barcelona: quién entrará en la sala, cuántos alumnos hay dentro, cómo es el suelo, qué pasa durante el curso y qué hay detrás del precio. Con nuestras respuestas, para que las compares.",
        "h1_es": "cómo elegir escuela de danza en Barcelona: las preguntas que hay que hacer",
        "excerpt_es": "Quién entrará en la sala, cuántos alumnos hay dentro, cómo es el suelo y qué hay detrás del precio. Las preguntas que vale la pena hacer antes de apuntar a nadie, y nuestras respuestas.",
        "intro_es": "Todas las escuelas decimos lo mismo en la web: profesorado titulado, ambiente familiar, todos los niveles. Como eso no ayuda a decidir, aquí tienes lo que sí ayuda: qué mirar y qué preguntar cuando entres.",
        "cos_es": """
<p>En Barcelona hay decenas de escuelas de danza y, en la web, todas nos parecemos mucho. Las frases hechas no ayudan a nadie a elegir. Lo que ayuda es entrar en la sala, mirar y preguntar — y saber qué hay que preguntar. Esta es la lista que usaríamos nosotros si tuviéramos que buscar escuela para un hijo, ordenada de más a menos importante. Al final encontrarás nuestras respuestas, para que las compares con las de cualquier otra escuela que visites, la nuestra incluida.</p>

<h2>quién entrará en la sala</h2>
<p>Es lo que más pesa y lo que menos se pregunta. Una escuela son sus profesoras: lo demás es decoración. Vale la pena saber <strong>quién dará clase a tu hijo, qué formación tiene y cuántos años lleva enseñando</strong>, no solo quién dirige la escuela.</p>
<p>Y una pregunta que casi nadie hace: <strong>¿será la misma persona todo el curso?</strong> Los cambios constantes de profesor son lo que más desorienta a los niños pequeños, porque cada profesora tiene su lenguaje y su manera de corregir. Pregunta también quién la sustituye los días que falta.</p>

<h2>cuántos alumnos hay dentro</h2>
<p>La ratio determina si tu hijo recibirá correcciones con nombre y apellidos o si se pasará el año imitando al de delante. No hay un número mágico — depende de la edad y de la disciplina —, pero sí hay una manera de comprobarlo: <strong>mira si la profesora corrige uno por uno</strong>. Si en una clase entera no toca la espalda de nadie ni dice ningún nombre, hay demasiada gente en la sala.</p>
<p>Pregunta siempre el máximo de alumnos por grupo y qué pasa cuando un grupo se llena: si abren otro o si van encajando gente. Una escuela que no sabe decirte ese número ya te está dando una respuesta.</p>

<h2>la sala y, sobre todo, el suelo</h2>
<p>El suelo es salud, no estética. Bailar horas sobre cerámica u hormigón pintado pasa factura a rodillas y tobillos; lo que se busca es <strong>madera o linóleo sobre una estructura que amortigüe</strong>. Pide ver las salas, no fotos: comprueba que haya espejo y barra de verdad, que se ventilen y que quepa un desplazamiento entero sin chocar con la pared.</p>
<p>Ya que estás, mira dos cosas más: dónde esperan las familias y cómo son los vestuarios. Dicen mucho de cómo se vive allí cada tarde.</p>

<h2>qué pasará durante el curso</h2>
<p>Un curso de danza no son solo las clases semanales. Pregunta qué hay en el calendario y, sobre todo, qué implica para vosotros:</p>
<ul>
<li><strong>Festival o muestra de fin de curso</strong> — cuándo es, cuántos ensayos extra pide y si tiene coste añadido.</li>
<li><strong>Vestuario</strong> — quién lo compra, cuánto cuesta y si sirve para más de un año.</li>
<li><strong>Exámenes oficiales</strong> — si la escuela prepara exámenes (los de la Royal Academy of Dance son los más habituales en clásico), si son voluntarios y qué cuestan.</li>
<li><strong>Comunicación</strong> — cómo os avisarán si un día no hay clase, y si podréis hablar con la profesora cuando haga falta.</li>
</ul>

<h2>qué hay detrás del precio</h2>
<p>El precio de la web es el principio, no el final. Las preguntas que evitan sorpresas en enero son estas: cuánto cuesta cada actividad al mes y qué pasa si hace dos o tres; si hay matrícula y cuándo se cobra; si hay que comprometerse todo el curso o se puede dejar; y qué más se paga a lo largo del año. <strong>Una escuela que publica los precios en la web te ahorra la conversación incómoda</strong>, y suele ser buena señal.</p>

<h2>si el horario os encaja de verdad</h2>
<p>Aquí es donde muchas matrículas se estropean en noviembre. Cuenta el tiempo real desde que sale del colegio hasta que entra en la sala, con la merienda por medio. Mira si hay más de un grupo de la misma disciplina por si un día tenéis que cambiar de día, y pregunta si se puede cambiar de grupo a mitad de curso cuando el horario escolar se tuerce.</p>

<h2>cómo te tratan antes de ser cliente</h2>
<p>El último filtro es el más fiable de todos: <strong>cómo te responden cuando todavía no eres nadie</strong>. Si te dejan probar una clase sin compromiso, si contestan el WhatsApp el mismo día, si te dejan entrar a ver la sala en lugar de mandarte un folleto. El trato de antes suele ser el trato de después.</p>

<h2>nuestras respuestas</h2>
<p>Para no predicar en vano, las nuestras, cortas y comprobables:</p>
<ul>
<li><strong>Quién da clase</strong> — Cristina Colomé y su equipo de profesoras. Hace más de 25 años que la escuela está en el mismo sitio de Sant Gervasi, en la calle de Craywinckel, 25.</li>
<li><strong>Qué se hace</strong> — doce disciplinas y más de 50 clases cada semana, desde los 3 años hasta adultos, repartidas en tres salas.</li>
<li><strong>Cuándo</strong> — tardes de lunes a viernes, y barre por la mañana lunes y miércoles. El horario completo está en <a href="/es/horarios/">horarios</a>.</li>
<li><strong>Cuánto</strong> — ⟦m45.1⟧ € al mes una actividad de 45 minutos y ⟦m60.1⟧ € una de 1 hora (la tarifa la marca la duración de la clase); cuantas más actividades, más económica sale cada una, y pagando por trimestres aún se ahorra. Matrícula de ⟦renovacio⟧ € al renovar y ⟦nova⟧ € en un alta nueva. Todo publicado en <a href="/es/precios/">precios</a>.</li>
<li><strong>Sin compromiso</strong> — la <a href="/es/blog/clase-de-prueba-gratuita/">clase de prueba es gratuita</a>, no hay permanencia y se puede cambiar de grupo o de estilo hablando con recepción.</li>
<li><strong>Durante el curso</strong> — festival de fin de curso para quien quiera subir al escenario y preparación de los <a href="/es/blog/examenes-rad-ballet/">exámenes de la Royal Academy of Dance</a> para quien quiera presentarse.</li>
<li><strong>Ratios y salas</strong> — te las decimos cuando nos lo preguntas, y en la clase de prueba las ves con tus propios ojos. Es la manera honesta de responderlo.</li>
</ul>

<p>Un consejo para acabar: visita dos o tres escuelas y prueba una clase en cada una. Lo que os quedará no será el folleto ni la web, sino la cara con la que sale de la sala. Si ya quiere volver, has encontrado la escuela. Y si quieres empezar por nosotros, mira qué hacemos para los <a href="/es/danza-infantil/">niños</a> o para los <a href="/es/danza-adultos/">adultos</a> y ven a probar un día.</p>
""",
        "faqs_es": [
            ("¿cuántas escuelas de danza vale la pena visitar antes de decidir?",
             "Con dos o tres basta. Más allá de eso se mezclan y se decide peor. Lo que sí vale la pena es probar una clase: se nota mucho más dentro de la sala que en el mostrador."),
            ("¿cómo sé si la profesora está titulada?",
             "Pregúntalo directamente: formación, años enseñando y si será ella todo el curso. Una escuela que responde enseguida te está diciendo mucho, y una que esquiva la pregunta, también."),
            ("¿cuántos alumnos por clase son demasiados?",
             "Depende de la edad y de la disciplina, pero la prueba es sencilla: si durante una clase entera la profesora no corrige a nadie por su nombre, hay demasiada gente en la sala."),
            ("¿hay que comprometerse para todo el curso?",
             "Varía mucho de una escuela a otra y conviene preguntarlo antes de apuntarse. En la nuestra no hay permanencia: se puede dar de baja sin penalización y cambiar de grupo o de estilo durante el curso."),
        ],
    },
    {
        "slug": "apuntar-se-amb-el-curs-comencat",
        "slug_es": "apuntarse-con-el-curso-empezado",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-09-27",
        "data_ca": "27 de setembre de 2026",
        "data_es": "27 de septiembre de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-encara-hi-ets-a-temps-2.jpg",
        "img": "blog-encara-hi-ets-a-temps-2.jpg",
        "img_alt": "Un grup d'alumnes d'esquena, a mig moviment amb una cama enrere i els braços oberts, davant del mirall i la barra d'una sala de dansa",
        "img_alt_es": "Un grupo de alumnas de espaldas, a medio movimiento con una pierna atrás y los brazos abiertos, ante el espejo y la barra de una sala de danza",
        "related_pagines": ["horaris", "preus", "dansa-infantil", "dansa-adults"],
        "related_posts": ["classe-de-prova-gratuita", "primeres-setmanes-de-curs", "comencar-dansa-adults"],

        "title": "encara hi ets a temps: apuntar-se amb el curs començat · escola de dansa cristina colomé",
        "desc": "El curs va començar al setembre, però l'octubre segueix sent un bon moment per començar a ballar: els grups encara s'estan fent, la classe de prova és gratuïta i del primer mes només es paguen els dies que queden.",
        "h1": "encara hi ets a temps: apuntar-se a dansa amb el curs començat",
        "excerpt": "El setembre s'ha escapat i encara no l'has apuntat? No passa res: a l'octubre els grups encara s'estan fent, la prova és gratuïta i del primer mes només es paguen els dies que queden.",
        "intro": "Cada octubre hi ha famílies que truquen demanant perdó per arribar tard. No cal: començar ara no té cap penalització, i t'expliquem per què.",
        "cos": """
<p>El setembre passa volant. Entre la tornada a l'escola, els llibres, les altres extraescolars i posar la casa en marxa, hi ha una decisió que sempre queda per a la setmana que ve. I quan arriba l'octubre, moltes famílies donen per fet que ja fan tard i s'esperen al curs vinent. <strong>No cal esperar a res.</strong> A la nostra escola es pot començar durant tot l'any, i l'octubre és, de fet, un dels millors moments.</p>

<h2>per què l'octubre encara és bon moment</h2>
<p>Les primeres setmanes de curs són de posar-se en marxa: conèixer el grup, recordar el que es va aprendre, tornar a agafar el ritme. Hi ha alumnes que canvien de dia, altres que proven una disciplina diferent i algun que s'hi afegeix. Dit d'una altra manera: <strong>els grups encara s'estan fent</strong>, i entrar-hi ara és entrar amb tothom, no interrompre res.</p>
<p>A més, a la <a href="/blog/primeres-setmanes-de-curs/">primera classe tothom és nou d'alguna manera</a>: el nen que ve de l'any passat també està reconeixent la professora i els companys.</p>

<h2>«i la coreografia? ja la sabran tots»</h2>
<p>És el dubte més repetit i té resposta fàcil: <strong>al setembre i l'octubre no es munta coreografia</strong>. Es treballa tècnica, col·locació, ritme i condició física, que és la base sobre la qual després es construeix tot. El muntatge del festival arriba molt més endavant, i per llavors qui ha entrat a l'octubre ja fa mesos que hi és.</p>

<h2>com és entrar a mig curs, pas a pas</h2>
<ul>
<li><strong>Una classe de prova, gratuïta i sense compromís.</strong> Ve, la fa sencera i decidiu després. <a href="/blog/classe-de-prova-gratuita/">Aquí expliquem com va</a>.</li>
<li><strong>La plaça, al grup que encaixi.</strong> Mirem edat, nivell i horari. Si el grup que voleu està ple, us proposem el germà més proper dins del mateix estil.</li>
<li><strong>Del primer mes només es paguen els dies que queden.</strong> Si entra a mitjan octubre, la quota d'aquell mes es calcula proporcionalment: ningú paga un mes sencer per mitja classe.</li>
<li><strong>A partir d'aquí, com tothom.</strong> Mateixa quota, mateix grup, mateix festival. Els preus són els de sempre i els tens tots a <a href="/preus/">preus</a>.</li>
</ul>

<h2>i si qui dubta ets tu, i no un nen?</h2>
<p>Amb els adults passa igual, però amb una excusa afegida: la sensació que «ja seria l'única que no en sap». No és cert, i menys en els grups d'iniciació, on gairebé tothom comença de zero. Hi ha classes al vespre i també <strong>barre els matins de dilluns i dimecres</strong>, que és entrenament pur i no demana haver ballat mai. Ho expliquem a <a href="/dansa-adults/">dansa per a adults</a> i a <a href="/blog/comencar-dansa-adults/">mai no és tard: començar a ballar d'adult</a>.</p>

<h2>l'única cosa que sí que corre</h2>
<p>Les places. Hi ha grups —sobretot els infantils de primera hora de la tarda— que s'omplen aviat, i quan passa només podem oferir un altre dia o un altre estil. Si tens clar quin dia us aniria bé, val més preguntar-ho aviat que al desembre.</p>
<p>Mira la <a href="/horaris/">graella d'horaris</a>, tria el dia que us encaixi i escriu-nos. Provar-ho no costa res, i el pitjor que pot passar és que descobriu que aquell dia no us va bé.</p>
""",
        "faqs": [
            ("es pot començar al novembre o al gener?",
             "Sí. A l'escola s'hi pot entrar durant tot el curs, mentre quedin places al grup. Com abans es comenci, més fàcil és agafar el ritme del grup, però no hi ha cap porta tancada al calendari."),
            ("haurem de pagar el mes sencer si comença a mitjan mes?",
             "No: la quota del primer mes es calcula pels dies que queden. A partir del mes següent, la quota normal segons el nombre d'activitats setmanals. La matrícula d'alta nova sí que es paga sencera, al taulell."),
            ("podrà sortir al festival de fi de curs?",
             "Normalment sí, i començant a l'octubre hi ha temps de sobres: el muntatge comença molt més tard. A la classe de prova o a recepció t'ho confirmen segons el grup."),
            ("i si prova i no li agrada?",
             "No passa res. La classe de prova és gratuïta i sense compromís, i tampoc hi ha permanència: es pot canviar de grup, d'estil o donar-se de baixa sense penalització."),
        ],

        "title_es": "aún estás a tiempo: apuntarse a danza con el curso empezado · escola de dansa cristina colomé",
        "desc_es": "El curso empezó en septiembre, pero octubre sigue siendo un buen momento para empezar a bailar: los grupos aún se están formando, la clase de prueba es gratuita y del primer mes solo se pagan los días que quedan.",
        "h1_es": "aún estás a tiempo: apuntarse a danza con el curso empezado",
        "excerpt_es": "¿Septiembre se ha escapado y todavía no lo has apuntado? No pasa nada: en octubre los grupos aún se están formando, la prueba es gratuita y del primer mes solo se pagan los días que quedan.",
        "intro_es": "Cada octubre hay familias que llaman pidiendo perdón por llegar tarde. No hace falta: empezar ahora no tiene ninguna penalización, y te contamos por qué.",
        "cos_es": """
<p>Septiembre pasa volando. Entre la vuelta al cole, los libros, las otras extraescolares y poner la casa en marcha, siempre hay una decisión que queda para la semana que viene. Y cuando llega octubre, muchas familias dan por hecho que ya llegan tarde y esperan al curso siguiente. <strong>No hace falta esperar a nada.</strong> En nuestra escuela se puede empezar durante todo el año, y octubre es, de hecho, uno de los mejores momentos.</p>

<h2>por qué octubre sigue siendo buen momento</h2>
<p>Las primeras semanas de curso son de ponerse en marcha: conocer al grupo, recordar lo aprendido, recuperar el ritmo. Hay alumnos que cambian de día, otros que prueban una disciplina distinta y alguno que se suma. Dicho de otro modo: <strong>los grupos todavía se están formando</strong>, y entrar ahora es entrar con todos, no interrumpir nada.</p>
<p>Además, en la <a href="/es/blog/primeras-semanas-de-curso/">primera clase todo el mundo es nuevo de alguna manera</a>: el niño que viene del año pasado también está reconociendo a la profesora y a los compañeros.</p>

<h2>«¿y la coreografía? ya se la sabrán todos»</h2>
<p>Es la duda más repetida y tiene respuesta fácil: <strong>en septiembre y octubre no se monta coreografía</strong>. Se trabaja técnica, colocación, ritmo y condición física, que es la base sobre la que después se construye todo. El montaje del festival llega mucho más adelante, y para entonces quien ha entrado en octubre lleva meses en la sala.</p>

<h2>cómo es entrar a mitad de curso, paso a paso</h2>
<ul>
<li><strong>Una clase de prueba, gratuita y sin compromiso.</strong> Viene, la hace entera y decidís después. <a href="/es/blog/clase-de-prueba-gratuita/">Aquí explicamos cómo va</a>.</li>
<li><strong>La plaza, en el grupo que encaje.</strong> Miramos edad, nivel y horario. Si el grupo que queréis está lleno, os proponemos el más cercano dentro del mismo estilo.</li>
<li><strong>Del primer mes solo se pagan los días que quedan.</strong> Si entra a mediados de octubre, la cuota de ese mes se calcula proporcionalmente: nadie paga un mes entero por media clase.</li>
<li><strong>A partir de ahí, como todos.</strong> Misma cuota, mismo grupo, mismo festival. Los precios son los de siempre y los tienes en <a href="/es/precios/">precios</a>.</li>
</ul>

<h2>¿y si quien duda eres tú, y no un niño?</h2>
<p>Con los adultos pasa igual, pero con una excusa añadida: la sensación de que «sería la única que no sabe». No es cierto, y menos en los grupos de iniciación, donde casi todo el mundo empieza de cero. Hay clases por la tarde-noche y también <strong>barre las mañanas de lunes y miércoles</strong>, que es entrenamiento puro y no pide haber bailado nunca. Lo contamos en <a href="/es/danza-adultos/">danza para adultos</a> y en <a href="/es/blog/empezar-danza-adultos/">nunca es tarde: empezar a bailar de adulto</a>.</p>

<h2>lo único que sí corre</h2>
<p>Las plazas. Hay grupos —sobre todo los infantiles de primera hora de la tarde— que se llenan pronto, y cuando ocurre solo podemos ofrecer otro día u otro estilo. Si tenéis claro qué día os iría bien, mejor preguntarlo pronto que en diciembre.</p>
<p>Mira el <a href="/es/horarios/">horario completo</a>, elige el día que os encaje y escríbenos. Probarlo no cuesta nada, y lo peor que puede pasar es que descubráis que ese día no os va bien.</p>
""",
        "faqs_es": [
            ("¿se puede empezar en noviembre o en enero?",
             "Sí. En la escuela se puede entrar durante todo el curso, mientras queden plazas en el grupo. Cuanto antes se empiece, más fácil es coger el ritmo del grupo, pero no hay ninguna puerta cerrada en el calendario."),
            ("¿habrá que pagar el mes entero si empieza a mitad de mes?",
             "No: la cuota del primer mes se calcula por los días que quedan. A partir del mes siguiente, la cuota normal según el número de actividades semanales. La matrícula de alta nueva sí se paga entera, en el mostrador."),
            ("¿podrá salir en el festival de fin de curso?",
             "Normalmente sí, y empezando en octubre hay tiempo de sobra: el montaje empieza mucho más tarde. En la clase de prueba o en recepción te lo confirman según el grupo."),
            ("¿y si prueba y no le gusta?",
             "No pasa nada. La clase de prueba es gratuita y sin compromiso, y tampoco hay permanencia: se puede cambiar de grupo, de estilo o darse de baja sin penalización."),
        ],
    },
    {
        "slug": "claque-adults-primera-classe",
        "slug_es": "claque-adultos-primera-clase",
        "categoria": "adults",
        "categoria_es": "adultos",
        "data": "2026-09-29",
        "data_ca": "29 de setembre de 2026",
        "data_es": "29 de septiembre de 2026",
        "minuts": 5,
        "nom_wa": "claqué",
        "nom_wa_es": "claqué",
        "og": "blog-claque-adults-2.jpg",
        "img": "blog-claque-adults-2.jpg",
        "img_alt": "Primer pla de dues sabates de claqué negres sobre el parquet d'una sala de dansa: una aixecada que ensenya les plaques metàl·liques de la punta i el taló, i l'altra recolzada a terra",
        "img_alt_es": "Primer plano de dos zapatos de claqué negros sobre el parquet de una sala de danza: uno levantado que muestra las placas metálicas de la punta y el tacón, y el otro apoyado en el suelo",
        "related_pagines": ["claque", "dansa-adults", "horaris", "preus"],
        "related_posts": ["claque-el-ball-que-sona", "comencar-dansa-adults", "classe-de-prova-gratuita"],

        "title": "claqué per a adults: què cal saber abans de la 1a classe · escola de dansa cristina colomé",
        "desc": "Vols començar claqué d'adult? Si cal tenir oïda, quines sabates calen i quan comprar-les, com és una classe i quant es triga a sonar bé. Classe de prova gratuïta a Sant Gervasi.",
        "h1": "claqué d'adult: el que cal saber abans de la primera classe",
        "excerpt": "Si cal tenir oïda, quines sabates calen i quan comprar-les, com és una classe i quant es triga a sonar bé: els dubtes de qui vol començar claqué d'adult.",
        "intro": "Et fa gràcia el claqué des de fa anys, però sempre hi ha alguna cosa que et frena: l'oïda, les sabates, l'edat, fer el ridícul. Aquí tens les respostes, abans de posar-te les plaques.",
        "cos": """
<p>El <a href="/claque/">claqué</a> és de les disciplines que més adults ens pregunten i que menys s'atreveixen a provar. Tothom en té una imatge (Fred Astaire, un musical, una escena de pel·lícula) i gairebé tothom té la mateixa sospita: «això no és per a mi». En aquest post responem els dubtes que ens arriben abans de la primera classe. Si vols saber què és el claqué i d'on ve, ho expliquem a <a href="/blog/claque-el-ball-que-sona/">el claqué: el ball que també és música</a>.</p>

<h2>«no tinc oïda»: no cal tenir-ne per començar</h2>
<p>És el dubte número u, i el que menys hauria de frenar-te. El ritme no és un do que es té o no es té: <strong>s'entrena</strong>, i el claqué és precisament una de les millors maneres d'entrenar-lo. Les primeres classes es treballen sons senzills, a poc a poc i comptant en veu alta. Com que el que fas amb els peus <em>se sent</em>, tu mateix t'adones de seguida de quan vas a temps i quan no, i aquesta és la millor escola que hi ha.</p>

<h2>les sabates: no les compris abans de provar</h2>
<p>Per a la <a href="/blog/classe-de-prova-gratuita/">classe de prova</a> no calen sabates de claqué: n'hi ha prou amb unes sabates de <strong>sola dura</strong> (de pell o de vestir, que no siguin esportives de goma). Així pots decidir si t'agrada sense gastar-te res.</p>
<p>Si t'hi quedes, llavors sí que convé comprar-ne unes, i aquí tens tres consells:</p>
<ul>
<li><strong>Espera't a la primera o segona setmana.</strong> Pregunta'ns abans: t'orientem sobre quin model et va millor segons el teu peu i el teu nivell.</li>
<li><strong>Per començar, no calen les més cares.</strong> Unes sabates d'iniciació ben ajustades i amb les plaques ben cargolades fan la feina de sobres durant molt de temps.</li>
<li><strong>Que ajustin bé.</strong> Una sabata de claqué ha d'anar ferma, sense ballar-te dins el peu: si llisca, perds el control del so.</li>
</ul>

<h2>com és una classe per dins</h2>
<p>Una classe de claqué té una estructura que dona molta seguretat a qui comença:</p>
<ul>
<li><strong>Escalfament</strong> de turmells, genolls i malucs, que són les articulacions que més treballen.</li>
<li><strong>Els sons bàsics</strong>: punta, taló, els famosos <em>shuffle</em> i <em>flap</em>. Són com l'abecedari: pocs moviments que després es combinen de mil maneres.</li>
<li><strong>Combinacions</strong> cada vegada més llargues, primer a poc a poc i després a la velocitat de la música.</li>
<li><strong>Una frase amb música</strong> per acabar, que és el moment en què tot el grup sona alhora i entens per què enganxa.</li>
</ul>
<p><strong>Al grup d'adults s'hi pot entrar sense haver fet mai claqué.</strong> Explica'ns-ho abans de venir perquè la professora sàpiga que comences, i la classe de prova serveix per comprovar que hi estàs a gust.</p>

<h2>quant es triga a sonar bé?</h2>
<p>Siguem sincers: les primeres setmanes sonen més a soroll que a música. És normal i li passa a tothom. El cos ha d'aprendre a deixar anar el turmell i a fer sons nets i separats, i això demana repetició. La bona notícia és que el progrés <strong>s'escolta</strong>: un dia t'adones que aquella combinació que et semblava impossible surt sola, i aquest moment és molt satisfactori.</p>
<p>No cal practicar a casa per avançar, però si et ve de gust repassar, n'hi ha prou amb uns minuts sobre una superfície dura que no faci mal a ningú (i avisa els veïns de sota).</p>

<h2>per què enganxa tant d'adult</h2>
<ul>
<li><strong>Exercita el cap tant com les cames.</strong> Memoritzar seqüències, comptar i coordinar peus i música alhora és un entrenament mental de primera.</li>
<li><strong>No cal ser flexible ni haver ballat mai.</strong> El claqué no demana spagats ni salts: demana ritme, i el ritme s'aprèn.</li>
<li><strong>És social.</strong> Quan el grup sona junt, es crea una complicitat especial. I riure's dels propis errors forma part de la classe.</li>
<li><strong>Desconnecta de veritat.</strong> Durant una hora estàs tan pendent dels peus i de la música que no hi ha lloc per a res més.</li>
</ul>

<h2>on i quan</h2>
<p>A l'escola tenim grups de claqué d'adults <strong>els dimarts i els dijous a les 18.45</strong>. Els tens tots a la <a href="/horaris/">graella d'horaris</a>, i les quotes, a <a href="/preus/">preus</a>. Si també et fan gràcia altres estils, fes una ullada a totes les opcions de <a href="/dansa-adults/">dansa per a adults</a>.</p>
<p>La primera classe és gratuïta: vine amb sabates de sola dura i ganes de fer soroll.</p>
""",
        "faqs": [
            ("cal tenir oïda musical per fer claqué?",
             "No. El ritme s'entrena, i el claqué és una de les millors maneres d'entrenar-lo: com que els peus sonen, tu mateix sents quan vas a temps. Les primeres classes es fan a poc a poc i comptant en veu alta."),
            ("quines sabates necessito per a la classe de prova?",
             "Unes sabates de sola dura, de pell o de vestir, no esportives. No cal comprar sabates de claqué fins que no decideixis quedar-t'hi, i abans de fer-ho t'orientem sobre quin model et va bé."),
            ("mai no he fet dansa: puc començar claqué d'adult?",
             "Sí. Al grup d'adults s'hi pot entrar de zero: el claqué no demana flexibilitat ni experiència prèvia en dansa. Explica'ns-ho abans de venir i la classe de prova serveix per comprovar que hi estàs a gust."),
            ("quins dies hi ha claqué per a adults?",
             "Els dimarts i els dijous a les 18.45. Tens tots els horaris a la graella de la web."),
        ],

        "title_es": "claqué para adultos: qué saber antes de la primera clase · escola de dansa cristina colomé",
        "desc_es": "¿Quieres empezar claqué de adulto? Si hace falta tener oído, qué zapatos necesitas y cuándo comprarlos, cómo es una clase y cuánto se tarda en sonar bien. Clase de prueba gratuita en Sant Gervasi.",
        "h1_es": "claqué de adulto: lo que hay que saber antes de la primera clase",
        "excerpt_es": "Si hace falta tener oído, qué zapatos necesitas y cuándo comprarlos, cómo es una clase y cuánto se tarda en sonar bien: las dudas de quien quiere empezar claqué de adulto.",
        "intro_es": "Hace años que el claqué te llama, pero siempre hay algo que te frena: el oído, los zapatos, la edad, hacer el ridículo. Aquí tienes las respuestas, antes de ponerte las placas.",
        "cos_es": """
<p>El <a href="/es/claque/">claqué</a> es de las disciplinas por las que más adultos nos preguntan y que menos se atreven a probar. Todo el mundo tiene una imagen (Fred Astaire, un musical, una escena de película) y casi todo el mundo tiene la misma sospecha: «esto no es para mí». En este post respondemos las dudas que nos llegan antes de la primera clase. Si quieres saber qué es el claqué y de dónde viene, lo contamos en <a href="/es/blog/claque-el-baile-que-suena/">el claqué: el baile que también es música</a>.</p>

<h2>«no tengo oído»: no hace falta para empezar</h2>
<p>Es la duda número uno, y la que menos debería frenarte. El ritmo no es un don que se tiene o no se tiene: <strong>se entrena</strong>, y el claqué es precisamente una de las mejores maneras de entrenarlo. Las primeras clases se trabajan sonidos sencillos, poco a poco y contando en voz alta. Como lo que haces con los pies <em>se oye</em>, tú mismo te das cuenta enseguida de cuándo vas a tiempo y cuándo no, y esa es la mejor escuela que hay.</p>

<h2>los zapatos: no los compres antes de probar</h2>
<p>Para la <a href="/es/blog/clase-de-prueba-gratuita/">clase de prueba</a> no hacen falta zapatos de claqué: basta con unos zapatos de <strong>suela dura</strong> (de piel o de vestir, que no sean deportivas de goma). Así puedes decidir si te gusta sin gastarte nada.</p>
<p>Si te quedas, entonces sí conviene comprar unos, y aquí tienes tres consejos:</p>
<ul>
<li><strong>Espera a la primera o segunda semana.</strong> Pregúntanos antes: te orientamos sobre qué modelo te va mejor según tu pie y tu nivel.</li>
<li><strong>Para empezar, no hacen falta los más caros.</strong> Unos zapatos de iniciación bien ajustados y con las placas bien atornilladas cumplen de sobra durante mucho tiempo.</li>
<li><strong>Que ajusten bien.</strong> Un zapato de claqué debe ir firme, sin bailarte dentro: si resbala, pierdes el control del sonido.</li>
</ul>

<h2>cómo es una clase por dentro</h2>
<p>Una clase de claqué tiene una estructura que da mucha seguridad a quien empieza:</p>
<ul>
<li><strong>Calentamiento</strong> de tobillos, rodillas y caderas, que son las articulaciones que más trabajan.</li>
<li><strong>Los sonidos básicos</strong>: punta, tacón, los famosos <em>shuffle</em> y <em>flap</em>. Son como el abecedario: pocos movimientos que luego se combinan de mil maneras.</li>
<li><strong>Combinaciones</strong> cada vez más largas, primero despacio y después a la velocidad de la música.</li>
<li><strong>Una frase con música</strong> para terminar, que es el momento en que todo el grupo suena a la vez y entiendes por qué engancha.</li>
</ul>
<p><strong>Al grupo de adultos se puede entrar sin haber hecho nunca claqué.</strong> Cuéntanoslo antes de venir para que la profesora sepa que empiezas, y la clase de prueba sirve para comprobar que estás a gusto.</p>

<h2>¿cuánto se tarda en sonar bien?</h2>
<p>Seamos sinceros: las primeras semanas suenan más a ruido que a música. Es normal y le pasa a todo el mundo. El cuerpo tiene que aprender a soltar el tobillo y a hacer sonidos limpios y separados, y eso pide repetición. La buena noticia es que el progreso <strong>se oye</strong>: un día te das cuenta de que aquella combinación que te parecía imposible sale sola, y ese momento es muy satisfactorio.</p>
<p>No hace falta practicar en casa para avanzar, pero si te apetece repasar, basta con unos minutos sobre una superficie dura que no moleste a nadie (y avisa a los vecinos de abajo).</p>

<h2>por qué engancha tanto de adulto</h2>
<ul>
<li><strong>Ejercita la cabeza tanto como las piernas.</strong> Memorizar secuencias, contar y coordinar pies y música a la vez es un entrenamiento mental de primera.</li>
<li><strong>No hace falta ser flexible ni haber bailado nunca.</strong> El claqué no pide spagats ni saltos: pide ritmo, y el ritmo se aprende.</li>
<li><strong>Es social.</strong> Cuando el grupo suena junto, se crea una complicidad especial. Y reírse de los propios errores forma parte de la clase.</li>
<li><strong>Desconecta de verdad.</strong> Durante una hora estás tan pendiente de los pies y de la música que no queda sitio para nada más.</li>
</ul>

<h2>dónde y cuándo</h2>
<p>En la escuela tenemos grupos de claqué de adultos <strong>los martes y los jueves a las 18.45</strong>. Los tienes todos en el <a href="/es/horarios/">horario completo</a>, y las cuotas, en <a href="/es/precios/">precios</a>. Si también te apetecen otros estilos, echa un vistazo a todas las opciones de <a href="/es/danza-adultos/">danza para adultos</a>.</p>
<p>La primera clase es gratuita: ven con zapatos de suela dura y ganas de hacer ruido.</p>
""",
        "faqs_es": [
            ("¿hace falta tener oído musical para hacer claqué?",
             "No. El ritmo se entrena, y el claqué es una de las mejores maneras de entrenarlo: como los pies suenan, tú mismo oyes cuándo vas a tiempo. Las primeras clases se hacen despacio y contando en voz alta."),
            ("¿qué zapatos necesito para la clase de prueba?",
             "Unos zapatos de suela dura, de piel o de vestir, no deportivas. No hace falta comprar zapatos de claqué hasta que decidas quedarte, y antes de hacerlo te orientamos sobre qué modelo te va bien."),
            ("nunca he hecho danza: ¿puedo empezar claqué de adulto?",
             "Sí. Al grupo de adultos se puede entrar desde cero: el claqué no pide flexibilidad ni experiencia previa en danza. Cuéntanoslo antes de venir y la clase de prueba sirve para comprobar que estás a gusto."),
            ("¿qué días hay claqué para adultos?",
             "Los martes y los jueves a las 18.45. Tienes todos los horarios en la web."),
        ],
    },
    {
        "slug": "dansa-i-estudis",
        "slug_es": "danza-y-estudios",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-10-04",
        "data_ca": "4 d'octubre de 2026",
        "data_es": "4 de octubre de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-dansa-estudis.jpg",
        "img": "blog-dansa-estudis.jpg",
        "img_alt": "Una motxilla d'institut oberta amb llibres i apunts, al costat d'unes sabatilles de dansa, sobre el banc d'una sala de dansa, amb la barra i el mirall al fons",
        "img_alt_es": "Una mochila de instituto abierta con libros y apuntes, junto a unas zapatillas de danza, sobre el banco de una sala de danza, con la barra y el espejo al fondo",
        "related_pagines": ["hip-hop", "k-pop-heels", "dansa-contemporania", "horaris"],
        "related_posts": ["hip-hop-nens-adolescents", "kpop-heels-joves", "dansa-i-timidesa"],

        "title": "dansa i estudis: com aguantar el ritme en època d'exàmens · escola de dansa cristina colomé",
        "desc": "Arriben els primers exàmens d'ESO i batxillerat i apareix la temptació de deixar la dansa. Per què sovint és mala idea i com organitzar-se perquè hi càpiga tot: consells per a famílies amb adolescents.",
        "h1": "dansa i estudis: com aguantar el ritme quan arriben els exàmens",
        "excerpt": "Arriben els primers exàmens i la dansa sembla el primer que sobra. Per què sovint és al revés, i com organitzar la setmana perquè hi càpiga tot.",
        "intro": "Cada octubre passa el mateix: arriben els primers exàmens de l'ESO o del batxillerat i, a casa, la dansa és el primer que es posa en dubte. Abans de deixar-la, val la pena pensar-ho dues vegades.",
        "cos": """
<p>A l'adolescència la setmana s'omple de cop: més deures, més exàmens, més extraescolars i més vida social. Quan arriben els primers controls del trimestre, la pregunta surt sola a moltes cases: «i si deixa la dansa fins que acabi el curs?». És una reacció comprensible, però sovint té l'efecte contrari al que busquem.</p>

<h2>la dansa no treu temps: en dona</h2>
<p>Sembla una contradicció, però no ho és. Una hora i mitja de classe és, per a molts adolescents, <strong>l'única estona de la setmana sense pantalles, sense notes i sense pressió</strong>. Moure's, concentrar-se en la música i en el cos i riure amb el grup ajuda a descarregar l'estrès acumulat, i això es nota després a l'hora de seure a estudiar.</p>
<p>A més, l'exercici físic regular ajuda a dormir millor i a mantenir l'atenció, dues coses que en època d'exàmens valen or. Qui treu la dansa per guanyar temps d'estudi sovint descobreix que aquell temps no es converteix en estudi, sinó en mòbil.</p>

<h2>el que s'aprèn a la sala serveix a l'aula</h2>
<p>La dansa entrena hàbits que es traslladen directament als estudis:</p>
<ul>
<li><strong>Memòria i seqüències.</strong> Aprendre una coreografia és memoritzar una sèrie de passos en ordre i recuperar-la sota pressió. És el mateix múscul que fa servir un examen.</li>
<li><strong>Constància.</strong> Un pas difícil no surt el primer dia, i a la sala s'aprèn que repetir funciona. Aquesta paciència és molt útil davant d'una assignatura que costa.</li>
<li><strong>Organització.</strong> Qui té dies fixos de classe aprèn a repartir la feina de la setmana. Sense cap horari fix, és més fàcil deixar-ho tot per a l'últim dia.</li>
</ul>

<h2>com organitzar-se perquè hi càpiga tot</h2>
<ul>
<li><strong>Trieu bé el dia i l'hora.</strong> Els grups juvenils de l'escola fan classe entre les 17.00 i les 20.45, de dilluns a divendres. Una classe a primera hora de la tarda deixa el vespre lliure per estudiar; una al vespre pot servir de pausa entre dues tandes d'estudi. Ho teniu tot a la <a href="/horaris/">graella d'horaris</a>.</li>
<li><strong>Feu de la classe una fita, no un obstacle.</strong> «Acabo aquest tema i després vaig a dansa» funciona molt millor que «avui no vaig perquè tinc examen».</li>
<li><strong>No ho deixeu a la primera setmana dolenta.</strong> Totes les èpoques d'exàmens tenen un pic. Si aquella setmana no hi ha manera, es pot faltar a una classe; deixar-ho del tot és una altra cosa.</li>
<li><strong>Parleu amb la professora.</strong> Si hi ha una setmana complicada, és millor que ho sàpiga. A les professores els interessa que els alumnes segueixin ballant, i ajuden a trobar la manera.</li>
</ul>

<h2>i si de debò no hi arriba?</h2>
<p>Hi ha cursos més carregats que d'altres, i a vegades sí que cal ajustar. Abans de deixar-ho, hi ha opcions intermèdies: <strong>passar de dos dies a un</strong>, canviar a un grup d'un altre dia o d'un altre estil que encaixi millor. A la nostra escola no hi ha permanència i es pot canviar de grup o d'estil durant el curs.</p>
<p>Si teniu dubtes, truqueu-nos al <a href="tel:+34934179886">934 17 98 86</a> o passeu per recepció. Mirarem plegats quina opció li va millor, perquè la dansa continuï sumant i no restant.</p>
""",
        "faqs": [
            ("és millor deixar la dansa en època d'exàmens?",
             "Normalment no. La classe és una estona de desconnexió que ajuda a descarregar l'estrès i a dormir millor, i el temps que s'allibera deixant-la no sempre es converteix en estudi. Si una setmana concreta no hi ha manera, es pot faltar a una classe sense deixar-ho del tot."),
            ("a quina hora fan classe els grups juvenils?",
             "Entre les 17.00 i les 20.45, de dilluns a divendres, segons l'estil i el grup. Tots els horaris són a la graella de la web."),
            ("es pot reduir de dos dies a un durant el curs?",
             "Sí. No hi ha permanència i es pot ajustar el nombre de dies, canviar de grup o d'estil durant el curs. Parleu-ne amb recepció i us orientem."),
            ("quins estils agraden més als adolescents?",
             "Depèn de cadascú, però el hip-hop, el k-pop i el contemporani són dels que més enganxen a aquesta edat. La primera classe de prova és gratuïta, així que es pot provar sense compromís."),
        ],

        "title_es": "danza y estudios: mantener el ritmo en época de exámenes · escola de dansa cristina colomé",
        "desc_es": "Llegan los primeros exámenes de ESO y bachillerato y aparece la tentación de dejar la danza. Por qué a menudo es mala idea y cómo organizarse para que quepa todo: consejos para familias con adolescentes.",
        "h1_es": "danza y estudios: cómo mantener el ritmo cuando llegan los exámenes",
        "excerpt_es": "Llegan los primeros exámenes y la danza parece lo primero que sobra. Por qué a menudo es al revés, y cómo organizar la semana para que quepa todo.",
        "intro_es": "Cada octubre pasa lo mismo: llegan los primeros exámenes de la ESO o del bachillerato y, en casa, la danza es lo primero que se pone en duda. Antes de dejarla, vale la pena pensarlo dos veces.",
        "cos_es": """
<p>En la adolescencia la semana se llena de golpe: más deberes, más exámenes, más extraescolares y más vida social. Cuando llegan los primeros controles del trimestre, la pregunta sale sola en muchas casas: «¿y si deja la danza hasta que acabe el curso?». Es una reacción comprensible, pero a menudo tiene el efecto contrario al que buscamos.</p>

<h2>la danza no quita tiempo: lo da</h2>
<p>Parece una contradicción, pero no lo es. Una hora y media de clase es, para muchos adolescentes, <strong>el único rato de la semana sin pantallas, sin notas y sin presión</strong>. Moverse, concentrarse en la música y en el cuerpo y reír con el grupo ayuda a descargar el estrés acumulado, y eso se nota después a la hora de sentarse a estudiar.</p>
<p>Además, el ejercicio físico regular ayuda a dormir mejor y a mantener la atención, dos cosas que en época de exámenes valen oro. Quien quita la danza para ganar tiempo de estudio a menudo descubre que ese tiempo no se convierte en estudio, sino en móvil.</p>

<h2>lo que se aprende en la sala sirve en el aula</h2>
<p>La danza entrena hábitos que se trasladan directamente a los estudios:</p>
<ul>
<li><strong>Memoria y secuencias.</strong> Aprender una coreografía es memorizar una serie de pasos en orden y recuperarla bajo presión. Es el mismo músculo que usa un examen.</li>
<li><strong>Constancia.</strong> Un paso difícil no sale el primer día, y en la sala se aprende que repetir funciona. Esa paciencia es muy útil ante una asignatura que cuesta.</li>
<li><strong>Organización.</strong> Quien tiene días fijos de clase aprende a repartir el trabajo de la semana. Sin ningún horario fijo, es más fácil dejarlo todo para el último día.</li>
</ul>

<h2>cómo organizarse para que quepa todo</h2>
<ul>
<li><strong>Elegid bien el día y la hora.</strong> Los grupos juveniles de la escuela tienen clase entre las 17.00 y las 20.45, de lunes a viernes. Una clase a primera hora de la tarde deja la noche libre para estudiar; una por la noche puede servir de pausa entre dos tandas de estudio. Lo tenéis todo en el <a href="/es/horarios/">horario completo</a>.</li>
<li><strong>Haced de la clase una meta, no un obstáculo.</strong> «Acabo este tema y después voy a danza» funciona mucho mejor que «hoy no voy porque tengo examen».</li>
<li><strong>No lo dejéis en la primera semana mala.</strong> Todas las épocas de exámenes tienen un pico. Si esa semana no hay manera, se puede faltar a una clase; dejarlo del todo es otra cosa.</li>
<li><strong>Hablad con la profesora.</strong> Si hay una semana complicada, es mejor que lo sepa. A las profesoras les interesa que los alumnos sigan bailando, y ayudan a encontrar la manera.</li>
</ul>

<h2>¿y si de verdad no llega?</h2>
<p>Hay cursos más cargados que otros, y a veces sí hay que ajustar. Antes de dejarlo, hay opciones intermedias: <strong>pasar de dos días a uno</strong>, cambiar a un grupo de otro día o de otro estilo que encaje mejor. En nuestra escuela no hay permanencia y se puede cambiar de grupo o de estilo durante el curso.</p>
<p>Si tenéis dudas, llamadnos al <a href="tel:+34934179886">934 17 98 86</a> o pasad por recepción. Miraremos juntos qué opción le va mejor, para que la danza siga sumando y no restando.</p>
""",
        "faqs_es": [
            ("¿es mejor dejar la danza en época de exámenes?",
             "Normalmente no. La clase es un rato de desconexión que ayuda a descargar el estrés y a dormir mejor, y el tiempo que se libera dejándola no siempre se convierte en estudio. Si una semana concreta no hay manera, se puede faltar a una clase sin dejarlo del todo."),
            ("¿a qué hora tienen clase los grupos juveniles?",
             "Entre las 17.00 y las 20.45, de lunes a viernes, según el estilo y el grupo. Todos los horarios están en la web."),
            ("¿se puede reducir de dos días a uno durante el curso?",
             "Sí. No hay permanencia y se puede ajustar el número de días, cambiar de grupo o de estilo durante el curso. Habladlo con recepción y os orientamos."),
            ("¿qué estilos gustan más a los adolescentes?",
             "Depende de cada uno, pero el hip-hop, el k-pop y el contemporáneo son de los que más enganchan a esta edad. La primera clase de prueba es gratuita, así que se puede probar sin compromiso."),
        ],
    },
    {
        "slug": "classes-dansa-mati-barcelona",
        "slug_es": "clases-baile-manana-barcelona",
        "categoria": "adults",
        "categoria_es": "adultos",
        "data": "2026-10-11",
        "data_ca": "11 d'octubre de 2026",
        "data_es": "11 de octubre de 2026",
        "minuts": 4,
        "nom_wa": "barre",
        "nom_wa_es": "barre",
        "og": "blog-classes-mati-3.jpg",
        "img": "blog-classes-mati-3.jpg",
        "img_alt": "Primer pla de la barra de fusta d'una sala de dansa davant del mirall, amb la llum del matí entrant per la finestra",
        "img_alt_es": "Primer plano de la barra de madera de una sala de danza frente al espejo, con la luz de la mañana entrando por la ventana",
        "related_pagines": ["cos-benestar", "dansa-adults", "horaris", "preus"],
        "related_posts": ["barre-entrenament-ballet", "ballar-als-50-i-mes", "comencar-dansa-adults"],

        "title": "classes de dansa al matí a Barcelona: el barre de les 10 · escola de dansa cristina colomé",
        "desc": "Classes de dansa al matí a Sant Gervasi (Barcelona): barre els dilluns i dimecres a les 10, per a adults de totes les edats i sense experiència. Per a qui és, com és la classe i com provar-ho gratis.",
        "h1": "classes de dansa al matí a Barcelona: el barre de les 10",
        "excerpt": "Tens els matins lliures i els vespres plens? Els dilluns i dimecres a les 10 hi ha barre: dansa, força i postura per començar el dia, sense haver ballat mai.",
        "intro": "La majoria de classes de dansa per a adults són al vespre, després de la feina. Però no tothom té els vespres lliures, i hi ha qui prefereix començar el dia movent-se. Per a ells hi ha el barre de les 10.",
        "cos": """
<p>Busques <strong>classes de dansa al matí a Barcelona</strong> i només trobes horaris de vespre? És habitual: la majoria d'escoles concentren els adults entre les 7 i les 10 del vespre. A la nostra escola de Sant Gervasi també, però els <strong>dilluns i els dimecres a les 10 del matí</strong> la sala C és per al <a href="/blog/barre-entrenament-ballet/">barre</a>.</p>

<h2>per a qui és una classe a les 10 del matí</h2>
<ul>
<li><strong>Si treballes a torns o des de casa</strong> i el vespre és el moment que tens per a la família o per descansar.</li>
<li><strong>Si t'has jubilat</strong> o tens els matins lliures i vols una rutina que et faci sortir de casa amb un objectiu.</li>
<li><strong>Si acabes de deixar els nens a l'escola</strong> i vols una estona per a tu abans de tornar a la rutina.</li>
<li><strong>Si simplement prefereixes començar el dia movent-te</strong>, amb el cos despert i el cap clar.</li>
</ul>

<h2>què és el barre (i per què és ideal per al matí)</h2>
<p>El barre és un entrenament que neix del ballet: es treballa a la barra, amb música, amb exercicis com els pliés, els relevés o els tendus, i combinat amb treball de centre i estiraments. <strong>No cal haver ballat mai</strong> i no hi ha coreografies per aprendre. És de baix impacte, així que va bé a qualsevol edat, i treballa justament el que el cos agraeix a primera hora: <strong>postura, força, equilibri i flexibilitat</strong>.</p>
<p>Si en vols un tast abans de venir, al post del barre hi ha <a href="/blog/barre-entrenament-ballet/">5 exercicis de dansa per fer a casa</a> amb una cadira.</p>

<h2>com és un matí de barre a l'escola</h2>
<p>A les 10 la sala és tranquil·la, amb llum natural i un grup reduït. La classe comença escalfant, passa a la barra, on es fa la major part del treball, i acaba amb estiraments. La professora adapta cada exercici al nivell i al cos de cadascú, i si tens alguna limitació (genolls, esquena, una lesió antiga), només cal que l'hi expliquis el primer dia.</p>
<p>Moltes alumnes venen els dos dies, dilluns i dimecres, perquè fan una rutina rodona. Però també es pot venir un sol dia.</p>

<h2>i si m'agrada ballar de veritat?</h2>
<p>Llavors el barre és una molt bona base, i quan vulguis fer el pas, els grups d'adults dels vespres (entre les 18.30 i les 21.45) tenen <a href="/ballet-classic/">clàssic</a>, <a href="/ball-espanyol/">ball espanyol</a>, jazz i molts més estils per nivells, també d'iniciació. Els tens tots a <a href="/dansa-adults/">dansa per a adults</a>.</p>

<h2>com començar</h2>
<p>Com totes les classes de l'escola, <strong>la primera és gratuïta</strong>: vine un dilluns o un dimecres a les 10 amb roba còmoda i mitjons. Els preus per a adults comencen a ⟦m60.1⟧ € al mes amb un dia a la setmana, i els tens tots a <a href="/preus/">preus</a>. Per reservar la prova, truca'ns al <a href="tel:+34934179886">934 17 98 86</a> o escriu-nos per WhatsApp.</p>
""",
        "faqs": [
            ("hi ha classes de dansa al matí per a adults?",
             "Sí: el barre, els dilluns i els dimecres a les 10 del matí, a la nostra escola de Sant Gervasi. La resta de grups d'adults són als vespres, entre les 18.30 i les 21.45."),
            ("cal haver ballat abans per fer barre?",
             "No. El barre agafa la barra i els exercicis de base del ballet, però és un entrenament sense coreografies, i la professora l'adapta a cada nivell."),
            ("puc venir només un dia a la setmana?",
             "Sí. Es pot venir un dia o els dos (dilluns i dimecres). Els preus per a adults comencen a ⟦m60.1⟧ € al mes amb un dia a la setmana."),
            ("quina edat cal tenir?",
             "Cap en concret: al barre del matí hi ha alumnes de totes les edats, també de més de 60 anys. És de baix impacte i cada exercici té versions per a cada nivell."),
        ],

        "title_es": "clases de baile por la mañana en Barcelona: barre a las 10 · escola de dansa cristina colomé",
        "desc_es": "Clases de baile por la mañana en Sant Gervasi (Barcelona): barre los lunes y miércoles a las 10, para adultos de todas las edades y sin experiencia. Para quién es, cómo es la clase y cómo probarlo gratis.",
        "h1_es": "clases de baile por la mañana en Barcelona: el barre de las 10",
        "excerpt_es": "¿Tienes las mañanas libres y las tardes llenas? Los lunes y miércoles a las 10 hay barre: danza, fuerza y postura para empezar el día, sin haber bailado nunca.",
        "intro_es": "La mayoría de clases de danza para adultos son por la tarde-noche, después del trabajo. Pero no todo el mundo tiene las tardes libres, y hay quien prefiere empezar el día moviéndose. Para ellos está el barre de las 10.",
        "cos_es": """
<p>¿Buscas <strong>clases de baile por la mañana en Barcelona</strong> y solo encuentras horarios de tarde? Es habitual: la mayoría de escuelas concentran a los adultos entre las 7 y las 10 de la noche. En nuestra escuela de Sant Gervasi también, pero <strong>los lunes y los miércoles a las 10 de la mañana</strong> la sala C es para el <a href="/es/blog/barre-entrenamiento-ballet/">barre</a>.</p>

<h2>para quién es una clase a las 10 de la mañana</h2>
<ul>
<li><strong>Si trabajas a turnos o desde casa</strong> y la tarde es el momento que tienes para la familia o para descansar.</li>
<li><strong>Si te has jubilado</strong> o tienes las mañanas libres y quieres una rutina que te haga salir de casa con un objetivo.</li>
<li><strong>Si acabas de dejar a los niños en el colegio</strong> y quieres un rato para ti antes de volver a la rutina.</li>
<li><strong>Si simplemente prefieres empezar el día moviéndote</strong>, con el cuerpo despierto y la cabeza clara.</li>
</ul>

<h2>qué es el barre (y por qué es ideal por la mañana)</h2>
<p>El barre es un entrenamiento que nace del ballet: se trabaja en la barra, con música, con ejercicios como los pliés, los relevés o los tendus, y combinado con trabajo de centro y estiramientos. <strong>No hace falta haber bailado nunca</strong> y no hay coreografías que aprender. Es de bajo impacto, así que va bien a cualquier edad, y trabaja justo lo que el cuerpo agradece a primera hora: <strong>postura, fuerza, equilibrio y flexibilidad</strong>.</p>
<p>Si quieres probarlo antes de venir, en el post del barre hay <a href="/es/blog/barre-entrenamiento-ballet/">5 ejercicios de danza para hacer en casa</a> con una silla.</p>

<h2>cómo es una mañana de barre en la escuela</h2>
<p>A las 10 la sala está tranquila, con luz natural y un grupo reducido. La clase empieza calentando, pasa a la barra, donde se hace la mayor parte del trabajo, y termina con estiramientos. La profesora adapta cada ejercicio al nivel y al cuerpo de cada uno, y si tienes alguna limitación (rodillas, espalda, una lesión antigua), solo tienes que contárselo el primer día.</p>
<p>Muchas alumnas vienen los dos días, lunes y miércoles, porque hacen una rutina redonda. Pero también se puede venir un solo día.</p>

<h2>¿y si me gusta bailar de verdad?</h2>
<p>Entonces el barre es una muy buena base, y cuando quieras dar el paso, los grupos de adultos de la tarde-noche (entre las 18.30 y las 21.45) tienen <a href="/es/ballet-clasico/">clásico</a>, <a href="/es/baile-espanol/">baile español</a>, jazz y muchos más estilos por niveles, también de iniciación. Los tienes todos en <a href="/es/danza-adultos/">danza para adultos</a>.</p>

<h2>cómo empezar</h2>
<p>Como todas las clases de la escuela, <strong>la primera es gratuita</strong>: ven un lunes o un miércoles a las 10 con ropa cómoda y calcetines. Los precios para adultos empiezan en ⟦m60.1⟧ € al mes con un día a la semana, y los tienes todos en <a href="/es/precios/">precios</a>. Para reservar la prueba, llámanos al <a href="tel:+34934179886">934 17 98 86</a> o escríbenos por WhatsApp.</p>
""",
        "faqs_es": [
            ("¿hay clases de baile por la mañana para adultos?",
             "Sí: el barre, los lunes y los miércoles a las 10 de la mañana, en nuestra escuela de Sant Gervasi. El resto de grupos de adultos son por la tarde-noche, entre las 18.30 y las 21.45."),
            ("¿hay que haber bailado antes para hacer barre?",
             "No. El barre toma la barra y los ejercicios de base del ballet, pero es un entrenamiento sin coreografías, y la profesora lo adapta a cada nivel."),
            ("¿puedo venir solo un día a la semana?",
             "Sí. Se puede venir un día o los dos (lunes y miércoles). Los precios para adultos empiezan en ⟦m60.1⟧ € al mes con un día a la semana."),
            ("¿qué edad hay que tener?",
             "Ninguna en concreto: en el barre de la mañana hay alumnas de todas las edades, también de más de 60 años. Es de bajo impacto y cada ejercicio tiene versiones para cada nivel."),
        ],
    },

    {
        "slug": "quantes-classes-dansa-setmana",
        "slug_es": "cuantas-clases-danza-semana",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-10-19",
        "data_ca": "19 d'octubre de 2026",
        "data_es": "19 de octubre de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-quantes-classes.jpg",
        "img": "blog-quantes-classes.jpg",
        "img_alt": "L'horari setmanal de classes clavat amb xinxetes en un suro a la paret de l'escola, al costat d'unes puntes penjades a la porta de la sala",
        "img_alt_es": "El horario semanal de clases clavado con chinchetas en un corcho en la pared de la escuela, junto a unas puntas colgadas en la puerta de la sala",
        "related_pagines": ["horaris", "preus", "dansa-infantil", "dansa-adults"],
        "related_posts": ["triar-estil-dansa-fill", "dansa-i-estudis", "a-quina-edat-comencar-dansa"],

        "title": "quantes classes de dansa a la setmana? guia per edats · escola de dansa cristina colomé",
        "desc": "Un dia, dos o tres? Quantes classes de dansa a la setmana convenen segons l'edat i l'objectiu, els senyals per afegir-ne un altre (o no) i quant costa el segon dia. Guia de l'escola Cristina Colomé, Barcelona.",
        "h1": "quantes classes de dansa a la setmana li convenen?",
        "excerpt": "Un dia, dos o tres? Quantes classes de dansa a la setmana convenen segons l'edat, els senyals per afegir-ne una altra i quant costa de debò el segon dia.",
        "intro": "Passat el primer mes de curs, arriba la pregunta: «i si en fes un dia més?». No hi ha una resposta única, però sí unes pautes clares segons l'edat i el que es busca. Aquí les tens.",
        "cos": """
<p>A l'octubre les rutines ja s'han assentat i és quan moltes famílies (i molts adults) es plantegen si un dia de dansa a la setmana és poc, just o massa. La resposta depèn sobretot de dues coses: <strong>l'edat</strong> i <strong>què vols treure'n</strong>. Gaudir, aprendre una tècnica, preparar exàmens o simplement moure't.</p>

<h2>dels 3 als 5 anys: amb un dia n'hi ha prou</h2>
<p>A la <a href="/dansa-infantil/">iniciació a la dansa</a> el que compta és que la criatura s'ho passi bé, escolti la música i guanyi coordinació. <strong>Un dia a la setmana</strong> és el ritme natural: dona temps de pair el que han après i fa que esperin la classe amb ganes. Si en demana més, el segon dia pot arribar, però sense presses.</p>

<h2>dels 6 als 11 anys: un o dos dies</h2>
<p>Aquí comença la tècnica de veritat i es nota la diferència. Amb <strong>un dia</strong> s'aprèn i es gaudeix. Amb <strong>dos</strong>, el progrés és molt més visible, perquè el cos no "oblida" d'una setmana a l'altra. Una bona opció és fer dos dies d'estils diferents: per exemple <a href="/ballet-classic/">clàssic</a> i <a href="/jazz/">jazz</a>, o clàssic i <a href="/hip-hop/">hip-hop</a>. El clàssic dona base, l'altre estil dona llibertat. Si dubtes de quin, tens la guia per <a href="/blog/triar-estil-dansa-fill/">triar l'estil de dansa del teu fill</a>.</p>

<h2>adolescents: de dos a tres dies (o més, si hi ha un objectiu)</h2>
<p>Als grups juvenils, <strong>dos dies</strong> és el punt d'equilibri per avançar de debò. Qui prepara els <a href="/blog/examens-rad-ballet/">exàmens de la Royal Academy of Dance</a>, qui fa puntes o qui somia amb dedicar-s'hi sol fer-ne <strong>tres o més</strong>. Ara bé, amb els exàmens i els deures, l'agenda s'omple: al post <a href="/blog/dansa-i-estudis/">dansa i estudis</a> expliquem com fer-ho encaixar sense que res se'n ressenti.</p>

<h2>adults: un dia per gaudir, dos per notar-ho</h2>
<p>Si comences ara, <strong>un dia</strong> és perfecte per agafar el gust. Quan vulguis notar progrés (més flexibilitat, més memòria de moviment, més força), <strong>dos dies</strong> marquen la diferència. Hi ha qui combina un estil de ball amb una classe de cos, com el <a href="/blog/barre-entrenament-ballet/">barre</a> o el ioga. Totes les opcions són a <a href="/dansa-adults/">dansa per a adults</a>.</p>

<h2>senyals que toca afegir un dia</h2>
<ul>
<li><strong>Arriba a casa i continua ballant.</strong> Les ganes són el millor indicador.</li>
<li><strong>Diu que la classe se li fa curta</strong> o pregunta per un altre estil que ha vist a l'escola.</li>
<li><strong>Té un objectiu concret</strong>: un examen, el festival, passar de grup.</li>
<li><strong>La professora ho suggereix.</strong> Ella veu quan el cos ja demana més.</li>
</ul>

<h2>i senyals que és millor no afegir-ne</h2>
<ul>
<li><strong>Arriba cansat i sense ganes</strong>, i la classe es converteix en una obligació.</li>
<li><strong>L'agenda ja va justa</strong> i un dia més resta hores de son o d'estudi.</li>
<li><strong>Es va molestant per alguna lesió</strong> o creixement ràpid (habitual a la pubertat): millor consolidar.</li>
</ul>
<p>Més dansa no sempre és millor dansa. Un dia viscut amb ganes val més que tres a contracor.</p>

<h2>quant costa un dia més?</h2>
<p>Menys del que sembla. A l'escola el preu no es multiplica per dies: <strong>el segon dia costa ⟦dm45.1-2⟧ € més al mes</strong> en les classes de 45 minuts (de ⟦m45.1⟧ € a ⟦m45.2⟧ €) i ⟦dm60.1-2⟧ € més en les d'1 hora (de ⟦m60.1⟧ € a ⟦m60.2⟧ €). Totes les tarifes, també les trimestrals, són a <a href="/preus/">preus</a>, i els grups i dies, a <a href="/horaris/">horaris</a>.</p>

<h2>en resum</h2>
<p>De 3 a 5 anys, un dia. De 6 a 11, un o dos. Adolescents, dos o tres. Adults, un per començar i dos per notar-ho. I, per sobre de tot, escolta les ganes. Si tens dubtes sobre quin grup o quin dia afegir, truca'ns al <a href="tel:+34934179886">934 17 98 86</a> o escriu-nos per WhatsApp i ho mirem amb tu.</p>
""",
        "faqs": [
            ("quantes classes de dansa a la setmana són recomanables?",
             "Depèn de l'edat: de 3 a 5 anys, un dia; de 6 a 11, un o dos; adolescents, dos o tres (més si preparen exàmens o fan puntes); adults, un dia per començar i dos per notar progrés."),
            ("un dia a la setmana és suficient per aprendre dansa?",
             "Sí, per aprendre i gaudir-ne. Amb dos dies el progrés és més ràpid i visible, perquè el cos no oblida d'una setmana a l'altra."),
            ("quant costa afegir un segon dia de classe?",
             "A l'escola, el segon dia costa ⟦dm45.1-2⟧ € més al mes en les classes de 45 minuts (de ⟦m45.1⟧ € a ⟦m45.2⟧ €) i ⟦dm60.1-2⟧ € més en les d'1 hora (de ⟦m60.1⟧ € a ⟦m60.2⟧ €)."),
            ("és millor fer dos dies del mateix estil o de dos estils diferents?",
             "Totes dues opcions funcionen. Combinar el clàssic, que dona base, amb un estil més lliure com el jazz o el hip-hop és una combinació molt completa per a nens i adolescents."),
        ],

        "title_es": "¿cuántas clases de danza a la semana? guía por edades · escola de dansa cristina colomé",
        "desc_es": "¿Un día, dos o tres? Cuántas clases de danza a la semana convienen según la edad y el objetivo, las señales para añadir otra (o no) y cuánto cuesta el segundo día. Guía de la escuela Cristina Colomé, Barcelona.",
        "h1_es": "¿cuántas clases de danza a la semana le convienen?",
        "excerpt_es": "¿Un día, dos o tres? Cuántas clases de danza a la semana convienen según la edad, las señales para añadir otra y cuánto cuesta de verdad el segundo día.",
        "intro_es": "Pasado el primer mes de curso, llega la pregunta: «¿y si hiciera un día más?». No hay una respuesta única, pero sí unas pautas claras según la edad y lo que se busca. Aquí las tienes.",
        "cos_es": """
<p>En octubre las rutinas ya se han asentado y es cuando muchas familias (y muchos adultos) se plantean si un día de danza a la semana es poco, justo o demasiado. La respuesta depende sobre todo de dos cosas: <strong>la edad</strong> y <strong>qué quieres sacar de ello</strong>. Disfrutar, aprender una técnica, preparar exámenes o simplemente moverte.</p>

<h2>de los 3 a los 5 años: con un día es suficiente</h2>
<p>En la <a href="/es/danza-infantil/">iniciación a la danza</a> lo que cuenta es que el niño se lo pase bien, escuche la música y gane coordinación. <strong>Un día a la semana</strong> es el ritmo natural: da tiempo a asimilar lo aprendido y hace que esperen la clase con ganas. Si pide más, el segundo día puede llegar, pero sin prisas.</p>

<h2>de los 6 a los 11 años: uno o dos días</h2>
<p>Aquí empieza la técnica de verdad y se nota la diferencia. Con <strong>un día</strong> se aprende y se disfruta. Con <strong>dos</strong>, el progreso es mucho más visible, porque el cuerpo no "olvida" de una semana a otra. Una buena opción es hacer dos días de estilos distintos: por ejemplo <a href="/es/ballet-clasico/">clásico</a> y <a href="/es/jazz/">jazz</a>, o clásico y <a href="/es/hip-hop/">hip-hop</a>. El clásico da base, el otro estilo da libertad. Si dudas de cuál, tienes la guía para <a href="/es/blog/elegir-estilo-danza-hijo/">elegir el estilo de danza de tu hijo</a>.</p>

<h2>adolescentes: de dos a tres días (o más, si hay un objetivo)</h2>
<p>En los grupos juveniles, <strong>dos días</strong> es el punto de equilibrio para avanzar de verdad. Quien prepara los <a href="/es/blog/examenes-rad-ballet/">exámenes de la Royal Academy of Dance</a>, quien hace puntas o quien sueña con dedicarse a ello suele hacer <strong>tres o más</strong>. Eso sí, con los exámenes y los deberes, la agenda se llena: en el post <a href="/es/blog/danza-y-estudios/">danza y estudios</a> explicamos cómo hacerlo encajar sin que nada se resienta.</p>

<h2>adultos: un día para disfrutar, dos para notarlo</h2>
<p>Si empiezas ahora, <strong>un día</strong> es perfecto para cogerle el gusto. Cuando quieras notar progreso (más flexibilidad, más memoria de movimiento, más fuerza), <strong>dos días</strong> marcan la diferencia. Hay quien combina un estilo de baile con una clase de cuerpo, como el <a href="/es/blog/barre-entrenamiento-ballet/">barre</a> o el yoga. Todas las opciones están en <a href="/es/danza-adultos/">danza para adultos</a>.</p>

<h2>señales de que toca añadir un día</h2>
<ul>
<li><strong>Llega a casa y sigue bailando.</strong> Las ganas son el mejor indicador.</li>
<li><strong>Dice que la clase se le hace corta</strong> o pregunta por otro estilo que ha visto en la escuela.</li>
<li><strong>Tiene un objetivo concreto</strong>: un examen, el festival, pasar de grupo.</li>
<li><strong>La profesora lo sugiere.</strong> Ella ve cuándo el cuerpo ya pide más.</li>
</ul>

<h2>y señales de que es mejor no añadirlo</h2>
<ul>
<li><strong>Llega cansado y sin ganas</strong>, y la clase se convierte en una obligación.</li>
<li><strong>La agenda ya va justa</strong> y un día más resta horas de sueño o de estudio.</li>
<li><strong>Se queja de alguna molestia</strong> o está en pleno estirón (habitual en la pubertad): mejor consolidar.</li>
</ul>
<p>Más danza no siempre es mejor danza. Un día vivido con ganas vale más que tres a disgusto.</p>

<h2>¿cuánto cuesta un día más?</h2>
<p>Menos de lo que parece. En la escuela el precio no se multiplica por días: <strong>el segundo día cuesta ⟦dm45.1-2⟧ € más al mes</strong> en las clases de 45 minutos (de ⟦m45.1⟧ € a ⟦m45.2⟧ €) y ⟦dm60.1-2⟧ € más en las de 1 hora (de ⟦m60.1⟧ € a ⟦m60.2⟧ €). Todas las tarifas, también las trimestrales, están en <a href="/es/precios/">precios</a>, y los grupos y días, en <a href="/es/horarios/">horarios</a>.</p>

<h2>en resumen</h2>
<p>De 3 a 5 años, un día. De 6 a 11, uno o dos. Adolescentes, dos o tres. Adultos, uno para empezar y dos para notarlo. Y, por encima de todo, escucha las ganas. Si tienes dudas sobre qué grupo o qué día añadir, llámanos al <a href="tel:+34934179886">934 17 98 86</a> o escríbenos por WhatsApp y lo miramos contigo.</p>
""",
        "faqs_es": [
            ("¿cuántas clases de danza a la semana son recomendables?",
             "Depende de la edad: de 3 a 5 años, un día; de 6 a 11, uno o dos; adolescentes, dos o tres (más si preparan exámenes o hacen puntas); adultos, un día para empezar y dos para notar progreso."),
            ("¿un día a la semana es suficiente para aprender danza?",
             "Sí, para aprender y disfrutar. Con dos días el progreso es más rápido y visible, porque el cuerpo no olvida de una semana a otra."),
            ("¿cuánto cuesta añadir un segundo día de clase?",
             "En la escuela, el segundo día cuesta ⟦dm45.1-2⟧ € más al mes en las clases de 45 minutos (de ⟦m45.1⟧ € a ⟦m45.2⟧ €) y ⟦dm60.1-2⟧ € más en las de 1 hora (de ⟦m60.1⟧ € a ⟦m60.2⟧ €)."),
            ("¿es mejor hacer dos días del mismo estilo o de dos estilos distintos?",
             "Las dos opciones funcionan. Combinar el clásico, que da base, con un estilo más libre como el jazz o el hip-hop es una combinación muy completa para niños y adolescentes."),
        ],
    },

    {
        "slug": "a-quina-edat-puntes-ballet",
        "slug_es": "a-que-edad-puntas-ballet",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-10-25",
        "data_ca": "25 d'octubre de 2026",
        "data_es": "25 de octubre de 2026",
        "minuts": 5,
        "nom_wa": "ballet",
        "nom_wa_es": "ballet",
        "og": "blog-puntes.jpg",
        "img": "blog-puntes.jpg",
        "img_alt": "Les cames d'un grup d'alumnes de ballet amb mitges i puntes de setí rosa, pujades en puntes sobre el parquet d'una sala de dansa amb la barra al fons",
        "img_alt_es": "Las piernas de un grupo de alumnas de ballet con medias y puntas de satén rosa, subidas en puntas sobre el parquet de una sala de danza con la barra al fondo",
        "related_pagines": ["ballet-classic", "horaris", "preus"],
        "related_posts": ["examens-rad-ballet", "roba-dansa-que-portar", "quantes-classes-dansa-setmana"],

        "title": "a quina edat es comença amb puntes al ballet? · escola de dansa cristina colomé",
        "desc": "Quan pot començar a ballar amb puntes una nena o un nen? Edat orientativa, els senyals que el peu i la tècnica estan a punt, els riscos d'avançar-les i com triar les primeres puntes. Guia de l'escola Cristina Colomé, Barcelona.",
        "h1": "a quina edat es comença amb puntes al ballet?",
        "excerpt": "Quan es pot començar a ballar amb puntes? L'edat orientativa, els senyals que el peu està a punt, per què no s'han d'avançar i com han de ser les primeres puntes.",
        "intro": "És la il·lusió de gairebé tothom que fa ballet: el dia de les primeres puntes. I també una de les preguntes que més ens fan les famílies. La resposta curta: no depèn tant de l'edat com de la preparació. La llarga, aquí.",
        "cos": """
<p>Les puntes són el moment màgic del <a href="/ballet-classic/">ballet clàssic</a>: ballar sobre l'extrem dels dits, dins d'unes sabatilles amb la punta rígida. Precisament perquè tot el pes del cos recau en un punt tan petit, no s'hi arriba per edat, sinó quan <strong>el peu, el turmell i la tècnica estan preparats</strong>. A l'escola ho decideix la professora, alumna per alumna.</p>

<h2>l'edat orientativa: cap als 11 o 12 anys</h2>
<p>Com a referència general, la majoria d'alumnes comencen amb puntes <strong>entre els 11 i els 12 anys</strong>, i rarament abans. Hi ha una raó física: els ossos del peu encara creixen i no estan del tot formats fins a l'adolescència, i carregar-los abans d'hora pot fer mal. Però l'edat és només un mínim. Una alumna de 13 anys que fa un any que balla no està més a punt que una d'11 que en porta cinc.</p>

<h2>el que compta de debò: la preparació</h2>
<p>Abans de les puntes calen, normalment, <strong>uns quants anys de clàssic de manera regular</strong> (tres o quatre és habitual) i un ritme de <strong>dues o tres classes a la setmana</strong>. Amb un sol dia, el cos no acumula prou força. Si et preguntes quants dies li convenen, ho expliquem a <a href="/blog/quantes-classes-dansa-setmana/">quantes classes de dansa a la setmana</a>.</p>

<h2>senyals que el peu està a punt</h2>
<ul>
<li><strong>Puja a mitja punta amb control</strong>: fa relevés seguits sense que el turmell es desviï cap a fora o cap a dins.</li>
<li><strong>Manté l'esquena i l'abdomen ferms</strong> mentre balla, sense enfonsar-se.</li>
<li><strong>Estira bé el peu</strong> i té força als dits i a l'arc, no només flexibilitat.</li>
<li><strong>Aguanta l'equilibri</strong> sobre una cama en mitja punta.</li>
<li><strong>Té constància</strong>: no falta a classe i fa cas de les correccions.</li>
</ul>
<p>Molts d'aquests senyals es treballen amb exercicis de «prepuntes» a la barra durant els cursos anteriors. Quan la professora veu que tot encaixa, és ella qui dona el vistiplau.</p>

<h2>per què no s'han d'avançar</h2>
<p>Començar abans d'hora no fa arribar més lluny: fa arribar amb dolor. Un peu sense prou força es torça, el pes es reparteix malament i apareixen molèsties als turmells, als genolls o a l'esquena. També es corre el risc d'agafar vicis que després costa molt corregir. Esperar un curs més no és perdre el temps: és la manera de ballar en puntes molts anys.</p>

<h2>les primeres puntes: com han de ser</h2>
<ul>
<li><strong>Sempre provades en una botiga especialitzada</strong>, mai comprades per internet a cegues ni heretades d'una altra alumna: cada peu és diferent i la punta s'ha d'adaptar al seu.</li>
<li><strong>Revisades per la professora</strong> abans de fer-les servir.</li>
<li><strong>Amb les cintes i les gomes cosides a casa</strong>, i uns protectors per als dits.</li>
<li>Un parell costa aproximadament <strong>entre 60 i 100 €</strong> i, al principi, dura força, perquè s'hi balla poca estona.</li>
</ul>
<p>Tot el que cal per a la resta de classes ho tens al post sobre <a href="/blog/roba-dansa-que-portar/">quina roba portar a dansa</a>.</p>

<h2>com són les primeres classes amb puntes</h2>
<p>Res de sortir a l'escenari el primer dia. Es comença <strong>a la barra, amb poca estona al final de la classe</strong>, i es va allargant a poc a poc fins que el peu s'hi acostuma i es poden fer exercicis al centre. Els primers mesos són d'aprendre a pujar i baixar bé, no de fer piruetes. I tranquil·litat si al principi fan mal els dits: és normal, i les professores ensenyen a protegir-los.</p>

<h2>i els exàmens de la RAD?</h2>
<p>Per a qui prepara els <a href="/blog/examens-rad-ballet/">exàmens de la Royal Academy of Dance</a>, les puntes formen part dels nivells vocacionals, a partir de l'Intermediate Foundation. Són un bon objectiu perquè marquen un camí ordenat: primer la base, després les puntes.</p>

<h2>en resum</h2>
<p>Cap als 11 o 12 anys com a mínim, després de diversos anys de clàssic regular i amb dues o tres classes a la setmana. Però l'última paraula no la té el calendari: la té la professora, quan veu que el peu i la tècnica estan a punt. Si la teva filla o el teu fill somia amb les puntes, el camí comença al <a href="/ballet-classic/">ballet clàssic</a>: mira la <a href="/horaris/">graella d'horaris</a> o truca'ns al <a href="tel:+34934179886">934 17 98 86</a>. La primera classe és gratuïta.</p>
""",
        "faqs": [
            ("a quina edat es comença a ballar amb puntes?",
             "Com a referència, entre els 11 i els 12 anys, i rarament abans. Però més que l'edat compta la preparació: diversos anys de ballet clàssic regular, dues o tres classes a la setmana i força al peu i al turmell."),
            ("qui decideix quan una alumna pot posar-se puntes?",
             "La professora de clàssic, alumna per alumna, quan veu que el peu, el turmell i la tècnica estan preparats. A l'escola mai s'avancen per il·lusió."),
            ("és perillós començar amb puntes massa aviat?",
             "Sí. Els ossos del peu encara creixen fins a l'adolescència i, sense prou força, el pes es reparteix malament: apareixen molèsties als turmells, als genolls o a l'esquena, i vicis difícils de corregir."),
            ("on s'han de comprar les primeres puntes?",
             "En una botiga especialitzada, on les provin al peu de l'alumna, i revisades després per la professora. No és recomanable comprar-les per internet sense provar-les ni fer servir les d'una altra persona."),
        ],

        "title_es": "¿a qué edad se empieza con puntas en ballet? · escola de dansa cristina colomé",
        "desc_es": "¿Cuándo puede empezar a bailar con puntas una niña o un niño? Edad orientativa, las señales de que el pie y la técnica están preparados, los riesgos de adelantarlas y cómo elegir las primeras puntas. Guía de la escuela Cristina Colomé, Barcelona.",
        "h1_es": "¿a qué edad se empieza con puntas en ballet?",
        "excerpt_es": "¿Cuándo se puede empezar a bailar con puntas? La edad orientativa, las señales de que el pie está preparado, por qué no hay que adelantarlas y cómo deben ser las primeras puntas.",
        "intro_es": "Es la ilusión de casi todo el que hace ballet: el día de las primeras puntas. Y también una de las preguntas que más nos hacen las familias. La respuesta corta: no depende tanto de la edad como de la preparación. La larga, aquí.",
        "cos_es": """
<p>Las puntas son el momento mágico del <a href="/es/ballet-clasico/">ballet clásico</a>: bailar sobre el extremo de los dedos, dentro de unas zapatillas con la punta rígida. Precisamente porque todo el peso del cuerpo recae en un punto tan pequeño, no se llega a ellas por edad, sino cuando <strong>el pie, el tobillo y la técnica están preparados</strong>. En la escuela lo decide la profesora, alumna por alumna.</p>

<h2>la edad orientativa: hacia los 11 o 12 años</h2>
<p>Como referencia general, la mayoría de alumnas empiezan con puntas <strong>entre los 11 y los 12 años</strong>, y rara vez antes. Hay una razón física: los huesos del pie todavía crecen y no están del todo formados hasta la adolescencia, y cargarlos antes de tiempo puede hacer daño. Pero la edad es solo un mínimo. Una alumna de 13 años que lleva un año bailando no está más preparada que una de 11 que lleva cinco.</p>

<h2>lo que cuenta de verdad: la preparación</h2>
<p>Antes de las puntas hacen falta, normalmente, <strong>unos cuantos años de clásico de forma regular</strong> (tres o cuatro es lo habitual) y un ritmo de <strong>dos o tres clases a la semana</strong>. Con un solo día, el cuerpo no acumula suficiente fuerza. Si te preguntas cuántos días le convienen, lo explicamos en <a href="/es/blog/cuantas-clases-danza-semana/">cuántas clases de danza a la semana</a>.</p>

<h2>señales de que el pie está preparado</h2>
<ul>
<li><strong>Sube a media punta con control</strong>: hace relevés seguidos sin que el tobillo se vaya hacia fuera o hacia dentro.</li>
<li><strong>Mantiene la espalda y el abdomen firmes</strong> mientras baila, sin hundirse.</li>
<li><strong>Estira bien el pie</strong> y tiene fuerza en los dedos y en el arco, no solo flexibilidad.</li>
<li><strong>Aguanta el equilibrio</strong> sobre una pierna en media punta.</li>
<li><strong>Es constante</strong>: no falta a clase y hace caso de las correcciones.</li>
</ul>
<p>Muchas de estas señales se trabajan con ejercicios de «prepuntas» en la barra durante los cursos anteriores. Cuando la profesora ve que todo encaja, es ella quien da el visto bueno.</p>

<h2>por qué no hay que adelantarlas</h2>
<p>Empezar antes de tiempo no hace llegar más lejos: hace llegar con dolor. Un pie sin suficiente fuerza se tuerce, el peso se reparte mal y aparecen molestias en los tobillos, las rodillas o la espalda. También se corre el riesgo de coger vicios que luego cuesta mucho corregir. Esperar un curso más no es perder el tiempo: es la manera de bailar en puntas muchos años.</p>

<h2>las primeras puntas: cómo deben ser</h2>
<ul>
<li><strong>Siempre probadas en una tienda especializada</strong>, nunca compradas por internet a ciegas ni heredadas de otra alumna: cada pie es distinto y la punta tiene que adaptarse al suyo.</li>
<li><strong>Revisadas por la profesora</strong> antes de usarlas.</li>
<li><strong>Con las cintas y las gomas cosidas en casa</strong>, y unos protectores para los dedos.</li>
<li>Un par cuesta aproximadamente <strong>entre 60 y 100 €</strong> y, al principio, dura bastante, porque se baila poco rato con ellas.</li>
</ul>
<p>Todo lo que hace falta para el resto de clases lo tienes en el post sobre <a href="/es/blog/ropa-danza-que-llevar/">qué ropa llevar a danza</a>.</p>

<h2>cómo son las primeras clases con puntas</h2>
<p>Nada de salir al escenario el primer día. Se empieza <strong>en la barra, con poco rato al final de la clase</strong>, y se va alargando poco a poco hasta que el pie se acostumbra y se pueden hacer ejercicios en el centro. Los primeros meses son para aprender a subir y bajar bien, no para hacer piruetas. Y tranquilidad si al principio duelen los dedos: es normal, y las profesoras enseñan a protegerlos.</p>

<h2>¿y los exámenes de la RAD?</h2>
<p>Para quien prepara los <a href="/es/blog/examenes-rad-ballet/">exámenes de la Royal Academy of Dance</a>, las puntas forman parte de los niveles vocacionales, a partir del Intermediate Foundation. Son un buen objetivo porque marcan un camino ordenado: primero la base, después las puntas.</p>

<h2>en resumen</h2>
<p>Hacia los 11 o 12 años como mínimo, después de varios años de clásico regular y con dos o tres clases a la semana. Pero la última palabra no la tiene el calendario: la tiene la profesora, cuando ve que el pie y la técnica están preparados. Si tu hija o tu hijo sueña con las puntas, el camino empieza en el <a href="/es/ballet-clasico/">ballet clásico</a>: mira la <a href="/es/horarios/">parrilla de horarios</a> o llámanos al <a href="tel:+34934179886">934 17 98 86</a>. La primera clase es gratuita.</p>
""",
        "faqs_es": [
            ("¿a qué edad se empieza a bailar con puntas?",
             "Como referencia, entre los 11 y los 12 años, y rara vez antes. Pero más que la edad cuenta la preparación: varios años de ballet clásico regular, dos o tres clases a la semana y fuerza en el pie y el tobillo."),
            ("¿quién decide cuándo una alumna puede ponerse puntas?",
             "La profesora de clásico, alumna por alumna, cuando ve que el pie, el tobillo y la técnica están preparados. En la escuela nunca se adelantan por ilusión."),
            ("¿es peligroso empezar con puntas demasiado pronto?",
             "Sí. Los huesos del pie siguen creciendo hasta la adolescencia y, sin suficiente fuerza, el peso se reparte mal: aparecen molestias en tobillos, rodillas o espalda, y vicios difíciles de corregir."),
            ("¿dónde hay que comprar las primeras puntas?",
             "En una tienda especializada, donde las prueben en el pie de la alumna, y revisadas después por la profesora. No es recomendable comprarlas por internet sin probarlas ni usar las de otra persona."),
        ],
    },

    {
        "slug": "el-meu-fill-vol-deixar-la-dansa",
        "slug_es": "mi-hijo-quiere-dejar-la-danza",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-11-03",
        "data_ca": "3 de novembre de 2026",
        "data_es": "3 de noviembre de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-deixar-dansa.jpg",
        "img": "blog-deixar-dansa.jpg",
        "img_alt": "Una bossa de dansa oberta amb unes sabatilles de ballet a dins, sobre un banc al passadís d'una escola de dansa, amb llum de tarda",
        "img_alt_es": "Una bolsa de danza abierta con unas zapatillas de ballet dentro, sobre un banco en el pasillo de una escuela de danza, con luz de tarde",
        "related_pagines": ["dansa-infantil", "horaris", "preus"],
        "related_posts": ["primeres-setmanes-de-curs", "triar-estil-dansa-fill", "dansa-i-estudis"],

        "title": "el meu fill vol deixar la dansa: què fem? · escola de dansa cristina colomé",
        "desc": "La teva filla o el teu fill diu que vol deixar la dansa? Per què passa, com parlar-ne sense pressionar, què provar abans de plegar i quan és millor acceptar-ho. Guia de l'escola Cristina Colomé, Barcelona.",
        "h1": "el meu fill vol deixar la dansa: què fem?",
        "excerpt": "«No vull anar més a dansa.» Per què passa, com parlar-ne sense pressionar, què es pot provar abans de plegar i quan és millor deixar-ho estar.",
        "intro": "Un dia, sense avisar: «no vull anar més a dansa». Fa anys que hi va, li agradava, i ara no. És una de les situacions que més desconcerten les famílies. Abans de decidir res, val la pena entendre què hi ha al darrere.",
        "cos": """
<p>Que un nen o una adolescent vulgui deixar una activitat que li agradava és molt normal. No vol dir que hagi fracassat ningú, ni ell ni vosaltres. Moltes vegades, «vull deixar la dansa» és la manera curta de dir una altra cosa. Per això el primer pas no és dir que sí ni que no: és <strong>escoltar</strong>.</p>

<h2>per què passa: els motius més habituals</h2>
<ul>
<li><strong>Una mala setmana.</strong> Una correcció que li ha sabut greu, una discussió amb una companya, un pas que no li surt. Sovint es passa tan de pressa com ha vingut.</li>
<li><strong>El grup ja no li encaixa.</strong> Les amigues han plegat, ha canviat de grup o el nivell li queda curt o llarg.</li>
<li><strong>Massa coses a l'agenda.</strong> Amb l'institut arriben els deures i els exàmens, i la dansa és el primer que sembla que sobra. En parlem al post <a href="/blog/dansa-i-estudis/">dansa i estudis</a>.</li>
<li><strong>El cos canvia.</strong> A la pubertat, el creixement i la mirada dels altres poden fer que se senti incòmode al mirall o amb la roba de dansa.</li>
<li><strong>Vol una altra cosa.</strong> Fa anys que fa el mateix estil i té ganes de provar-ne un altre, però no sap com dir-ho.</li>
<li><strong>De veritat ja no li agrada.</strong> També passa, i és tan vàlid com tota la resta.</li>
</ul>

<h2>com parlar-ne sense pressionar</h2>
<p>Busca un moment tranquil, no just quan surt de classe enfadat. Pregunta més que no pas opinis: <em>«què és el que no t'agrada ara?»</em>, <em>«hi ha alguna cosa que hagi canviat?»</em>. Evita els arguments de culpa («amb tot el que hem pagat», «ara que anaves tan bé»): només fan que s'hi enroqui. I deixa clar que la decisió es pot prendre junts, sense presses.</p>

<h2>què es pot provar abans de plegar</h2>
<p>Moltes vegades no cal deixar la dansa, sinó canviar-ne alguna peça:</p>
<ul>
<li><strong>Canviar de grup</strong>, si el problema és el nivell o l'ambient.</li>
<li><strong>Canviar d'estil.</strong> Qui porta anys de clàssic pot descobrir-se al <a href="/hip-hop/">hip-hop</a>, al <a href="/dansa-contemporania/">contemporani</a> o al <a href="/jazz/">jazz</a>. Si no sabeu cap a on, us pot ajudar la guia per <a href="/blog/triar-estil-dansa-fill/">triar l'estil de dansa del teu fill</a>.</li>
<li><strong>Fer un dia menys</strong> a la setmana durant una temporada, perquè torni a ser un moment per gaudir i no una obligació.</li>
<li><strong>Parlar amb la professora.</strong> Ella veu coses a la sala que a casa no es veuen, i sovint té la clau.</li>
</ul>
<p>A l'escola no hi ha permanència: es pot canviar de grup o d'estil durant el curs sense cap problema.</p>

<h2>esperar al final del trimestre?</h2>
<p>Una bona fórmula és pactar un termini curt: <strong>acabar el trimestre</strong> o unes quantes setmanes més, i després tornar-ne a parlar. Si era una mala ratxa, sovint passa sola. Si no, la decisió arribarà més pensada. El que no funciona és obligar-lo a anar-hi indefinidament a contracor: la dansa s'ha de viure amb ganes.</p>

<h2>quan és millor acceptar-ho</h2>
<p>Si després de parlar-ne i de provar algun canvi continua sense ganes, si cada classe és una lluita o si té clar que vol dedicar el temps a una altra cosa, toca acceptar-ho. Res del que ha après es perd: la coordinació, l'oïda musical, la disciplina i la confiança es queden per sempre. I la porta queda oberta. Moltes alumnes tornen anys després, de vegades als grups d'<a href="/dansa-adults/">adults</a>.</p>

<h2>en resum</h2>
<p>Escolta abans de decidir, busca el motiu real, prova un canvi de grup, d'estil o de ritme, i pacta un termini curt. Si al final vol plegar, que ho faci sentint que ha estat escoltat. Si vols parlar-ne amb nosaltres, truca'ns al <a href="tel:+34934179886">934 17 98 86</a> o passa per l'escola: ho mirem junts.</p>
""",
        "faqs": [
            ("què faig si el meu fill vol deixar la dansa?",
             "Primer, escoltar per entendre el motiu real: una mala setmana, el grup, l'agenda, els canvis del cos o les ganes de fer una altra cosa. Després, provar algun canvi (de grup, d'estil o de dies) i pactar un termini curt, com acabar el trimestre, abans de decidir."),
            ("l'he d'obligar a continuar fins a final de curs?",
             "Obligar-lo indefinidament a contracor no funciona. Sí que pot ser útil pactar un termini curt, com acabar el trimestre, i després tornar-ne a parlar amb calma."),
            ("es pot canviar d'estil o de grup a mig curs?",
             "Sí. A l'escola no hi ha permanència: es pot canviar de grup o d'estil durant el curs, i també donar-se de baixa sense penalització."),
            ("si ho deixa, haurà perdut el temps?",
             "No. La coordinació, l'oïda musical, la disciplina i la confiança que dona la dansa es queden per sempre. I moltes alumnes hi tornen anys després."),
        ],

        "title_es": "mi hijo quiere dejar la danza: ¿qué hacemos? · escola de dansa cristina colomé",
        "desc_es": "¿Tu hija o tu hijo dice que quiere dejar la danza? Por qué pasa, cómo hablarlo sin presionar, qué probar antes de dejarlo y cuándo es mejor aceptarlo. Guía de la escuela Cristina Colomé, Barcelona.",
        "h1_es": "mi hijo quiere dejar la danza: ¿qué hacemos?",
        "excerpt_es": "«No quiero ir más a danza.» Por qué pasa, cómo hablarlo sin presionar, qué se puede probar antes de dejarlo y cuándo es mejor aceptarlo.",
        "intro_es": "Un día, sin avisar: «no quiero ir más a danza». Lleva años yendo, le gustaba, y ahora no. Es una de las situaciones que más desconciertan a las familias. Antes de decidir nada, vale la pena entender qué hay detrás.",
        "cos_es": """
<p>Que un niño o una adolescente quiera dejar una actividad que le gustaba es muy normal. No quiere decir que haya fracasado nadie, ni él ni vosotros. Muchas veces, «quiero dejar la danza» es la manera corta de decir otra cosa. Por eso el primer paso no es decir que sí ni que no: es <strong>escuchar</strong>.</p>

<h2>por qué pasa: los motivos más habituales</h2>
<ul>
<li><strong>Una mala semana.</strong> Una corrección que le ha sentado mal, una discusión con una compañera, un paso que no le sale. A menudo se pasa tan rápido como ha venido.</li>
<li><strong>El grupo ya no le encaja.</strong> Las amigas lo han dejado, ha cambiado de grupo o el nivel le queda corto o largo.</li>
<li><strong>Demasiadas cosas en la agenda.</strong> Con el instituto llegan los deberes y los exámenes, y la danza es lo primero que parece que sobra. Lo hablamos en el post <a href="/es/blog/danza-y-estudios/">danza y estudios</a>.</li>
<li><strong>El cuerpo cambia.</strong> En la pubertad, el crecimiento y la mirada de los demás pueden hacer que se sienta incómodo frente al espejo o con la ropa de danza.</li>
<li><strong>Quiere otra cosa.</strong> Lleva años haciendo el mismo estilo y tiene ganas de probar otro, pero no sabe cómo decirlo.</li>
<li><strong>De verdad ya no le gusta.</strong> También pasa, y es tan válido como todo lo demás.</li>
</ul>

<h2>cómo hablarlo sin presionar</h2>
<p>Busca un momento tranquilo, no justo cuando sale de clase enfadado. Pregunta más que opines: <em>«¿qué es lo que no te gusta ahora?»</em>, <em>«¿ha cambiado algo?»</em>. Evita los argumentos de culpa («con todo lo que hemos pagado», «ahora que ibas tan bien»): solo hacen que se cierre en banda. Y deja claro que la decisión se puede tomar juntos, sin prisas.</p>

<h2>qué se puede probar antes de dejarlo</h2>
<p>Muchas veces no hace falta dejar la danza, sino cambiar alguna pieza:</p>
<ul>
<li><strong>Cambiar de grupo</strong>, si el problema es el nivel o el ambiente.</li>
<li><strong>Cambiar de estilo.</strong> Quien lleva años de clásico puede descubrirse en el <a href="/es/hip-hop/">hip-hop</a>, en el <a href="/es/danza-contemporanea/">contemporáneo</a> o en el <a href="/es/jazz/">jazz</a>. Si no sabéis hacia dónde, os puede ayudar la guía para <a href="/es/blog/elegir-estilo-danza-hijo/">elegir el estilo de danza de tu hijo</a>.</li>
<li><strong>Hacer un día menos</strong> a la semana durante una temporada, para que vuelva a ser un momento para disfrutar y no una obligación.</li>
<li><strong>Hablar con la profesora.</strong> Ella ve cosas en la sala que en casa no se ven, y a menudo tiene la clave.</li>
</ul>
<p>En la escuela no hay permanencia: se puede cambiar de grupo o de estilo durante el curso sin ningún problema.</p>

<h2>¿esperar al final del trimestre?</h2>
<p>Una buena fórmula es pactar un plazo corto: <strong>terminar el trimestre</strong> o unas cuantas semanas más, y luego volver a hablarlo. Si era una mala racha, a menudo se pasa sola. Si no, la decisión llegará más pensada. Lo que no funciona es obligarle a ir indefinidamente a disgusto: la danza tiene que vivirse con ganas.</p>

<h2>cuándo es mejor aceptarlo</h2>
<p>Si después de hablarlo y de probar algún cambio sigue sin ganas, si cada clase es una lucha o si tiene claro que quiere dedicar el tiempo a otra cosa, toca aceptarlo. Nada de lo aprendido se pierde: la coordinación, el oído musical, la disciplina y la confianza se quedan para siempre. Y la puerta queda abierta. Muchas alumnas vuelven años después, a veces a los grupos de <a href="/es/danza-adultos/">adultos</a>.</p>

<h2>en resumen</h2>
<p>Escucha antes de decidir, busca el motivo real, prueba un cambio de grupo, de estilo o de ritmo, y pacta un plazo corto. Si al final quiere dejarlo, que lo haga sintiendo que ha sido escuchado. Si quieres hablarlo con nosotros, llámanos al <a href="tel:+34934179886">934 17 98 86</a> o pásate por la escuela: lo vemos juntos.</p>
""",
        "faqs_es": [
            ("¿qué hago si mi hijo quiere dejar la danza?",
             "Primero, escuchar para entender el motivo real: una mala semana, el grupo, la agenda, los cambios del cuerpo o las ganas de hacer otra cosa. Después, probar algún cambio (de grupo, de estilo o de días) y pactar un plazo corto, como terminar el trimestre, antes de decidir."),
            ("¿tengo que obligarle a seguir hasta final de curso?",
             "Obligarle indefinidamente a disgusto no funciona. Sí que puede ser útil pactar un plazo corto, como terminar el trimestre, y después volver a hablarlo con calma."),
            ("¿se puede cambiar de estilo o de grupo a mitad de curso?",
             "Sí. En la escuela no hay permanencia: se puede cambiar de grupo o de estilo durante el curso, y también darse de baja sin penalización."),
            ("si lo deja, ¿habrá perdido el tiempo?",
             "No. La coordinación, el oído musical, la disciplina y la confianza que da la danza se quedan para siempre. Y muchas alumnas vuelven años después."),
        ],
    },

    {
        "slug": "extraescolar-de-dansa",
        "slug_es": "extraescolar-de-danza",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-11-09",
        "data_ca": "9 de novembre de 2026",
        "data_es": "9 de noviembre de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-extraescolar-dansa.jpg",
        "img": "blog-extraescolar-dansa.jpg",
        "img_alt": "Una motxilla d'escola i una bossa de dansa amb unes sabatilles de ballet penjades d'un penja-robes, al vestidor d'una escola de dansa, amb llum de tarda",
        "img_alt_es": "Una mochila de colegio y una bolsa de danza con unas zapatillas de ballet colgadas de un perchero, en el vestuario de una escuela de danza, con luz de tarde",
        "related_pagines": ["dansa-infantil", "horaris", "preus"],
        "related_posts": ["quantes-classes-dansa-setmana", "triar-estil-dansa-fill", "classe-de-prova-gratuita"],

        "title": "extraescolar de dansa a Barcelona: guia per a famílies · escola de dansa cristina colomé",
        "desc": "Vols apuntar el teu fill o filla a una extraescolar de dansa? Des de quina edat, a l'escola o en una escola de dansa, quants dies, horaris, preus i com començar. Guia de l'escola Cristina Colomé, Barcelona.",
        "h1": "extraescolar de dansa: guia per a famílies",
        "excerpt": "Des de quina edat, a l'escola o en una escola de dansa, quants dies a la setmana, horaris, preus i com començar, fins i tot amb el curs començat.",
        "intro": "La dansa és una de les extraescolars que més demanen els nens i les nenes, i també una de les que més dubtes generen a casa. Des de quina edat? On? Quants dies? Quant costa? Aquí tens les respostes, curtes i clares.",
        "cos": """
<p>Una bona extraescolar ha de complir tres coses: que li agradi, que encaixi amb l'horari de la família i que li aporti alguna cosa més enllà de passar l'estona. La dansa les compleix totes tres: treballa la coordinació, la postura i l'oïda musical, dona confiança i crea amistats que duren anys. En parlem a fons al post sobre els <a href="/blog/beneficis-dansa-nens/">beneficis de la dansa per als nens</a>.</p>

<h2>des de quina edat?</h2>
<p>Des dels <strong>3 anys</strong>, amb els grups d'iniciació a la dansa: música, joc i moviment, sense tècnica encara. Cap als 5 o 6 anys ja es pot començar un estil (clàssic, jazz, hip-hop…), i els grups juvenils continuen fins a l'adolescència. Si tens dubtes amb l'edat, mira <a href="/blog/a-quina-edat-comencar-dansa/">a quina edat es pot començar a ballar</a>.</p>

<h2>a l'escola o en una escola de dansa?</h2>
<p>Moltes escoles i AFA ofereixen dansa al migdia o en sortir de classe. És còmode, i per als més petits pot ser una bona primera presa de contacte. La diferència amb una escola de dansa és sobretot la <strong>continuïtat</strong>:</p>
<ul>
<li><strong>Professores especialitzades</strong> en cada estil, no una monitora per a tot.</li>
<li><strong>Grups per edat i nivell</strong>, que avancen curs rere curs.</li>
<li><strong>Sales preparades</strong> per a la dansa, insonoritzades, amb miralls i barres.</li>
<li><strong>Més estils per triar</strong> i la possibilitat de canviar-ne.</li>
<li><strong>Un festival de fi de curs</strong> en un teatre, que és el gran moment de l'any.</li>
</ul>
<p>Si la dansa li agrada de debò, una escola de dansa li permetrà créixer-hi. Si no saps quin estil triar, et pot ajudar la guia per <a href="/blog/triar-estil-dansa-fill/">triar l'estil de dansa del teu fill</a>.</p>

<h2>quants dies a la setmana?</h2>
<p>Per començar, <strong>un o dos dies</strong> és el més habitual i és suficient. Amb el temps, si s'hi engresca, es pot afegir un altre estil o un altre dia. Ho expliquem amb més detall a <a href="/blog/quantes-classes-dansa-setmana/">quantes classes de dansa a la setmana li convenen</a>.</p>

<h2>horaris: encaixa amb la tarda?</h2>
<p>A l'escola, les classes infantils són a la tarda, a partir de les 17 h, pensades perquè hi pugueu arribar en sortir de l'escola. Som al carrer de Craywinckel, a Sant Gervasi, a dos minuts de l'FGC Av. Tibidabo. Pots veure tots els grups a la pàgina d'<a href="/horaris/">horaris</a>.</p>

<h2>quant costa?</h2>
<p>Aquest curs, la quota de les classes infantils de 45 minuts va dels <strong>⟦m45.1⟧ €/mes</strong> (un dia a la setmana) als ⟦m45.4⟧ €/mes (quatre dies), amb opció de pagament trimestral, més la matrícula. Tots els preus són a la pàgina de <a href="/preus/">preus</a>. La primera classe és gratuïta, i no hi ha permanència.</p>

<h2>i si el curs ja ha començat?</h2>
<p>Cap problema: a la dansa s'hi pot entrar en qualsevol moment del curs, i els primers dies la professora l'ajuda a posar-se al dia. Ho expliquem a <a href="/blog/apuntar-se-amb-el-curs-comencat/">apuntar-se amb el curs començat</a>.</p>

<h2>com començar</h2>
<p>El millor és venir a fer una <a href="/blog/classe-de-prova-gratuita/">classe de prova gratuïta</a>: la professora veu quin grup li encaixa per edat i maduresa, i vosaltres decidiu amb calma. Per al primer dia n'hi ha prou amb roba còmoda; si vols saber què caldrà després, mira <a href="/blog/roba-dansa-que-portar/">quina roba portar a dansa</a>.</p>

<h2>en resum</h2>
<p>Des dels 3 anys, un o dos dies a la setmana per començar, a la tarda en sortir de l'escola, i amb una classe de prova abans de decidir. Si vols que t'ajudem a triar el grup, truca'ns al <a href="tel:+34934179886">934 17 98 86</a> o passa per l'escola.</p>
""",
        "faqs": [
            ("a partir de quina edat es pot fer extraescolar de dansa?",
             "Des dels 3 anys, amb els grups d'iniciació a la dansa. Cap als 5 o 6 anys ja es pot començar un estil, com el clàssic, el jazz o el hip-hop."),
            ("quants dies a la setmana és recomanable?",
             "Per començar, un o dos dies a la setmana. Si s'hi engresca, més endavant es pot afegir un altre dia o un altre estil."),
            ("quant costa una extraescolar de dansa?",
             "A l'escola Cristina Colomé, aquest curs la quota de les classes infantils de 45 minuts va dels ⟦m45.1⟧ €/mes (un dia a la setmana) als ⟦m45.4⟧ €/mes (quatre dies), amb opció trimestral i matrícula. La primera classe és gratuïta."),
            ("es pot començar a mig curs?",
             "Sí. Es pot entrar en qualsevol moment del curs, sense permanència, i abans es pot fer una classe de prova gratuïta."),
        ],

        "title_es": "extraescolar de danza en Barcelona: guía para familias · escola de dansa cristina colomé",
        "desc_es": "¿Quieres apuntar a tu hijo o hija a una extraescolar de danza? Desde qué edad, en el colegio o en una escuela de danza, cuántos días, horarios, precios y cómo empezar. Guía de la escuela Cristina Colomé, Barcelona.",
        "h1_es": "extraescolar de danza: guía para familias",
        "excerpt_es": "Desde qué edad, en el colegio o en una escuela de danza, cuántos días a la semana, horarios, precios y cómo empezar, incluso con el curso empezado.",
        "intro_es": "La danza es una de las extraescolares que más piden los niños y las niñas, y también una de las que más dudas generan en casa. ¿Desde qué edad? ¿Dónde? ¿Cuántos días? ¿Cuánto cuesta? Aquí tienes las respuestas, cortas y claras.",
        "cos_es": """
<p>Una buena extraescolar tiene que cumplir tres cosas: que le guste, que encaje con el horario de la familia y que le aporte algo más allá de pasar el rato. La danza las cumple las tres: trabaja la coordinación, la postura y el oído musical, da confianza y crea amistades que duran años. Lo contamos a fondo en el post sobre los <a href="/es/blog/beneficios-danza-ninos/">beneficios de la danza para los niños</a>.</p>

<h2>¿desde qué edad?</h2>
<p>Desde los <strong>3 años</strong>, con los grupos de iniciación a la danza: música, juego y movimiento, todavía sin técnica. Hacia los 5 o 6 años ya se puede empezar un estilo (clásico, jazz, hip-hop…), y los grupos juveniles continúan hasta la adolescencia. Si tienes dudas con la edad, mira <a href="/es/blog/a-que-edad-empezar-danza/">a qué edad se puede empezar a bailar</a>.</p>

<h2>¿en el colegio o en una escuela de danza?</h2>
<p>Muchos colegios y AFA ofrecen danza al mediodía o al salir de clase. Es cómodo, y para los más pequeños puede ser una buena primera toma de contacto. La diferencia con una escuela de danza es sobre todo la <strong>continuidad</strong>:</p>
<ul>
<li><strong>Profesoras especializadas</strong> en cada estilo, no una monitora para todo.</li>
<li><strong>Grupos por edad y nivel</strong>, que avanzan curso tras curso.</li>
<li><strong>Salas preparadas</strong> para la danza, insonorizadas, con espejos y barras.</li>
<li><strong>Más estilos para elegir</strong> y la posibilidad de cambiar.</li>
<li><strong>Un festival de fin de curso</strong> en un teatro, que es el gran momento del año.</li>
</ul>
<p>Si la danza le gusta de verdad, una escuela de danza le permitirá crecer en ella. Si no sabes qué estilo elegir, te puede ayudar la guía para <a href="/es/blog/elegir-estilo-danza-hijo/">elegir el estilo de danza de tu hijo</a>.</p>

<h2>¿cuántos días a la semana?</h2>
<p>Para empezar, <strong>uno o dos días</strong> es lo más habitual y es suficiente. Con el tiempo, si se engancha, se puede añadir otro estilo u otro día. Lo explicamos con más detalle en <a href="/es/blog/cuantas-clases-danza-semana/">cuántas clases de danza a la semana le convienen</a>.</p>

<h2>horarios: ¿encaja con la tarde?</h2>
<p>En la escuela, las clases infantiles son por la tarde, a partir de las 17 h, pensadas para que podáis llegar al salir del colegio. Estamos en la calle Craywinckel, en Sant Gervasi, a dos minutos del FGC Av. Tibidabo. Puedes ver todos los grupos en la página de <a href="/es/horarios/">horarios</a>.</p>

<h2>¿cuánto cuesta?</h2>
<p>Este curso, la cuota de las clases infantiles de 45 minutos va de los <strong>⟦m45.1⟧ €/mes</strong> (un día a la semana) a los ⟦m45.4⟧ €/mes (cuatro días), con opción de pago trimestral, más la matrícula. Todos los precios están en la página de <a href="/es/precios/">precios</a>. La primera clase es gratuita, y no hay permanencia.</p>

<h2>¿y si el curso ya ha empezado?</h2>
<p>Ningún problema: a la danza se puede entrar en cualquier momento del curso, y los primeros días la profesora le ayuda a ponerse al día. Lo explicamos en <a href="/es/blog/apuntarse-con-el-curso-empezado/">apuntarse con el curso empezado</a>.</p>

<h2>cómo empezar</h2>
<p>Lo mejor es venir a hacer una <a href="/es/blog/clase-de-prueba-gratuita/">clase de prueba gratuita</a>: la profesora ve qué grupo le encaja por edad y madurez, y vosotros decidís con calma. Para el primer día basta con ropa cómoda; si quieres saber qué hará falta después, mira <a href="/es/blog/ropa-danza-que-llevar/">qué ropa llevar a danza</a>.</p>

<h2>en resumen</h2>
<p>Desde los 3 años, uno o dos días a la semana para empezar, por la tarde al salir del colegio, y con una clase de prueba antes de decidir. Si quieres que te ayudemos a elegir el grupo, llámanos al <a href="tel:+34934179886">934 17 98 86</a> o pásate por la escuela.</p>
""",
        "faqs_es": [
            ("¿a partir de qué edad se puede hacer extraescolar de danza?",
             "Desde los 3 años, con los grupos de iniciación a la danza. Hacia los 5 o 6 años ya se puede empezar un estilo, como el clásico, el jazz o el hip-hop."),
            ("¿cuántos días a la semana es recomendable?",
             "Para empezar, uno o dos días a la semana. Si se engancha, más adelante se puede añadir otro día u otro estilo."),
            ("¿cuánto cuesta una extraescolar de danza?",
             "En la escuela Cristina Colomé, este curso la cuota de las clases infantiles de 45 minutos va de los ⟦m45.1⟧ €/mes (un día a la semana) a los ⟦m45.4⟧ €/mes (cuatro días), con opción trimestral y matrícula. La primera clase es gratuita."),
            ("¿se puede empezar a mitad de curso?",
             "Sí. Se puede entrar en cualquier momento del curso, sin permanencia, y antes se puede hacer una clase de prueba gratuita."),
        ],
    },

    {
        "slug": "regalar-dansa-per-nadal",
        "slug_es": "regalar-danza-por-navidad",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-11-19",
        "data_ca": "19 de novembre de 2026",
        "data_es": "19 de noviembre de 2026",
        "minuts": 4,
        "nom_wa": "dansa",
        "nom_wa_es": "danza",
        "og": "blog-regalar-dansa-nadal-2.jpg",
        "img": "blog-regalar-dansa-nadal-2.jpg",
        "img_alt": "Unes sabatilles de puntes rosades al costat d'una capsa de regal amb llaç vermell i un targetó de regal de l'escola que diu «Et regalo dansa!», sobre el banc de fusta del vestidor d'una escola de dansa, amb llumetes de Nadal al fons",
        "img_alt_es": "Unas zapatillas de puntas rosadas junto a una caja de regalo con lazo rojo y una tarjeta regalo de la escuela que dice «Et regalo dansa!», sobre el banco de madera del vestuario de una escuela de danza, con lucecitas de Navidad al fondo",
        "related_pagines": ["dansa-infantil", "dansa-adults", "preus"],
        "related_posts": ["classe-de-prova-gratuita", "apuntar-se-amb-el-curs-comencat", "comencar-dansa-adults"],
        "title": "regalar dansa per Nadal: classes de dansa a Barcelona · escola de dansa cristina colomé",
        "desc": "Vols regalar dansa aquest Nadal? Com regalar classes de dansa a un fill, a una filla o a un adult: la primera classe de prova gratuïta, el primer mes de quota o una classe particular. Escola Cristina Colomé, Barcelona.",
        "h1": "regalar dansa per Nadal",
        "excerpt": "Un regal que no ocupa lloc a l'armari: com regalar classes de dansa a un fill, a una filla o a un adult, i començar al gener.",
        "intro": "Si aquest Nadal busques un regal diferent, que no acabi oblidat en un calaix, la dansa és una bona idea. Serveix per a un nen de 3 anys, per a una adolescent i per a una persona adulta que sempre ho ha volgut provar. T'expliquem com regalar-la.",
        "cos": """
<p>El millor dels regals que es viuen és que duren. Una classe de dansa a la setmana vol dir música, moviment, amistats noves i una estona que és només seva. I ballar no té edat: a l'escola hi ha grups des dels 3 anys fins a adults.</p>

<h2>el primer regal: venir a provar-ho</h2>
<p>A l'escola, <strong>la primera classe és gratuïta</strong> i sense compromís. Per això, el regal pot començar amb una invitació: «el gener anem a provar dansa». Tria l'estil i el grup que li va bé, truca'ns i reservem la classe de prova per a després de festes. Si no saps quin estil triar, et pot ajudar la guia per <a href="/blog/triar-estil-dansa-fill/">triar l'estil de dansa del teu fill</a>, o la de <a href="/blog/comencar-dansa-adults/">començar a ballar de gran</a>.</p>

<h2>regalar el primer mes de classes</h2>
<p>Si després de la prova li agrada, el regal pot ser <strong>el primer mes de quota</strong>: el pagues tu i comença al gener amb el seu grup. La tarifa la marca la durada de la classe: aquest curs, un dia a la setmana costa <strong>⟦m45.1⟧ €/mes</strong> en les classes de 45 minuts i <strong>⟦m60.1⟧ €/mes</strong> en les d'1 hora. Els alumnes nous paguen també una matrícula de ⟦nova⟧ €, un sol cop. Tens totes les tarifes a la pàgina de <a href="/preus/">preus</a>.</p>
<p>No hi ha permanència, i es pot començar en qualsevol moment del curs: ho expliquem a <a href="/blog/apuntar-se-amb-el-curs-comencat/">apuntar-se a dansa amb el curs començat</a>.</p>

<h2>una classe particular</h2>
<p>Per a qui vol preparar una coreografia, posar-se al dia o simplement ballar amb tota l'atenció de la professora, també es pot regalar una <strong>classe particular</strong>. I si el regal és per a una celebració (un casament, un aniversari, un comiat), fem classes especials per preparar-la. Pregunta'ns-en el preu i els horaris.</p>

<h2>com ho fem</h2>
<ul>
<li><strong>Truca'ns o escriu-nos</strong> per WhatsApp i explica'ns per a qui és el regal: edat, estil i quins dies li anirien bé.</li>
<li>Et proposem <strong>el grup i l'horari</strong> i reservem la classe de prova per al gener.</li>
<li>El dia de Nadal, només cal donar-li la notícia. La resta, la fem a l'escola.</li>
</ul>
<h2>el targetó de regal</h2>
<p>Perquè el regal tingui alguna cosa per obrir, t'hem preparat <strong>sis targetons de regal</strong> per imprimir a casa. Tria el que més t'agradi:</p>
<a class="targeto-banner" href="/targeto-regal/"><img src="/assets/blog-targetons-regal.jpg" alt="Els targetons de regal de l'escola en ventall: un ren, icones de Nadal, muntanyes nevades, una corona i un arc amb boles" width="1600" height="900" loading="lazy"><span class="tb-text"><span class="tb-eti">dos per full A4</span><span class="tb-tit">Et regalo dansa!</span><span class="tb-boto">veure'ls tots →</span></span></a>
<div class="targeto-passos">
<div><b>1</b><span><strong>Imprimeix-lo</strong> a casa, en un full A4: n'hi caben dos.</span></div>
<div><b>2</b><span><strong>Retalla'l</strong> per la línia de punts i, si vols, doblega'l per la meitat.</span></div>
<div><b>3</b><span><strong>Escriu-hi</strong> per a qui és, de part de qui i quin regal li fas, i posa'l sota l'arbre.</span></div>
</div>
<p class="targeto-boto"><a class="boto boto-ple" href="/targeto-regal/">descarrega i imprimeix els targetons</a></p>
<p>Després, truca'ns i us reservem la classe per al gener.</p>
<p>Som al carrer de Craywinckel, a Sant Gervasi, a dos minuts de l'FGC Av. Tibidabo. Pots veure tots els grups a la pàgina d'<a href="/horaris/">horaris</a>.</p>
""",
        "faqs": [
            ("es poden regalar classes de dansa per Nadal?",
             "Sí. Pots regalar el primer mes de quota perquè comenci al gener, o una classe particular. I abans, la primera classe de prova és gratuïta."),
            ("quant costa regalar un mes de dansa?",
             "Aquest curs, un dia a la setmana costa ⟦m45.1⟧ €/mes en les classes de 45 minuts i ⟦m60.1⟧ €/mes en les d'1 hora. Els alumnes nous paguen també una matrícula de ⟦nova⟧ €."),
            ("i si no sé quin estil li agradarà?",
             "Per això la primera classe és gratuïta: la persona que rep el regal pot provar l'estil abans de començar, i si no li encaixa, en pot provar un altre."),
            ("a partir de quina edat es pot regalar dansa?",
             "Des dels 3 anys, amb els grups d'iniciació a la dansa, i fins a adults de qualsevol edat."),
        ],
        "title_es": "regalar danza por Navidad: clases de danza en Barcelona · escola de dansa cristina colomé",
        "desc_es": "¿Quieres regalar danza esta Navidad? Cómo regalar clases de danza a un hijo, a una hija o a un adulto: la primera clase de prueba gratuita, el primer mes de cuota o una clase particular. Escuela Cristina Colomé, Barcelona.",
        "h1_es": "regalar danza por Navidad",
        "excerpt_es": "Un regalo que no ocupa sitio en el armario: cómo regalar clases de danza a un hijo, a una hija o a un adulto, y empezar en enero.",
        "intro_es": "Si esta Navidad buscas un regalo diferente, que no acabe olvidado en un cajón, la danza es una buena idea. Sirve para un niño de 3 años, para una adolescente y para una persona adulta que siempre lo ha querido probar. Te contamos cómo regalarla.",
        "cos_es": """
<p>Lo mejor de los regalos que se viven es que duran. Una clase de danza a la semana es música, movimiento, amistades nuevas y un rato que es solo suyo. Y bailar no tiene edad: en la escuela hay grupos desde los 3 años hasta adultos.</p>

<h2>el primer regalo: venir a probarlo</h2>
<p>En la escuela, <strong>la primera clase es gratuita</strong> y sin compromiso. Por eso, el regalo puede empezar con una invitación: «en enero vamos a probar danza». Elige el estilo y el grupo que le va bien, llámanos y reservamos la clase de prueba para después de fiestas. Si no sabes qué estilo elegir, te puede ayudar la guía para <a href="/es/blog/elegir-estilo-danza-hijo/">elegir el estilo de danza de tu hijo</a>, o la de <a href="/es/blog/empezar-danza-adultos/">empezar a bailar de mayor</a>.</p>

<h2>regalar el primer mes de clases</h2>
<p>Si después de la prueba le gusta, el regalo puede ser <strong>el primer mes de cuota</strong>: lo pagas tú y empieza en enero con su grupo. La tarifa la marca la duración de la clase: este curso, un día a la semana cuesta <strong>⟦m45.1⟧ €/mes</strong> en las clases de 45 minutos y <strong>⟦m60.1⟧ €/mes</strong> en las de 1 hora. Los alumnos nuevos pagan también una matrícula de ⟦nova⟧ €, una sola vez. Tienes todas las tarifas en la página de <a href="/es/precios/">precios</a>.</p>
<p>No hay permanencia, y se puede empezar en cualquier momento del curso: lo explicamos en <a href="/es/blog/apuntarse-con-el-curso-empezado/">apuntarse a danza con el curso empezado</a>.</p>

<h2>una clase particular</h2>
<p>Para quien quiere preparar una coreografía, ponerse al día o simplemente bailar con toda la atención de la profesora, también se puede regalar una <strong>clase particular</strong>. Y si el regalo es para una celebración (una boda, un cumpleaños, una despedida), hacemos clases especiales para prepararla. Pregúntanos el precio y los horarios.</p>

<h2>cómo lo hacemos</h2>
<ul>
<li><strong>Llámanos o escríbenos</strong> por WhatsApp y cuéntanos para quién es el regalo: edad, estilo y qué días le irían bien.</li>
<li>Te proponemos <strong>el grupo y el horario</strong> y reservamos la clase de prueba para enero.</li>
<li>El día de Navidad, solo hay que darle la noticia. El resto, lo hacemos en la escuela.</li>
</ul>
<h2>la tarjeta regalo</h2>
<p>Para que el regalo tenga algo que abrir, te hemos preparado <strong>seis tarjetas regalo</strong> para imprimir en casa. Elige la que más te guste:</p>
<a class="targeto-banner" href="/es/tarjeta-regalo/"><img src="/assets/blog-tarjetas-regalo.jpg" alt="Las tarjetas regalo de la escuela en abanico: un reno, iconos de Navidad, montañas nevadas, una corona y un arco con bolas" width="1600" height="900" loading="lazy"><span class="tb-text"><span class="tb-eti">dos por hoja A4</span><span class="tb-tit">Te regalo ¡danza!</span><span class="tb-boto">verlas todas →</span></span></a>
<div class="targeto-passos">
<div><b>1</b><span><strong>Imprímela</strong> en casa, en una hoja A4: caben dos.</span></div>
<div><b>2</b><span><strong>Recórtala</strong> por la línea de puntos y, si quieres, dóblala por la mitad.</span></div>
<div><b>3</b><span><strong>Escribe</strong> para quién es, de parte de quién y qué regalo le haces, y ponla bajo el árbol.</span></div>
</div>
<p class="targeto-boto"><a class="boto boto-ple" href="/es/tarjeta-regalo/">descarga e imprime las tarjetas</a></p>
<p>Después, llámanos y os reservamos la clase para enero.</p>
<p>Estamos en la calle Craywinckel, en Sant Gervasi, a dos minutos del FGC Av. Tibidabo. Puedes ver todos los grupos en la página de <a href="/es/horarios/">horarios</a>.</p>
""",
        "faqs_es": [
            ("¿se pueden regalar clases de danza por Navidad?",
             "Sí. Puedes regalar el primer mes de cuota para que empiece en enero, o una clase particular. Y antes, la primera clase de prueba es gratuita."),
            ("¿cuánto cuesta regalar un mes de danza?",
             "Este curso, un día a la semana cuesta ⟦m45.1⟧ €/mes en las clases de 45 minutos y ⟦m60.1⟧ €/mes en las de 1 hora. Los alumnos nuevos pagan también una matrícula de ⟦nova⟧ €."),
            ("¿y si no sé qué estilo le gustará?",
             "Para eso la primera clase es gratuita: la persona que recibe el regalo puede probar el estilo antes de empezar, y si no le encaja, puede probar otro."),
            ("¿a partir de qué edad se puede regalar danza?",
             "Desde los 3 años, con los grupos de iniciación a la danza, y hasta adultos de cualquier edad."),
        ],
    },
    {
        "slug": "quin-estil-de-dansa-triar-gener",
        "slug_es": "que-estilo-de-baile-elegir-enero",
        "categoria": "començar",
        "categoria_es": "empezar",
        "data": "2026-12-01",
        "data_ca": "1 de desembre de 2026",
        "data_es": "1 de diciembre de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "baile",
        "og": "blog-graella-gener.jpg",
        "img": "blog-graella-gener.jpg",
        "img_alt": "La graella d'horaris de les classes, amb blocs granat, rosa i gris, penjada a la paret del passadís de l'escola al costat d'un calendari d'hivern, amb la llum de la tarda",
        "img_alt_es": "El horario de las clases, con bloques granate, rosa y gris, colgado en la pared del pasillo de la escuela junto a un calendario de invierno, con la luz de la tarde",
        "related_pagines": ["dansa-infantil", "dansa-adults", "horaris"],
        "related_posts": ["triar-estil-dansa-fill", "comencar-dansa-adults", "classe-de-prova-gratuita"],
        "title": "classes de dansa a Barcelona: quin estil triar al gener · escola de dansa cristina colomé",
        "desc": "Vols començar a ballar al gener? Guia dels estils de dansa per a nens, joves i adults a Barcelona: clàssic, jazz, contemporani, hip-hop, k-pop, claqué, dansa oriental i més.",
        "h1": "quin estil de dansa triar per començar al gener",
        "excerpt": "Gener és un bon moment per començar a ballar. Et presentem tots els estils de l'escola, per a nens, joves i adults, perquè triïs el teu.",
        "intro": "Després de festes arriba el moment dels bons propòsits, i ballar és dels que s'aguanten: és exercici, és música i és una estona per a tu. Si no saps per on començar, aquí tens tots els estils de l'escola, explicats en poques línies i separats per edats.",
        "cos": """
<p>Abans de res, una bona notícia: <strong>a la dansa s'hi pot entrar al gener</strong>. Els grups ja estan rodats però acullen alumnes nous tot el curs, i les professores adapten la classe perquè qui arriba es posi al dia sense presses. Ho expliquem a <a href="/blog/apuntar-se-amb-el-curs-comencat/">apuntar-se a dansa amb el curs començat</a>.</p>

<h2>per als més petits (des dels 3 anys)</h2>
<p><strong><a href="/dansa-infantil/">Iniciació a la dansa</a></strong>: és la porta d'entrada. Jocs, música i moviment per descobrir el cos, el ritme i l'espai. Cap als 5 o 6 anys ja poden triar un estil, i si dubteu, us pot ajudar la guia per <a href="/blog/triar-estil-dansa-fill/">triar l'estil de dansa del teu fill</a>.</p>

<h2>els estils de base: per a nens, joves i adults</h2>
<ul>
<li><strong><a href="/ballet-classic/">Clàssic</a></strong>: la tècnica que sosté totes les altres. Postura, força, elegància i disciplina. Hi ha grups des d'infantils fins a adults, i qui vol pot preparar els exàmens de la Royal Academy of Dance.</li>
<li><strong><a href="/jazz/">Jazz</a></strong>: energia, girs i coreografies amb música actual. Molt bo per agafar desimboltura i passar-s'ho bé des del primer dia.</li>
<li><strong><a href="/dansa-contemporania/">Contemporani</a></strong>: més lliure i expressiu, treballa el terra, la respiració i la creativitat. Si dubtes entre aquest i el clàssic, llegeix <a href="/blog/classic-o-contemporani/">clàssic o contemporani?</a></li>
<li><strong><a href="/hip-hop/">Hip-hop</a></strong>: dansa urbana, ritme i actitud. Agrada molt als nens i adolescents, i també tenim grup d'adults.</li>
</ul>

<h2>per als que volen ballar el que sona</h2>
<ul>
<li><strong><a href="/k-pop-heels/">K-pop</a></strong>: les coreografies dels grups coreans que els nens i adolescents veuen a les xarxes, apreses pas a pas.</li>
<li><strong><a href="/k-pop-heels/">Heels</a></strong>: per a adults, coreografies amb talons que treballen la seguretat, la presència i l'estil.</li>
</ul>

<h2>estils amb personalitat pròpia</h2>
<ul>
<li><strong><a href="/claque/">Claqué</a></strong>: el ball que també és música, perquè els peus fan ritme. El fem en grups d'adults i és molt bo per a la memòria i la coordinació. Si t'hi animes, mira <a href="/blog/claque-adults-primera-classe/">què cal saber abans de la primera classe</a>.</li>
<li><strong><a href="/dansa-oriental/">Dansa oriental</a></strong>: força, control i elegància, per a joves i adults.</li>
<li><strong><a href="/ball-espanyol/">Espanyol</a></strong>: el braceig, el caràcter i la música de la tradició espanyola.</li>
</ul>

<h2>per moure't i trobar-te bé</h2>
<p>Si el que busques és fer exercici amb música, sense pensar en la tècnica, tens la <strong><a href="/cos-benestar/">zumba</a></strong> i el <strong><a href="/fit-dance/">fit dance</a></strong>: suar, riure i sortir de classe amb energia. No cal cap experiència.</p>

<h2>per als joves que ho volen tot</h2>
<p>La <strong><a href="/formacio-escenica/">formació escènica</a></strong> és el pack dels divendres per als joves que volen anar més enllà: jazz, contemporani, hip-hop i dansa del ventre, en una sola tarda.</p>

<h2>i ara, com ho triem?</h2>
<ul>
<li><strong>Pensa què t'agrada escoltar</strong>: la música és la millor pista. Si et mous amb el pop i el reggaeton, hip-hop o k-pop; si t'emociona la música clàssica, clàssic o contemporani.</li>
<li><strong>Pensa què en vols treure</strong>: tècnica i disciplina, expressió, exercici o desconnectar.</li>
<li><strong>Prova-ho</strong>: <a href="/blog/classe-de-prova-gratuita/">la primera classe és gratuïta</a>, i si l'estil no t'encaixa, en pots provar un altre.</li>
</ul>
<p>Truca'ns o escriu-nos per WhatsApp, explica'ns l'edat i quins dies et van bé, i et reservem la classe de prova per al gener. Pots veure tots els grups a la pàgina d'<a href="/horaris/">horaris</a> i les quotes a <a href="/preus/">preus</a>: aquest curs, un dia a la setmana va dels <strong>⟦m45.1⟧ €/mes</strong> (classes de 45 minuts) als <strong>⟦m60.1⟧ €/mes</strong> (classes d'1 hora).</p>
<p>Som al carrer de Craywinckel, a Sant Gervasi, a dos minuts de l'FGC Av. Tibidabo.</p>
""",
        "faqs": [
            ("es pot començar a ballar al gener?",
             "Sí. Els grups acullen alumnes nous durant tot el curs, sense permanència, i abans pots fer una classe de prova gratuïta."),
            ("quin estil de dansa és millor per començar?",
             "Depèn de l'edat i del que t'agradi. Els més petits comencen amb iniciació a la dansa; després, el clàssic dona la base tècnica, el jazz i el hip-hop són molt engrescadors, i la zumba i el fit dance són per fer exercici amb música."),
            ("puc començar de zero si soc adult?",
             "Sí. Hi ha grups d'adults de clàssic, contemporani, jazz, hip-hop, claqué, dansa oriental i heels, també per a qui no ha ballat mai."),
            ("quant costen les classes de dansa?",
             "Aquest curs, un dia a la setmana costa ⟦m45.1⟧ €/mes en les classes de 45 minuts i ⟦m60.1⟧ €/mes en les d'1 hora. Els alumnes nous paguen també una matrícula de ⟦nova⟧ €. La primera classe és gratuïta."),
        ],
        "title_es": "clases de baile en Barcelona: qué estilo elegir en enero · escola de dansa cristina colomé",
        "desc_es": "¿Quieres empezar a bailar en enero? Guía de los estilos de baile para niños, jóvenes y adultos en Barcelona: clásico, jazz, contemporáneo, hip-hop, k-pop, claqué y más.",
        "h1_es": "qué estilo de baile elegir para empezar en enero",
        "excerpt_es": "Enero es un buen momento para empezar a bailar. Te presentamos todos los estilos de la escuela, para niños, jóvenes y adultos, para que elijas el tuyo.",
        "intro_es": "Después de fiestas llega el momento de los buenos propósitos, y bailar es de los que se mantienen: es ejercicio, es música y es un rato para ti. Si no sabes por dónde empezar, aquí tienes todos los estilos de nuestra academia de baile, explicados en pocas líneas y separados por edades.",
        "cos_es": """
<p>Antes de nada, una buena noticia: <strong>a las clases de baile se puede entrar en enero</strong>. Los grupos ya están rodados pero acogen alumnos nuevos todo el curso, y las profesoras adaptan la clase para que quien llega se ponga al día sin prisas. Lo explicamos en <a href="/es/blog/apuntarse-con-el-curso-empezado/">apuntarse a danza con el curso empezado</a>.</p>

<h2>para los más pequeños (desde los 3 años)</h2>
<p><strong><a href="/es/danza-infantil/">Iniciación a la danza</a></strong>: es la puerta de entrada. Juegos, música y movimiento para descubrir el cuerpo, el ritmo y el espacio. Hacia los 5 o 6 años ya pueden elegir un estilo, y si dudáis, os puede ayudar la guía para <a href="/es/blog/elegir-estilo-danza-hijo/">elegir el estilo de danza de tu hijo</a>.</p>

<h2>los estilos de base: para niños, jóvenes y adultos</h2>
<ul>
<li><strong><a href="/es/ballet-clasico/">Clásico</a></strong>: la técnica que sostiene todas las demás. Postura, fuerza, elegancia y disciplina. Hay grupos desde infantiles hasta adultos, y quien quiere puede preparar los exámenes de la Royal Academy of Dance.</li>
<li><strong><a href="/es/jazz/">Jazz</a></strong>: energía, giros y coreografías con música actual. Muy bueno para ganar soltura y pasarlo bien desde el primer día.</li>
<li><strong><a href="/es/danza-contemporanea/">Contemporáneo</a></strong>: más libre y expresivo, trabaja el suelo, la respiración y la creatividad. Si dudas entre este y el clásico, lee <a href="/es/blog/clasico-o-contemporaneo/">¿clásico o contemporáneo?</a></li>
<li><strong><a href="/es/hip-hop/">Hip-hop</a></strong>: baile urbano, ritmo y actitud. Gusta mucho a niños y adolescentes, y también tenemos grupo de adultos.</li>
</ul>

<h2>para los que quieren bailar lo que suena</h2>
<ul>
<li><strong><a href="/es/k-pop-heels/">K-pop</a></strong>: las coreografías de los grupos coreanos que los niños y adolescentes ven en las redes, aprendidas paso a paso.</li>
<li><strong><a href="/es/k-pop-heels/">Heels</a></strong>: para adultos, coreografías con tacones que trabajan la seguridad, la presencia y el estilo.</li>
</ul>

<h2>estilos con personalidad propia</h2>
<ul>
<li><strong><a href="/es/claque/">Claqué</a></strong>: el baile que también es música, porque los pies hacen ritmo. Lo hacemos en grupos de adultos y es muy bueno para la memoria y la coordinación. Si te animas, mira <a href="/es/blog/claque-adultos-primera-clase/">qué saber antes de la primera clase</a>.</li>
<li><strong><a href="/es/danza-oriental/">Danza oriental</a></strong>: fuerza, control y elegancia, para jóvenes y adultos.</li>
<li><strong><a href="/es/baile-espanol/">Español</a></strong>: el braceo, el carácter y la música de la tradición española.</li>
</ul>

<h2>para moverte y sentirte bien</h2>
<p>Si lo que buscas es hacer ejercicio con música, sin pensar en la técnica, tienes la <strong><a href="/es/cuerpo-bienestar/">zumba</a></strong> y el <strong><a href="/es/fit-dance/">fit dance</a></strong>: sudar, reír y salir de clase con energía. No hace falta experiencia.</p>

<h2>para los jóvenes que lo quieren todo</h2>
<p>La <strong><a href="/es/formacion-escenica/">formación escénica</a></strong> es el pack de los viernes para los jóvenes que quieren ir más allá: jazz, contemporáneo, hip-hop y danza del vientre, en una sola tarde.</p>

<h2>y ahora, ¿cómo elegimos?</h2>
<ul>
<li><strong>Piensa qué te gusta escuchar</strong>: la música es la mejor pista. Si te mueves con el pop y el reguetón, hip-hop o k-pop; si te emociona la música clásica, clásico o contemporáneo.</li>
<li><strong>Piensa qué quieres sacar</strong>: técnica y disciplina, expresión, ejercicio o desconectar.</li>
<li><strong>Pruébalo</strong>: <a href="/es/blog/clase-de-prueba-gratuita/">la primera clase es gratuita</a>, y si el estilo no te encaja, puedes probar otro.</li>
</ul>
<p>Llámanos o escríbenos por WhatsApp, cuéntanos la edad y qué días te van bien, y te reservamos la clase de prueba para enero. Puedes ver todos los grupos en la página de <a href="/es/horarios/">horarios</a> y las cuotas en <a href="/es/precios/">precios</a>: este curso, un día a la semana va de los <strong>⟦m45.1⟧ €/mes</strong> (clases de 45 minutos) a los <strong>⟦m60.1⟧ €/mes</strong> (clases de 1 hora).</p>
<p>Estamos en la calle Craywinckel, en Sant Gervasi, a dos minutos del FGC Av. Tibidabo.</p>
""",
        "faqs_es": [
            ("¿se puede empezar a bailar en enero?",
             "Sí. Los grupos acogen alumnos nuevos durante todo el curso, sin permanencia, y antes puedes hacer una clase de prueba gratuita."),
            ("¿qué estilo de baile es mejor para empezar?",
             "Depende de la edad y de lo que te guste. Los más pequeños empiezan con iniciación a la danza; después, el clásico da la base técnica, el jazz y el hip-hop son muy motivadores, y la zumba y el fit dance son para hacer ejercicio con música."),
            ("¿puedo empezar desde cero si soy adulto?",
             "Sí. Hay grupos de adultos de clásico, contemporáneo, jazz, hip-hop, claqué, danza oriental y heels, también para quien no ha bailado nunca."),
            ("¿cuánto cuestan las clases de baile?",
             "Este curso, un día a la semana cuesta ⟦m45.1⟧ €/mes en las clases de 45 minutos y ⟦m60.1⟧ €/mes en las de 1 hora. Los alumnos nuevos pagan también una matrícula de ⟦nova⟧ €. La primera clase es gratuita."),
        ],
    },
    {
        "slug": "el-trencanous-ballet-de-nadal",
        "slug_es": "el-cascanueces-ballet-de-navidad",
        "categoria": "famílies",
        "categoria_es": "familias",
        "data": "2026-12-13",
        "data_ca": "13 de desembre de 2026",
        "data_es": "13 de diciembre de 2026",
        "minuts": 5,
        "nom_wa": "dansa",
        "nom_wa_es": "baile",
        "og": "blog-trencanous.jpg",
        "img": "blog-trencanous.jpg",
        "img_alt": "La recepció de l'escola per Nadal: un trencanous de fusta sobre el taulell, una garlanda de pi amb llumetes i, a la paret, el suro amb la graella de classes de colors",
        "img_alt_es": "La recepción de la escuela en Navidad: un cascanueces de madera sobre el mostrador, una guirnalda de pino con lucecitas y, en la pared, el corcho con el horario de clases de colores",
        "related_pagines": ["ballet-classic", "dansa-infantil", "ball-espanyol"],
        "related_posts": ["examens-rad-ballet", "musica-a-les-classes", "ballar-en-familia"],
        "title": "el trencanous, el ballet de nadal · cristina colomé",
        "desc": "Què explica El Trencanous, qui el va crear, quines danses té i per què es balla cada Nadal. I què hi descobreix un nen o una nena que fa ballet.",
        "h1": "el trencanous: per què és el ballet de Nadal",
        "excerpt": "La nit de Nadal, una joguina que cobra vida i un viatge al país dels dolços. T'expliquem la història d'El Trencanous i per què és el ballet que més es balla al desembre.",
        "intro": "Cada desembre, als teatres de mig món, s'aixeca el teló amb la mateixa història: una nena, un trencanous de fusta i una nit de Nadal màgica. El Trencanous és, per a molts nens i nenes, el primer ballet que veuen, i per a molts ballarins, el primer que ballen dalt d'un escenari. T'expliquem d'on ve i què s'hi pot mirar.",
        "cos": """
<h2>la història, en poques línies</h2>
<p>És la nit de Nadal a casa de la família Stahlbaum. Entre els convidats hi ha el padrí Drosselmeyer, un home misteriós que fabrica joguines, i que regala a la petita <strong>Clara</strong> un trencanous de fusta amb forma de soldat. A mitjanit, quan tothom dorm, l'arbre creix, les joguines cobren vida i el Trencanous lidera els soldadets en una batalla contra el <strong>Rei dels Ratolins</strong>. Clara l'ajuda a guanyar i el Trencanous es converteix en un príncep, que se l'endú en un viatge per un bosc nevat fins al <strong>país dels dolços</strong>, on la reben amb una festa de danses.</p>

<h2>qui el va crear</h2>
<p>La música és de <strong>Piotr Ilitx Txaikovski</strong>, el mateix compositor d'<em>El llac dels cignes</em> i <em>La bella dorment</em>. La coreografia original la van fer <strong>Marius Petipa</strong> i <strong>Lev Ivanov</strong>, i el ballet es va estrenar el 1892 al Teatre Mariinski de Sant Petersburg. La història ve d'un conte d'E. T. A. Hoffmann, en la versió més dolça que en va fer Alexandre Dumas.</p>
<p>Curiosament, l'estrena no va ser un gran èxit. La fama de Nadal li va arribar molts anys després, sobretot als Estats Units, a partir de les versions de mitjan segle XX. Avui és el ballet que més es representa al món, i moltes companyies el programen cada desembre.</p>

<h2>les danses que segur que coneixes</h2>
<p>Encara que no hagis vist mai el ballet, n'has sentit la música en anuncis, pel·lícules i nadales. Algunes peces que val la pena reconèixer:</p>
<ul>
<li><strong>La dansa de la Fada de Sucre</strong>: la música amb aquell so de campanetes, que fa un instrument que llavors era nou, la celesta. És un dels solos més delicats del repertori clàssic.</li>
<li><strong>El vals dels flocs de neu</strong>: un grup de ballarines que s'arremolinen com la neu que cau. Moltes escoles i companyies el ballen amb alumnes joves.</li>
<li><strong>El vals de les flors</strong>: potser la música més coneguda de tot el ballet.</li>
<li><strong>Les danses del país dels dolços</strong>: la xocolata (dansa espanyola), el cafè (àrab), el te (xinesa), el trepak (russa) i els pastorets de massapà. Són <strong>danses de caràcter</strong>: cadascuna mostra un estil diferent, amb un ritme i una manera de moure els braços propis.</li>
</ul>

<h2>què hi descobreix un nen o una nena que fa ballet</h2>
<p>Veure El Trencanous quan ja fas classe és tot un altre espectacle. De sobte reconeixes les posicions, els salts i els girs que treballes a la barra, i entens per què la professora insisteix tant en els peus o en els braços. Algunes coses en què es pot fixar:</p>
<ul>
<li><strong>La tècnica clàssica</strong> en estat pur: els passos que es treballen a les classes de <a href="/ballet-classic/">ballet clàssic</a>, de les posicions bàsiques a les puntes. Si us pregunteu quan arriben les puntes, ho expliquem a <a href="/blog/a-quina-edat-puntes-ballet/">a quina edat es posen les puntes</a>.</li>
<li><strong>La música que mana</strong>: cada pas va amb la música, i Txaikovski la va escriure pensant en la dansa. És el que treballem quan parlem de <a href="/blog/musica-a-les-classes/">la música a les classes</a>.</li>
<li><strong>Les danses de caràcter</strong>: la dansa espanyola del segon acte té molt a veure amb el que es fa a <a href="/ball-espanyol/">ball espanyol</a>: braceig, actitud i ritme.</li>
<li><strong>Els nens i nenes a l'escenari</strong>: en moltes versions, els convidats de la festa i els soldadets els ballen alumnes d'escola de dansa. És una manera de veure que el ballet també és cosa de criatures.</li>
</ul>

<h2>com gaudir-lo en família aquest Nadal</h2>
<ul>
<li><strong>Escolteu-lo a casa</strong>: poseu la suite d'El Trencanous mentre guarniu l'arbre i proveu d'endevinar quina dansa és cada peça. Als més petits els encanta moure's com flocs de neu o com soldadets.</li>
<li><strong>Mireu-lo</strong>: aquests dies hi ha funcions en molts teatres i cinemes, i també versions gravades de grans companyies. Per als petits, el primer acte és el més fàcil de seguir.</li>
<li><strong>Expliqueu la història abans</strong>: el ballet no té paraules, i saber què passarà ajuda a no perdre el fil.</li>
</ul>
<p>Si després del Trencanous a casa algú vol provar-ho, al gener es pot començar: hi ha grups d'<a href="/dansa-infantil/">iniciació a la dansa</a> des dels 3 anys i de clàssic per a totes les edats, també adults, i <a href="/blog/classe-de-prova-gratuita/">la primera classe és gratuïta</a>. Mireu els grups a <a href="/horaris/">horaris</a> i escriviu-nos per WhatsApp per reservar-la.</p>
""",
        "faqs": [
            ("de què va El Trencanous?",
             "Explica la nit de Nadal de la Clara, que rep de regal un trencanous de fusta. A mitjanit les joguines cobren vida, el Trencanous venç el Rei dels Ratolins, es converteix en príncep i porta la Clara al país dels dolços, on la reben amb danses."),
            ("qui va compondre la música d'El Trencanous?",
             "Piotr Ilitx Txaikovski. La coreografia original és de Marius Petipa i Lev Ivanov, i es va estrenar el 1892 al Teatre Mariinski de Sant Petersburg."),
            ("per què El Trencanous es balla per Nadal?",
             "Perquè la història passa la nit de Nadal. La tradició de programar-lo cada desembre es va estendre sobretot a partir de mitjan segle XX, i avui és el ballet que més es representa al món."),
            ("a partir de quina edat es pot veure El Trencanous?",
             "Molts nens i nenes el gaudeixen a partir dels 4 o 5 anys, sobretot si abans els expliqueu la història. Per als més petits, el primer acte és el més fàcil de seguir."),
        ],
        "title_es": "el cascanueces, el ballet de navidad · cristina colomé",
        "desc_es": "Qué cuenta El Cascanueces, quién lo creó, qué danzas tiene y por qué se baila cada Navidad. Y qué descubre en él un niño o una niña que hace ballet.",
        "h1_es": "el cascanueces: por qué es el ballet de Navidad",
        "excerpt_es": "La noche de Navidad, un juguete que cobra vida y un viaje al país de los dulces. Te contamos la historia de El Cascanueces y por qué es el ballet que más se baila en diciembre.",
        "intro_es": "Cada diciembre, en los teatros de medio mundo, se levanta el telón con la misma historia: una niña, un cascanueces de madera y una noche de Navidad mágica. El Cascanueces es, para muchos niños y niñas, el primer ballet que ven, y para muchos bailarines, el primero que bailan sobre un escenario. Te contamos de dónde viene y qué se puede mirar en él.",
        "cos_es": """
<h2>la historia, en pocas líneas</h2>
<p>Es la noche de Navidad en casa de la familia Stahlbaum. Entre los invitados está el padrino Drosselmeyer, un hombre misterioso que fabrica juguetes, y que regala a la pequeña <strong>Clara</strong> un cascanueces de madera con forma de soldado. A medianoche, cuando todos duermen, el árbol crece, los juguetes cobran vida y el Cascanueces lidera a los soldaditos en una batalla contra el <strong>Rey de los Ratones</strong>. Clara le ayuda a ganar y el Cascanueces se convierte en un príncipe, que se la lleva de viaje por un bosque nevado hasta el <strong>país de los dulces</strong>, donde la reciben con una fiesta de danzas.</p>

<h2>quién lo creó</h2>
<p>La música es de <strong>Piotr Ilich Chaikovski</strong>, el mismo compositor de <em>El lago de los cisnes</em> y <em>La bella durmiente</em>. La coreografía original la hicieron <strong>Marius Petipa</strong> y <strong>Lev Ivanov</strong>, y el ballet se estrenó en 1892 en el Teatro Mariinski de San Petersburgo. La historia viene de un cuento de E. T. A. Hoffmann, en la versión más dulce que hizo Alejandro Dumas.</p>
<p>Curiosamente, el estreno no fue un gran éxito. La fama navideña le llegó muchos años después, sobre todo en Estados Unidos, a partir de las versiones de mediados del siglo XX. Hoy es el ballet que más se representa en el mundo, y muchas compañías lo programan cada diciembre.</p>

<h2>las danzas que seguro que conoces</h2>
<p>Aunque no hayas visto nunca el ballet, has oído su música en anuncios, películas y villancicos. Algunas piezas que vale la pena reconocer:</p>
<ul>
<li><strong>La danza del Hada de Azúcar</strong>: la música con ese sonido de campanitas, que hace un instrumento que entonces era nuevo, la celesta. Es uno de los solos más delicados del repertorio clásico.</li>
<li><strong>El vals de los copos de nieve</strong>: un grupo de bailarinas que se arremolinan como la nieve que cae. Muchas escuelas y compañías lo bailan con alumnos jóvenes.</li>
<li><strong>El vals de las flores</strong>: quizá la música más conocida de todo el ballet.</li>
<li><strong>Las danzas del país de los dulces</strong>: el chocolate (danza española), el café (árabe), el té (china), el trepak (rusa) y los pastorcillos de mazapán. Son <strong>danzas de carácter</strong>: cada una muestra un estilo distinto, con un ritmo y una manera de mover los brazos propios.</li>
</ul>

<h2>qué descubre un niño o una niña que hace ballet</h2>
<p>Ver El Cascanueces cuando ya vas a clase es otro espectáculo. De repente reconoces las posiciones, los saltos y los giros que trabajas en la barra, y entiendes por qué la profesora insiste tanto en los pies o en los brazos. Algunas cosas en las que fijarse:</p>
<ul>
<li><strong>La técnica clásica</strong> en estado puro: los pasos que se trabajan en las clases de <a href="/es/ballet-clasico/">ballet clásico</a>, de las posiciones básicas a las puntas. Si os preguntáis cuándo llegan las puntas, lo explicamos en <a href="/es/blog/a-que-edad-puntas-ballet/">a qué edad se ponen las puntas</a>.</li>
<li><strong>La música manda</strong>: cada paso va con la música, y Chaikovski la escribió pensando en la danza. Es lo que trabajamos cuando hablamos de <a href="/es/blog/musica-en-las-clases/">la música en las clases</a>.</li>
<li><strong>Las danzas de carácter</strong>: la danza española del segundo acto tiene mucho que ver con lo que se hace en <a href="/es/baile-espanol/">baile español</a>: braceo, actitud y ritmo.</li>
<li><strong>Los niños y niñas en el escenario</strong>: en muchas versiones, los invitados de la fiesta y los soldaditos los bailan alumnos de escuela de danza. Es una manera de ver que el ballet también es cosa de niños.</li>
</ul>

<h2>cómo disfrutarlo en familia esta Navidad</h2>
<ul>
<li><strong>Escuchadlo en casa</strong>: poned la suite de El Cascanueces mientras decoráis el árbol y probad a adivinar qué danza es cada pieza. A los más pequeños les encanta moverse como copos de nieve o como soldaditos.</li>
<li><strong>Miradlo</strong>: estos días hay funciones en muchos teatros y cines, y también versiones grabadas de grandes compañías. Para los pequeños, el primer acto es el más fácil de seguir.</li>
<li><strong>Contad la historia antes</strong>: el ballet no tiene palabras, y saber qué pasará ayuda a no perder el hilo.</li>
</ul>
<p>Si después del Cascanueces en casa alguien quiere probarlo, en enero se puede empezar: hay grupos de <a href="/es/danza-infantil/">iniciación a la danza</a> desde los 3 años y de clásico para todas las edades, también adultos, y <a href="/es/blog/clase-de-prueba-gratuita/">la primera clase es gratuita</a>. Mirad los grupos en <a href="/es/horarios/">horarios</a> y escribidnos por WhatsApp para reservarla.</p>
""",
        "faqs_es": [
            ("¿de qué va El Cascanueces?",
             "Cuenta la noche de Navidad de Clara, que recibe de regalo un cascanueces de madera. A medianoche los juguetes cobran vida, el Cascanueces vence al Rey de los Ratones, se convierte en príncipe y lleva a Clara al país de los dulces, donde la reciben con danzas."),
            ("¿quién compuso la música de El Cascanueces?",
             "Piotr Ilich Chaikovski. La coreografía original es de Marius Petipa y Lev Ivanov, y se estrenó en 1892 en el Teatro Mariinski de San Petersburgo."),
            ("¿por qué El Cascanueces se baila en Navidad?",
             "Porque la historia sucede la noche de Navidad. La tradición de programarlo cada diciembre se extendió sobre todo a partir de mediados del siglo XX, y hoy es el ballet que más se representa en el mundo."),
            ("¿a partir de qué edad se puede ver El Cascanueces?",
             "Muchos niños y niñas lo disfrutan a partir de los 4 o 5 años, sobre todo si antes les contáis la historia. Para los más pequeños, el primer acto es el más fácil de seguir."),
        ],
    },
]


# ── entradeta per a la HOME: tot en minúscula d'estil de la casa.
# El blog per dins manté les majúscules normals (decisió Xavi, 4 set 2026);
# aquesta funció només s'aplica quan l'entradeta viatja a la home.
import re as _re

_PROPIS_HOME = {'cristina', 'colomé', 'barcelona', 'sant', 'gervasi',
                'craywinckel', 'royal', 'academy', 'dance'}


def entradeta_min(t):
    def _baixa(m):
        w = m.group(2)
        if w.isupper() or w.lower() in _PROPIS_HOME:
            return m.group(0)
        return m.group(1) + w[0].lower() + w[1:]
    return _re.sub(r"(^|[.!?…]\s+)([A-ZÀÈÉÍÒÓÚÏÜÇÑÁ][\w'’-]*)", _baixa, t)
