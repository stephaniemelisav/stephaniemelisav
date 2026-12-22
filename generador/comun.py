"""Lo que comparten la cabecera y las tarjetas: tipografías, colores y armado del SVG."""
from functools import lru_cache
from html import escape
from io import BytesIO
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

AQUI = Path(__file__).parent
SALIDA = AQUI.parent / 'assets'

TINTA = '#17131F'
PAPEL = '#FFF9EF'

FUENTES = {'T': 'titulo', 'X': 'texto', 'M': 'mono'}


@lru_cache
def fuente(clase):
	tipo = TTFont(AQUI / 'fuentes' / (FUENTES[clase] + '.woff2'))
	tipo.flavor = None
	crudo = BytesIO()
	tipo.save(crudo)
	return tipo, tipo.getGlyphSet(), hb.Font(hb.Face(crudo.getvalue()))


def trazar(clase, contenido, tam, espacio=0):
	"""Convierte texto en un trazo. Así se ve igual en cualquier navegador, sin esperar tipografías."""
	tipo, glifos, forma = fuente(clase)
	escala = tam / tipo['head'].unitsPerEm
	buffer = hb.Buffer()
	buffer.add_str(contenido)
	buffer.guess_segment_properties()
	hb.shape(forma, buffer, {'kern': True, 'liga': not espacio})
	lapiz = SVGPathPen(glifos, ntos=lambda v: ('%.2f' % v).rstrip('0').rstrip('.'))
	x = 0
	for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
		assert info.codepoint, 'Falta un caracter en la tipografía: ' + contenido
		glifos[tipo.getGlyphName(info.codepoint)].draw(
			TransformPen(lapiz, (escala, 0, 0, -escala, x + pos.x_offset * escala, 0)))
		x += pos.x_advance * escala + espacio
	return lapiz.getCommands(), x


def svg(ancho, alto, titulo, css, cuerpo):
	return (
		'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">'
		'<title>%s</title><style>%s'
		'@media (prefers-reduced-motion:reduce){*{animation:none!important}.solo-animado{display:none}}'
		'</style>%s</svg>\n'
	) % (ancho, alto, ancho, alto, escape(titulo), escape(titulo), css, cuerpo)


def texto(x, y, clase, tam, color, contenido, espacio=0, centrado=False, tope=None):
	"""tope: ancho máximo; si el texto no entra, corta la generación en vez de publicarlo mal."""
	trazo, ancho = trazar(clase, contenido, tam, espacio)
	assert tope is None or ancho <= tope, '%r mide %d y el tope es %d' % (contenido, ancho, tope)
	return '<path transform="translate(%.1f %g)" fill="%s" d="%s"/>' % (x - ancho / 2 if centrado else x, y, color, trazo)


def guardar(nombre, contenido):
	SALIDA.mkdir(exist_ok=True)
	(SALIDA / nombre).write_text(contenido, encoding='utf-8')
	print(nombre, len(contenido) // 1024, 'KB')
