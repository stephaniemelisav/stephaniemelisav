"""Cabecera del perfil: ejecuta mi script de FL Studio y dibuja las notas que devuelve.

No copia la lógica musical. Carga `progresiones-por-genero.pyscript` tal cual está en
github.com/stephaniemelisav/fl-studio-python-scripting y le pasa un FL Studio de mentira
que, en vez de sonar, anota. Cada día elige otra progresión, tonalidad y ritmo.

  python generador/cabecera.py                    -> baja el script y usa la fecha de hoy
  python generador/cabecera.py script.pyscript 3  -> script local y un número de día fijo
"""
import sys
import types
from datetime import date
from pathlib import Path
from urllib.request import urlopen

from comun import guardar, svg, texto

ORIGEN = ('https://raw.githubusercontent.com/stephaniemelisav/fl-studio-python-scripting/'
	'main/piano-roll-scripts/progresiones-por-genero.pyscript')

LEMA = 'Encuentro qué mejorar y lo automatizo. Después, mejoro la mejora.'

PPQ = 96
COMPASES = 8
SEGUNDOS_POR_COMPAS = 2  # 120 bpm en 4/4
DURACION = COMPASES * SEGUNDOS_POR_COMPAS

# El color dice qué función cumple la nota dentro del acorde (semitonos desde la raíz).
FUNCION = {0: 'raiz', 2: 'novena', 1: 'novena', 3: 'tercera', 4: 'tercera', 5: 'tercera',
	6: 'quinta', 7: 'quinta', 8: 'quinta', 9: 'septima', 10: 'septima', 11: 'septima'}
SUFIJOS = {'maj': '', 'min': 'm', 'dim': 'dim', 'aug': 'aug', 'maj7': 'maj7', 'min7': 'm7', 'dom7': '7',
	'min7b5': 'm7b5', 'dim7': 'dim7', 'maj9': 'maj9', 'min9': 'm9', 'dom9': '9', 'dom7b9': '7b9',
	'six9': '6/9', 'aug7': 'aug7', 'sus2': 'sus2', 'sus4': 'sus4'}

TEMAS = {
	'oscuro': {'fondo': '#17131F', 'tinta': '#FFF9EF', 'suave': '#A9A0B8', 'negra': '#110E17', 'linea': '#2C2538', 'tecla_blanca': '#E9E2DA', 'tecla_negra': '#54495F',
		'raiz': '#FF7A66', 'tercera': '#FFC145', 'quinta': '#4FD1A5', 'septima': '#62B0FF', 'novena': '#B79CFF'},
	'claro': {'fondo': '#FFF9EF', 'tinta': '#17131F', 'suave': '#6A6076', 'negra': '#F5ECDD', 'linea': '#E3D7C3', 'tecla_blanca': '#E3D7C3', 'tecla_negra': '#17131F',
		'raiz': '#E8503A', 'tercera': '#E39A00', 'quinta': '#12946B', 'septima': '#2A7FD6', 'novena': '#7E5BE0'},
}


class Nota:
	number = time = length = 0
	velocity = 0.8


class Partitura:
	PPQ = PPQ

	def __init__(self):
		self.notas = []

	def addNote(self, nota):
		self.notas.append(nota)

	def clearNotes(self):
		self.notas.clear()


class Formulario:
	def __init__(self, valores):
		self.valores = valores

	def getInputValue(self, nombre):
		return self.valores[nombre]


# Progresiones de la librería que son referencia de estudio de un tema o artista: acá no suenan.
# Las que se sumen a la librería con nombre propio entran solas en la rotación.
AJENAS = ('Sade', 'Janet', 'Isley', 'Ghost Town', 'Michael Jackson', 'Frank Ocean', 'Whitney', 'Juice WRLD', 'Travis Scott',
	'Drake', 'Major Lazer', 'Waka Flocka', 'Wale', 'Migos', 'Gucci Mane', 'Flosstradamus', 'Baauer')


def tocar(codigo, dia):
	"""Corre el script y devuelve (notas, acordes por compás, descripción)."""
	fl = types.ModuleType('flpianoroll')
	fl.Note, fl.score = Nota, Partitura()
	sys.modules['flpianoroll'] = fl
	script = {}
	exec(compile(codigo, 'progresiones-por-genero.pyscript', 'exec'), script)

	progresiones, raices, ritmos = script['PROGRESSIONS'], script['ROOTS'], script['RHYTHM_NAMES']
	libres = [i for i, x in enumerate(progresiones) if not any(a in x['name'] for a in AJENAS)]
	p, r, m = libres[dia % len(libres)], dia * 5 % len(raices), dia % len(ritmos)
	progresion = progresiones[p]
	base = progresion['chords']
	acordes = [base[i % len(base)] for i in range(COMPASES)]
	progresion = dict(progresion, chords=acordes)
	progresiones[p] = progresion

	script['apply'](Formulario({
		'Progresion': p, 'Nota raiz': r, 'Patron ritmico': m, 'Octava': 5,
		'Beats por acorde (compas)': 4, 'Limpiar notas existentes': True}))

	salto = (script['NOTE_NAMES'][raices[r]] - script['NOTE_NAMES'][progresion['key']]) % 12
	nombre = lambda letra: raices[(script['NOTE_NAMES'][letra] + salto) % 12]
	cifrados = [nombre(a['root']) + SUFIJOS.get(a['quality'], a['quality']) + ('/' + nombre(a['bass']) if 'bass' in a else '')
		for a in acordes]
	detalle = {'nombre': progresion['name'], 'genero': progresion['genre'], 'tono': raices[r],
		'ritmo': ritmos[m].split(' (')[0]}
	return fl.score.notas, cifrados, detalle


