"""La escena del equipo: cómo pasa un trabajo por mis agentes, de la idea a la salida."""
import personajes
from comun import PAPEL, TINTA, guardar, svg, texto, trazar
from personajes import ALTURA, PARPADOS

PASO = 2.7
ETAPAS = ['idea', 'plan', 'criterio', 'decido', 'armamos', 'probamos', 'sale']
T = PASO * len(ETAPAS)
ELENCO = [('zetamel', 82, 'yo'), ('joltik', 226, 'Joltik'), ('claudito', 378, 'Claudito'), ('geppeto', 524, 'Geppeto'),
	('dseek', 670, 'D-Seek'), ('copito', 818, 'Copito Kun')]
# (etapa, quién, qué dice)
DICEN = [(0, 'zetamel', ['Tengo', 'una idea']), (1, 'joltik', ['Miau (la ordeno', 'y reparto)']),
	(2, 'claudito', ['Yo haría', 'esto']), (2, 'geppeto', ['Yo, esto', 'otro']), (2, 'dseek', ['¿Y si', 'falla?']),
	(3, 'zetamel', ['Comparo', 'y elijo']), (4, 'claudito', ['Escribo', 'el código']), (4, 'copito', ['¡Guau!', '(y el guion)']),
	(5, 'joltik', ['Miau (esto', 'no pasa)']), (5, 'claudito', ['Corrijo y', 'repito']), (6, 'zetamel', ['Ahora sí:', 'sale'])]


def ventana(nombre, etapas, antes, durante):
	"""Un keyframe que vale `durante` solo en las etapas indicadas."""
	n, pasos = len(ETAPAS), ['0%%{%s}' % (durante if 0 in etapas else antes)]
	for e in sorted(etapas):
		a, b = 100 * e / n, 100 * (e + 1) / n
		if e:
			pasos.append('%.2f%%{%s}%.2f%%{%s}' % (a, antes, a + 1.2, durante))
		pasos.append('%.2f%%{%s}%.2f%%{%s}' % (b - 1.2, durante, b, antes))
	pasos.append('100%%{%s}' % antes)
	return '.%s{animation:%s %gs linear infinite}@keyframes %s{%s}' % (nombre, nombre, T, nombre, ''.join(pasos))


def escena():
	ancho, alto, piso, u = 900, 470, 396, 4.4
	pared, claro = '#C9B8FF', '#DCD0FF'
	s = ['<clipPath id="m"><rect width="900" height="470" rx="18"/></clipPath><g clip-path="url(#m)"><rect width="900" height="470" fill="%s"/>' % pared]
	# el fondo: una pantalla larga con las etapas y el piso en damero
	s.append('<rect x="24" y="22" width="852" height="50" rx="12" fill="%s"/>' % TINTA)
	css = []
	paso = 852 / len(ETAPAS)
	for i, e in enumerate(ETAPAS):
		cx = 24 + paso * (i + .5)
		s.append(texto(cx, 53, 'M', 17, '#A9A0B8', e, centrado=True))
		s.append('<g class="s%d"%s><rect x="%.1f" y="28" width="%.1f" height="38" rx="8" fill="#C6E85A"/>%s</g>' % (
			i, ' opacity="0"' if i else '', 24 + paso * i + 5, paso - 10, texto(cx, 53, 'M', 17, TINTA, e, centrado=True)))
		css.append(ventana('s%d' % i, [i], 'opacity:0', 'opacity:1'))
	s.append('<rect y="%d" width="900" height="80" fill="%s"/>' % (piso - 14, claro))
	for f in range(3):
		for c in range(-1, 16):
			if (c + f) % 2:
				s.append('<rect x="%d" y="%d" width="60" height="28" fill="#A48BF0"/>' % (c * 60, piso - 14 + f * 28))

	for k, (quien, cx, nombre) in enumerate(ELENCO):
		x, y = cx - 12 * u, piso - ALTURA[quien] * u + 12
		s.append('<ellipse cx="%g" cy="%g" rx="46" ry="8" fill="%s" opacity=".35"/>' % (cx, piso + 12, TINTA))
		parp = ''.join('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (px * u, py * u, w * u + .3, h * u + .3, c)
			for px, py, w, h, c in PARPADOS[quien])
		s.append('<g transform="translate(%.1f %.1f)"><g class="q%d"><g class="%s" style="animation-delay:-%.1fs">%s<g class="ojo solo-animado" style="animation-delay:-%.1fs">%s</g></g></g></g>' % (
			x, y, k, 'flota' if quien in ('claudito', 'geppeto', 'dseek') else 'r', k * .37, getattr(personajes, quien)().svg(u), k * 1.3, parp))
		mias = [e for e, q, _ in DICEN if q == quien]
		css.append(ventana('q%d' % k, mias, 'transform:none', 'transform:translateY(-12px)'))
		largo = trazar('M', nombre, 16)[1]
		s.append('<rect x="%.1f" y="426" width="%.1f" height="28" rx="14" fill="%s"/>' % (cx - largo / 2 - 12, largo + 24, TINTA)
			+ texto(cx, 445, 'M', 16, PAPEL, nombre, centrado=True))

	for n, (e, quien, lineas) in enumerate(DICEN):
		cx = next(c for q, c, _ in ELENCO if q == quien)
		w = max(trazar('X', l, 19)[1] for l in lineas) + 30
		x = min(max(cx - w / 2, 14), 886 - w)
		s.append('<g class="d%d"%s><rect x="%.1f" y="112" width="%.1f" height="68" rx="12" fill="%s"/><path d="M%g 179l10 16l10-16z" fill="%s"/>%s%s</g>' % (
			n, '' if e == 2 else ' opacity="0"', x, w, PAPEL, cx - 10, PAPEL,
			texto(x + w / 2, 140, 'X', 19, TINTA, lineas[0], centrado=True), texto(x + w / 2, 165, 'X', 19, TINTA, lineas[1], centrado=True)))
		css.append(ventana('d%d' % n, [e], 'opacity:0', 'opacity:1'))
	s.append('</g>')
	css.append('.r{animation:r 1.5s steps(1) infinite}@keyframes r{50%{transform:translateY(-2.2px)}}'
		'.flota{animation:flota 3.2s ease-in-out infinite alternate}@keyframes flota{from{transform:translateY(-2px)}to{transform:translateY(-11px)}}'
		'.ojo{opacity:0;animation:ojo 4.3s linear infinite}@keyframes ojo{0%,95%{opacity:0}95.5%,99%{opacity:1}100%{opacity:0}}')
	guardar('equipo.svg', svg(ancho, alto, 'Mi equipo: yo dirijo, Joltik supervisa, Copito Kun escribe, y consulto a Claudito (Claude), Geppeto (GPT) y D-Seek (DeepSeek). '
		'El trabajo pasa por idea, plan, criterio, decisión, armado, pruebas y salida', ''.join(css), ''.join(s)))


