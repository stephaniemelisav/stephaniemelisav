"""Tarjetas de proyecto. Cada animación explica el mecanismo real del repo, no lo decora."""
from comun import PAPEL, TINTA, guardar, svg, texto

ANCHO, ALTO = 440, 330


def claves(nombre, seg, pasos, prop='transform'):
	"""pasos: [(porcentaje, valor)]. Devuelve la regla .nombre + sus keyframes."""
	return '.%s{animation:%s %gs cubic-bezier(.6,0,.2,1) infinite}@keyframes %s{%s}' % (
		nombre, nombre, seg, nombre, ''.join('%s%%{%s:%s}' % (p, prop, v) for p, v in pasos))


def tarjeta(archivo, color, nombre, lineas, pila, css, dibujo):
	s = ['<rect width="440" height="330" rx="18" fill="%s"/>' % color, dibujo,
		texto(24, 222, 'T', 30, TINTA, nombre, espacio=-.6, tope=392)]
	for i, l in enumerate(lineas):
		s.append(texto(24, 249 + i * 23, 'X', 18.5, TINTA, l, tope=396))
	s.append(texto(24, 310, 'M', 15, TINTA, pila, tope=396))
	guardar(archivo, svg(ANCHO, ALTO, nombre + '. ' + ' '.join(lineas) + ' ' + pila, css, ''.join(s)))


def fl_studio():
	# Cm7 pasando por sus tres inversiones: en cada paso la nota más grave sube una octava.
	fila, y0 = 6, 34
	y = lambda semitono: y0 + (22 - semitono) * fila
	s, css, paso = [], [], -12 * fila
	for k in range(0, 24):
		if k % 12 in (1, 3, 6, 8, 10):
			s.append('<rect x="116" y="%d" width="300" height="6" fill="%s" opacity=".09"/>' % (y(k), TINTA))
	saltos = [[(0, 0), (20, 0), (25, 1), (92, 1), (97, 0), (100, 0)], [(0, 0), (43, 0), (48, 1), (92, 1), (97, 0), (100, 0)],
		[(0, 0), (66, 0), (71, 1), (92, 1), (97, 0), (100, 0)], None]
	for i, semitono in enumerate((0, 3, 7, 10)):
		clase = ''
		if saltos[i]:
			clase = 'v%d' % i
			css.append(claves(clase, 9, [(p, 'translateY(%dpx)' % (paso * v)) for p, v in saltos[i]]))
		s.append('<rect class="%s" x="116" y="%d" width="300" height="7" rx="2" fill="%s"/>' % (clase, y(semitono), TINTA))
	nombres = [('raíz', 0, 22), ('1ª inv.', 22, 45), ('2ª inv.', 45, 68), ('3ª inv.', 68, 94)]
	for i, (n, a, b) in enumerate(nombres):
		css.append('.e%d{opacity:0;animation:e%d 9s step-end infinite}@keyframes e%d{0%%{opacity:%d}%s%d%%{opacity:0}}' % (
			i, i, i, 1 if i == 0 else 0, '' if i == 0 else '%d%%{opacity:1}' % a, b))
		if i == 0:
			css[-1] = '.e0{animation:e0 9s step-end infinite}@keyframes e0{0%{opacity:1}22%{opacity:0}94%{opacity:1}}'
		s.append('<g class="e%d%s">%s</g>' % (i, '' if i == 0 else ' solo-animado', texto(24, 104, 'M', 17, TINTA, n)))
	tarjeta('tarjeta-fl-studio.svg', '#FFC145', 'fl-studio-python-scripting',
		['Tres scripts para componer en el piano roll:', 'acordes, inversiones y 25 progresiones.'],
		'Python · API de FL Studio', ''.join(css), ''.join(s))