def con_funcion(notas):
	"""Le pone a cada nota su papel en el acorde: la raíz es la primera de cada grupo simultáneo."""
	raiz = {}
	for n in notas:
		raiz.setdefault(n.time, n.number)
	return [(n, FUNCION[(n.number - raiz[n.time]) % 12]) for n in notas]


def dibujar(notas, cifrados, detalle, tema):
	c = TEMAS[tema]
	ancho, alto = 900, 470
	x0, x1, y0, y1 = 88, 872, 218, 412
	total = COMPASES * 4 * PPQ
	bajo, alta = min(n.number for n in notas) - 1, max(n.number for n in notas) + 1
	fila = (y1 - y0) / (alta - bajo + 1)
	px = lambda t: x0 + (x1 - x0) * t / total
	py = lambda n: y0 + (alta - n) * fila

	s = ['<rect width="900" height="470" rx="18" fill="%s"/>' % c['fondo']]
	s.append(texto(28, 92, 'T', 82, c['tinta'], 'Stephanie Velarde', espacio=-2.6))
	s.append(texto(31, 134, 'X', 25.5, c['tinta'], LEMA, tope=810))

	# filas del piano roll y teclado
	for n in range(bajo, alta + 1):
		negra = n % 12 in (1, 3, 6, 8, 10)
		if negra:
			s.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s"/>' % (x0, py(n), x1 - x0, fila, c['negra']))
		s.append('<rect x="30" y="%.1f" width="%d" height="%.1f" rx="1.5" fill="%s"/>' % (
			py(n) + .5, 34 if negra else 50, fila - 1, c['tecla_negra'] if negra else c['tecla_blanca']))
	for i in range(COMPASES * 4 + 1):
		s.append('<path d="M%.1f %dV%d" stroke="%s" stroke-width="%s"/>' % (
			px(i * PPQ), y0 - (8 if i % 4 == 0 else 0), y1, c['linea'], 2 if i % 4 == 0 else .7))
	for i, acorde in enumerate(cifrados):
		s.append(texto(px(i * 4 * PPQ) + 6, y0 - 14, 'M', 18 if len(acorde) < 8 else 15, c['suave'], acorde))
		s.append('<g class="ac solo-animado" style="animation-delay:%gs">%s</g>' % (
			i * SEGUNDOS_POR_COMPAS - DURACION, texto(px(i * 4 * PPQ) + 6, y0 - 14, 'M', 18 if len(acorde) < 8 else 15, c['tinta'], acorde)))

	largos = {}
	for n, papel in con_funcion(notas):
		clase = largos.setdefault(n.length, 'n%d' % len(largos))
		inicio = n.time / total * DURACION - DURACION
		x, w = px(n.time) + 1, (x1 - x0) * n.length / total - 2.5
		s.append('<rect x="30" y="%.1f" width="50" height="%.1f" rx="1.5" fill="%s" class="t%s solo-animado" opacity="0" style="animation-delay:%.3fs"/>' % (
			py(n.number) + .5, fila - 1, c[papel], clase, inicio))
		s.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2.5" fill="%s" class="%s" style="animation-delay:%.3fs"/>' % (
			x, py(n.number) + .4, w, fila - .8, c[papel], clase, inicio))

	s.append('<g class="cabezal solo-animado"><path d="M%d %dV%d" stroke="%s" stroke-width="2.5"/><path d="M%d %dl7 0l-7 9l-7-9z" fill="%s"/></g>' % (
		x0, y0 - 8, y1 + 4, c['tinta'], x0, y0 - 12, c['tinta']))

	pie = '%s en %s · %s' % (detalle['nombre'], detalle['tono'], detalle['ritmo'].lower())
	s.append(texto(30, 446, 'M', min(17, 590 / len(pie) / .6), c['tinta'], pie))
	x = 872
	for papel, nombre in reversed([('raiz', 'raíz'), ('tercera', '3ª'), ('quinta', '5ª'), ('septima', '7ª'), ('novena', '9ª')]):
		x -= len(nombre) * 9.4
		s.append(texto(x, 446, 'M', 15, c['suave'], nombre))
		x -= 16
		s.append('<rect x="%.1f" y="435" width="11" height="11" rx="2.5" fill="%s"/>' % (x, c[papel]))
		x -= 12

	css = ['.cabezal{animation:pasa %ds linear infinite}@keyframes pasa{to{transform:translateX(%dpx)}}' % (DURACION, x1 - x0),
		'.ac{opacity:0;animation:ac %ds linear infinite}@keyframes ac{0%%,12.4%%{opacity:1}12.5%%,100%%{opacity:0}}' % DURACION]
	for largo, k in largos.items():
		fin = 100 * largo / total
		css.append('.%s{animation:%s %ds linear infinite}@keyframes %s{0%%,%.2f%%{opacity:1}%.2f%%,99.9%%{opacity:.42}}' % (k, k, DURACION, k, fin, fin + 5))
		css.append('.t%s{animation:t%s %ds linear infinite}@keyframes t%s{0%%,%.2f%%{opacity:1}%.2f%%,100%%{opacity:0}}' % (k, k, DURACION, k, fin * .9, fin))
	titulo = 'Stephanie Velarde. ' + LEMA + ' Piano roll generado con mi script: ' + pie
	return svg(ancho, alto, titulo, ''.join(css), ''.join(s))


if __name__ == '__main__':
	codigo = Path(sys.argv[1]).read_text(encoding='utf-8') if len(sys.argv) > 1 else urlopen(ORIGEN, timeout=30).read().decode()
	dia = int(sys.argv[2]) if len(sys.argv) > 2 else date.today().toordinal()
	resultado = tocar(codigo, dia)
	for tema in TEMAS:
		guardar('cabecera-%s.svg' % tema, dibujar(*resultado, tema))