def terminal():
	"""Los controles reales de Copito Kun antes de salir en vivo."""
	filas = [('pruebas automáticas', '+200 pasan', '#C6E85A'), ('modo ensayo', 'no toca nada real', '#C6E85A'),
		('evento repetido', 'se ignora, mismo id', '#C6E85A'), ('falta un dato', 'no le saca el rol a nadie', '#FFC145'),
		('freno de emergencia', 'listo', '#C6E85A'), ('OK humano', 'lo doy yo', '#FF9BD2')]
	T2, alto = 12, 356
	s = ['<rect width="900" height="%d" rx="18" fill="%s"/><path d="M0 18a18 18 0 0 1 18-18H882a18 18 0 0 1 18 18V50H0Z" fill="#2C2538"/>' % (alto, TINTA)]
	s += ['<circle cx="%d" cy="25" r="7" fill="%s"/>' % (30 + i * 24, c) for i, c in enumerate(('#FF7A66', '#FFC145', '#4FD1A5'))]
	s.append(texto(450, 32, 'M', 18, '#A9A0B8', 'copito-kun: antes de salir en vivo', centrado=True))
	css = []
	for i, (a, b, c) in enumerate(filas):
		y, ini = 96 + i * 44, 3 + i * 11
		x1 = 62 + trazar('M', a, 22)[1] + 14
		x2 = 870 - trazar('M', b, 22)[1]
		s.append('<g class="f%d">%s%s<path d="M%.1f %dH%.1f" stroke="#5B5169" stroke-width="3" stroke-dasharray="1 11" stroke-linecap="round"/></g>' % (
			i, texto(30, y, 'M', 22, '#B79CFF', '>'), texto(62, y, 'M', 22, PAPEL, a), x1, y - 4, x2 - 14))
		s.append('<g class="v%d">%s</g>' % (i, texto(x2, y, 'M', 22, c, b)))
		for clase, p in (('f', ini), ('v', ini + 6)):
			css.append('.{0}{1}{{animation:{0}{1} {2}s linear -8.6s infinite}}@keyframes {0}{1}{{0%,{3}%{{opacity:0}}{4}%,97%{{opacity:1}}100%{{opacity:0}}}}'.format(clase, i, T2, p, p + 1))
	guardar('terminal.svg', svg(900, alto, 'Controles de Copito Kun antes de salir en vivo: ' + ', '.join(a + ': ' + b for a, b, _ in filas), ''.join(css), ''.join(s)))


if __name__ == '__main__':
	escena()
	terminal()