def overlays():
	# La cola de escenas de duo.js: lo que digo yo (3) corta al chat (1); un sub (2) se adelanta.
	T = 10
	s = [texto(24, 40, 'M', 15, TINTA, 'en escena'), texto(236, 40, 'M', 15, TINTA, 'cola por prioridad'),
		'<rect x="15" y="52" width="198" height="118" rx="12" fill="none" stroke="%s" stroke-width="2.5"/>' % TINTA]

	def ficha(clase, etiqueta, prio, relleno, tinta):
		return ('<g class="%s"><rect width="180" height="34" rx="8" fill="%s"/>%s%s</g>' % (
			clase, relleno, texto(12, 23, 'M', 16, tinta, etiqueta), texto(158, 23, 'M', 16, tinta, str(prio))))

	escena, c1, c2, c3 = 'translate(24px,94px)', 'translate(236px,52px)', 'translate(236px,94px)', 'translate(236px,136px)'
	fuera, lejos = 'translate(24px,200px)', 'translate(460px,52px)'
	css = ['.r{clip-path:inset(0)}']
	mover = {
		'q1': [(0, escena), (22, escena), (26, 'translate(-200px,94px)'), (27, lejos), (94, lejos), (100, escena)],
		'q2': [(0, c1), (10, c1), (14, c2), (58, c2), (62, c1), (76, c1), (81, escena), (92, escena), (97, 'translate(-200px,94px)'), (98, lejos), (100, c1)],
		'q3': [(0, lejos), (8, lejos), (13, c1), (50, c1), (55, escena), (75, escena), (79, 'translate(-200px,94px)'), (80, lejos), (100, lejos)],
		'q4': [(0, 'translate(460px,94px)'), (18, 'translate(460px,94px)'), (24, escena), (49, escena), (53, 'translate(-200px,94px)'), (54, 'translate(460px,94px)'), (100, 'translate(460px,94px)')],
	}
	quietos = {'q1': fuera, 'q2': c2, 'q3': c1, 'q4': escena}
	for k, pasos in mover.items():
		css.append('.%s{transform:%s}' % (k, quietos[k]) + claves(k, T, pasos))
	s.append('<g clip-path="url(#r)">' + ficha('q1', 'chat', 1, PAPEL, TINTA) + ficha('q2', 'chat', 1, PAPEL, TINTA)
		+ ficha('q3', 'nuevo sub', 2, '#FF7A66', TINTA) + ficha('q4', 'mi voz', 3, TINTA, PAPEL) + '</g>')
	s.append('<clipPath id="r"><rect y="46" width="440" height="136"/></clipPath>')
	tarjeta('tarjeta-overlays.svg', '#B79CFF', 'zetamel-overlays',
		['Personajes 3D que escuchan mi voz y al chat', 'en vivo. Si hablo yo, cortan y responden.'],
		'JavaScript · Three.js · WebSocket', ''.join(css), ''.join(s))


def inmune():
	# El grafo real de LaPreviaHistoria.kt: 7 escenas, cada partida recorre 6.
	P = {'llegada': (40, 100), 'oferta': (106, 100), 'insisten': (172, 60), 'malestar': (172, 140), 'amigo': (238, 100),
		'ayuda': (304, 60), 'peor': (304, 140), 'vuelta': (370, 100), 'fin': (412, 100)}
	aristas = [('llegada', 'oferta'), ('oferta', 'insisten'), ('oferta', 'malestar'), ('insisten', 'amigo'), ('malestar', 'amigo'),
		('amigo', 'ayuda'), ('amigo', 'peor'), ('ayuda', 'vuelta'), ('peor', 'vuelta'), ('vuelta', 'fin')]
	s = ['<path d="M%d %dL%d %d" stroke="%s" stroke-width="2.5" opacity=".45"/>' % (*P[a], *P[b], TINTA) for a, b in aristas]
	for k, (x, y) in P.items():
		s.append('<circle cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, 5 if k == 'fin' else 13, TINTA if k == 'fin' else '#FF8E7A', TINTA))
	caminos = [['llegada', 'oferta', 'insisten', 'amigo', 'ayuda', 'vuelta', 'fin'], ['llegada', 'oferta', 'malestar', 'amigo', 'peor', 'vuelta', 'fin']]
	pasos = []
	for j, camino in enumerate(caminos):
		for i, k in enumerate(camino):
			a = j * 50 + i * 7
			pos = 'translate(%dpx,%dpx)' % P[k]
			pasos += [(a, pos), (a + 4, pos)]
	pasos.append((100, 'translate(%dpx,%dpx)' % P['llegada']))
	css = claves('paso', 14, pasos)
	s.append('<circle class="paso" r="8" fill="%s" style="transform:translate(238px,100px)"/>' % TINTA)
	tarjeta('tarjeta-inmunegame.svg', '#FF8E7A', 'InmuneGame · La Previa',
		['Historia que se ramifica con cada decisión.', 'Hice motor, pantallas y tests. Equipo de tres.'],
		'Kotlin · Jetpack Compose · JUnit', css, ''.join(s))


def baul():
	# Lo que pasa en Baúl Zetamel: la cámara ubica el cuerpo, reconoce la pose y el objeto aparece en la mano.
	T = 7
	hueso = lambda *p: '<path d="M%s" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' % (
		'L'.join('%g %g' % q for q in p), TINTA)
	punto = lambda x, y: '<circle cx="%g" cy="%g" r="6.5" fill="%s" stroke="%s" stroke-width="3"/>' % (x, y, PAPEL, TINTA)
	s = ['<path d="M150 46v-14h16M290 46v-14h-16M150 164v14h16M290 164v14h-16" fill="none" stroke="%s" stroke-width="3"/>' % TINTA]
	s.append('<circle cx="220" cy="62" r="17" fill="none" stroke="%s" stroke-width="5"/>' % TINTA)
	s.append(hueso((194, 98), (246, 98), (238, 168), (202, 168), (194, 98)) + hueso((194, 98), (178, 130), (182, 160)))
	s += [punto(*q) for q in ((194, 98), (178, 130), (182, 160))]
	brazo = hueso((246, 98), (262, 130), (258, 160)) + punto(262, 130)
	escudo = ('<g class="escudo"><circle cx="258" cy="160" r="30" fill="#FFC145" stroke="%s" stroke-width="4"/>'
		'<circle cx="258" cy="160" r="19" fill="none" stroke="%s" stroke-width="3"/><circle cx="258" cy="160" r="6" fill="%s"/></g>' % (TINTA, TINTA, TINTA))
	s.append('<g class="brazo">' + brazo + punto(258, 160) + escudo + '</g>' + punto(246, 98))
	for clase, x, t in (('d1', 24, 'pose'), ('d2', 352, 'escudo')):
		s.append('<g class="%s">%s</g>' % (clase, texto(x, 106, 'M', 17, TINTA, t)))
	css = ['.brazo{transform-origin:246px 98px;transform:rotate(-92deg)}.escudo{transform-origin:258px 160px}',
		claves('brazo', T, [(0, 'rotate(0deg)'), (14, 'rotate(0deg)'), (26, 'rotate(-92deg)'), (84, 'rotate(-92deg)'), (94, 'rotate(0deg)'), (100, 'rotate(0deg)')]),
		claves('escudo', T, [(0, 'scale(0)'), (32, 'scale(0)'), (40, 'scale(1.18)'), (45, 'scale(1)'), (80, 'scale(1)'), (86, 'scale(0)'), (100, 'scale(0)')]),
		claves('d1', T, [(0, 0), (20, 0), (26, 1), (84, 1), (90, 0), (100, 0)], 'opacity'),
		claves('d2', T, [(0, 0), (34, 0), (40, 1), (80, 1), (86, 0), (100, 0)], 'opacity')]
	tarjeta('tarjeta-baul.svg', '#FF9BD2', 'Baúl Zetamel',
		['Realidad aumentada: hago una pose o digo', 'una frase, y el objeto aparece en 3D.'],
		'MediaPipe · Three.js · Web Workers', ''.join(css), ''.join(s))


def jam():
	# Un compás de 7/8 agrupado 2+2+3, como lo arma el motor de ritmos de Jam ZML.
	T, n, ancho, hueco = 2.1, 7, 46, 6
	s = [texto(24, 40, 'M', 17, TINTA, '«poneme siete octavos»')]
	x, css = 24, ['.g{opacity:.28;animation:g %gs linear infinite}@keyframes g{0%%{opacity:1}13%%{opacity:1}30%%,100%%{opacity:.28}}' % T]
	paso = 0
	for grupo in (2, 2, 3):
		inicio = x
		for i in range(grupo):
			alto = 92 if i == 0 else 56
			s.append('<rect class="g" x="%g" y="%g" width="%d" height="%d" rx="6" fill="%s" style="animation-delay:%.2fs"/>' % (
				x, 150 - alto, ancho, alto, TINTA, paso * T / n - T))
			x += ancho + hueco
			paso += 1
		s.append('<path d="M%g 159H%g" stroke="%s" stroke-width="3"/>' % (inicio, x - hueco, TINTA))
		s.append(texto((inicio + x - hueco) / 2, 180, 'M', 17, TINTA, str(grupo), centrado=True))
		x += 16
	tarjeta('tarjeta-jam.svg', '#7CBCFF', 'Jam ZML',
		['Una banda 3D que toca con vos. Le hablás,', 'improvisás y todo queda en tono.'],
		'Web Audio · Three.js · voz · MIDI', ''.join(css), ''.join(s))


def copito():
	# El puente: alguien pasa algo en Kick, el bot lo reconoce y en Discord recibe su rol.
	T = 6
	s = ['<path d="M112 108H328" stroke="%s" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>' % TINTA]
	for x, t in ((24, 'Kick'), (328, 'Discord')):
		s.append('<rect x="%d" y="82" width="88" height="52" rx="10" fill="%s"/>' % (x, PAPEL))
		s.append(texto(x + 44, 114, 'M', 17, TINTA, t, centrado=True))
	s.append('<circle class="viaje solo-animado" cy="108" r="9" fill="%s"/>' % TINTA)
	s.append('<rect x="180" y="72" width="80" height="72" rx="16" fill="%s"/><path d="M220 72v-16" stroke="%s" stroke-width="4"/><circle cx="220" cy="52" r="6" fill="%s"/>' % (TINTA, TINTA, TINTA))
	s.append('<g class="ojos"><circle cx="205" cy="103" r="6" fill="{0}"/><circle cx="235" cy="103" r="6" fill="{0}"/></g><path d="M209 122q11 8 22 0" fill="none" stroke="{0}" stroke-width="3.5" stroke-linecap="round"/>'.format(PAPEL))
	s.append('<g class="rol"><rect x="322" y="146" width="100" height="30" rx="15" fill="#FF7A66"/>%s</g>' % texto(372, 167, 'M', 15, TINTA, '+ rol', centrado=True))
	css = ['.ojos{transform-origin:220px 103px}.rol{transform-origin:372px 146px}',
		claves('viaje', T, [(0, 'translateX(112px)'), (12, 'translateX(112px)'), (32, 'translateX(220px)'), (46, 'translateX(220px)'), (64, 'translateX(318px)'), (100, 'translateX(318px)')]),
		claves('ojos', T, [(0, 'scaleY(1)'), (35, 'scaleY(1)'), (38, 'scaleY(.1)'), (41, 'scaleY(1)'), (100, 'scaleY(1)')]),
		claves('rol', T, [(0, 'scale(0)'), (64, 'scale(0)'), (71, 'scale(1.1)'), (75, 'scale(1)'), (94, 'scale(1)'), (99, 'scale(0)'), (100, 'scale(0)')])]
	tarjeta('tarjeta-copito.svg', '#4FD1A5', 'Copito Kun',
		['Bot que une mi Discord con Kick: vincula', 'cuentas, da roles y cuida los datos.'],
		'Node.js · discord.js · Streamer.bot', ''.join(css), ''.join(s))


def radar():
	# Cada 30 minutos barre la cola, detecta lo nuevo y lo deja clasificado para que una persona lo apruebe.
	T = 6
	s = ['<circle cx="100" cy="108" r="%d" fill="none" stroke="%s" stroke-width="%g"/>' % (r, TINTA, w) for r, w in ((68, 4), (44, 2), (20, 2))]
	s.append('<g class="aguja"><path d="M100 108L100 40A68 68 0 0 1 148 60Z" fill="%s" opacity=".28"/><path d="M100 108V40" stroke="%s" stroke-width="4"/></g>' % (TINTA, TINTA))
	css = ['.aguja{transform-origin:100px 108px;animation:aguja %gs linear infinite}@keyframes aguja{to{transform:rotate(360deg)}}' % T]
	for k, (x, y, grados, fila, etiqueta, color) in enumerate(((138, 82, 56, 0, 'nuevo', '#FF7A66'), (118, 150, 157, 1, 'cambió', '#7CBCFF'), (62, 124, 247, 2, 'nuevo', '#FF7A66'))):
		a = grados / 3.6
		css.append('.b{0}{{animation:b{0} {1}s linear infinite}}@keyframes b{0}{{0%,{2:.1f}%{{opacity:0}}{3:.1f}%,94%{{opacity:1}}99%,100%{{opacity:0}}}}'.format(k, T, a, a + 1.5))
		s.append('<g class="b%d"><circle cx="%d" cy="%d" r="8" fill="%s" stroke="%s" stroke-width="3"/><rect x="204" y="%d" width="212" height="36" rx="8" fill="%s"/><rect x="212" y="%d" width="82" height="22" rx="11" fill="%s"/>%s<path d="M308 %dh92" stroke="%s" stroke-width="4" stroke-linecap="round"/></g>' % (
			k, x, y, color, TINTA, 42 + fila * 46, PAPEL, 49 + fila * 46, color,
			texto(253, 65 + fila * 46, 'M', 14, TINTA, etiqueta, centrado=True), 60 + fila * 46, TINTA))
	tarjeta('tarjeta-radar.svg', '#C6E85A', 'Radar de tickets',
		['Mira la cola cada 30 minutos, clasifica lo', 'nuevo y lo analiza. Una persona aprueba.'],
		'Agente de IA · API · MCP', ''.join(css), ''.join(s))


def carrera():
	# Cada requisito se busca en la evidencia: si está, pasa; si no está, queda marcado y no se inventa.
	T = 7
	s = [texto(24, 40, 'M', 15, TINTA, 'requisito'), texto(300, 40, 'M', 15, TINTA, 'evidencia')]
	css = []
	for k, (hay, ancho) in enumerate(((True, 92), (True, 70), (False, 84))):
		y, a = 54 + k * 42, 8 + k * 20
		s.append('<rect x="24" y="%d" width="150" height="32" rx="7" fill="%s"/><path d="M38 %dh%d" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (y, PAPEL, y + 16, ancho, TINTA))
		s.append('<path class="l%d" d="M182 %dH%d" stroke="%s" stroke-width="3" stroke-dasharray="%s"/>' % (k, y + 16, 292, TINTA, '110'))
		css.append('.l%d{animation:l%d %gs linear infinite}@keyframes l%d{0%%,%d%%{stroke-dashoffset:110}%d%%,94%%{stroke-dashoffset:0}99%%,100%%{stroke-dashoffset:110}}' % (k, k, T, k, a, a + 9))
		marca = ('<circle cx="314" cy="{0}" r="14" fill="{1}"/><path d="M307 {0}l5 6l9-11" fill="none" stroke="{2}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'.format(y + 16, TINTA, PAPEL)
			if hay else '<circle cx="314" cy="{0}" r="13" fill="none" stroke="{1}" stroke-width="3" stroke-dasharray="5 4"/>'.format(y + 16, TINTA))
		s.append('<g class="m%d">%s%s</g>' % (k, marca, texto(338, y + 21, 'M', 15, TINTA, 'está' if hay else 'falta')))
		css.append('.m%d{animation:m%d %gs linear infinite}@keyframes m%d{0%%,%d%%{opacity:0}%d%%,94%%{opacity:1}99%%,100%%{opacity:0}}' % (k, k, T, k, a + 9, a + 12))
	tarjeta('tarjeta-carrera.svg', '#FFA25C', 'Agente que no inventa',
		['Adapta un CV a cada oferta con datos reales.', 'Si falta un dato, lo marca. +200 controles.'],
		'Python · agentes · control de calidad', ''.join(css), ''.join(s))


if __name__ == '__main__':
	for dibujo in (radar, carrera, copito, overlays, baul, jam, fl_studio, inmune):
		dibujo()
