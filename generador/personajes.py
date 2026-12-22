"""Mi equipo, píxel por píxel. Cada personaje es una grilla que se dibuja con rectángulos."""

NEGRO, PELO, BLANCO, SOMBRA = '#17131F', '#1C1226', '#FFFFFF', '#E3DAF3'
ROSA, FUCSIA = '#FF9FC4', '#F0348A'


class Grilla:
	def __init__(self):
		self.celdas = {}

	def r(self, x, y, ancho, alto, color):
		for j in range(y, y + alto):
			for i in range(x, x + ancho):
				self.celdas[i, j] = color
		return self

	def par(self, x, y, ancho, alto, color, total=24):
		"""Lo mismo de los dos lados, en espejo."""
		return self.r(x, y, ancho, alto, color).r(total - x - ancho, y, ancho, alto, color)

	def e(self, cx, cy, rx, ry, color):
		"""Elipse rellena, para las cabezas y los cuerpos redondos."""
		for j in range(int(cy - ry), int(cy + ry) + 1):
			for i in range(int(cx - rx), int(cx + rx) + 1):
				if ((i + .5 - cx) / rx) ** 2 + ((j + .5 - cy) / ry) ** 2 <= 1:
					self.celdas[i, j] = color
		return self

	def svg(self, u):
		"""Junta los píxeles seguidos del mismo color para que el archivo pese poco."""
		trazos = {}
		for (x, y), c in sorted(self.celdas.items(), key=lambda q: (q[0][1], q[0][0])):
			filas = trazos.setdefault(c, [])
			if filas and filas[-1][1] == y and filas[-1][0] + filas[-1][2] == x:
				filas[-1][2] += 1
			else:
				filas.append([x, y, 1])
		return ''.join('<path fill="%s" shape-rendering="crispEdges" d="%s"/>' % (
			c, ''.join('M%g %gh%gv%gh%gz' % (x * u, y * u, n * u, u, -n * u) for x, y, n in filas)) for c, filas in trazos.items())


def cabezon(color, panza, aro, chico=False):
	"""Cabeza redonda con visor, manitos sueltas y un aro de luz: flota, no camina."""
	g = Grilla()
	if chico:
		g.e(12, 33.5, 5, 1.5, NEGRO).e(12, 32, 6, 1.6, aro).e(12, 28, 5, 4.6, color).e(12, 29, 2, 2, panza)
		g.par(4, 27, 2, 3, color).e(12, 18.5, 8, 7, color)
		return g.r(6, 16, 12, 6, NEGRO).par(5, 17, 1, 4, NEGRO)
	g.e(12, 34, 6, 1.6, NEGRO).e(12, 32, 7.5, 1.8, aro).e(12, 27, 6.4, 5.4, color).e(12, 28.5, 2.6, 2.5, panza)
	g.par(1, 25, 3, 4, color).e(12, 13, 11, 9.4, color)
	return g.r(4, 10, 16, 8, NEGRO).par(3, 11, 1, 6, NEGRO)


def claudito():
	g = Grilla()
	g.r(11, 6, 2, 6, '#FFF3D6').r(10, 3, 4, 3, '#FFF3D6').r(11, 2, 2, 5, '#FFF3D6')
	g.celdas.update(cabezon('#F2873A', '#FFF3D6', '#FFF3D6', chico=True).celdas)
	return g.par(7, 17, 3, 3, '#FFF3D6').r(10, 21, 4, 1, '#FFF3D6')


def geppeto():
	vincha = '#6F6C7A'
	g = cabezon('#B8B5C2', vincha, '#6FF2BE')
	g.r(1, 2, 22, 2, vincha).par(0, 3, 2, 6, vincha).par(-1, 8, 3, 9, vincha)
	return g.par(5, 12, 5, 2, '#6FF2BE').r(10, 16, 4, 1, '#6FF2BE').par(9, 15, 1, 1, '#6FF2BE')


def dseek():
	g = cabezon('#6DB6F7', '#2C66CF', '#A6F4FF')
	g.r(7, 2, 10, 3, BLANCO).r(8, 1, 8, 1, BLANCO).r(10, 0, 4, 1, SOMBRA)
	return g.par(5, 12, 5, 3, '#A6F4FF').par(6, 11, 3, 5, '#A6F4FF').r(10, 17, 4, 1, '#A6F4FF').par(9, 16, 1, 1, '#A6F4FF')


def zetamel():
	g = Grilla()
	g.r(6, 1, 12, 2, PELO).r(4, 3, 16, 3, PELO).r(3, 6, 18, 8, PELO).r(2, 14, 20, 8, PELO).r(1, 20, 22, 4, PELO)
	g.r(6, 7, 12, 10, '#FFE7C9').r(7, 17, 10, 1, '#FFE7C9')
	g.r(6, 7, 12, 1, PELO).r(6, 8, 1, 2, PELO).r(9, 8, 2, 1, PELO).r(13, 8, 2, 1, PELO).r(17, 8, 1, 2, PELO)
	g.par(7, 10, 3, 4, NEGRO).par(8, 12, 2, 2, '#8A4B2A').par(7, 10, 1, 1, BLANCO)
	g.par(6, 14, 2, 1, ROSA).r(11, 15, 2, 1, '#D9667F')
	g.r(10, 18, 4, 1, '#FFE7C9').r(9, 19, 6, 1, NEGRO)
	g.r(6, 20, 12, 9, '#7A7266').par(4, 21, 2, 7, '#6A6358')
	for i in range(4):
		g.r(7 + i * 3, 21 + i * 2, 2, 1, '#938A7C')
	g.par(4, 17, 1, 5, '#A06BF0')
	g.r(4, 28, 2, 2, '#FFE7C9').r(18, 26, 2, 2, '#C9CEE0').r(18, 28, 2, 2, '#EEF1FA').r(19, 27, 1, 1, '#A06BF0')
	g.par(7, 29, 4, 6, '#D9B8FF').r(8, 31, 1, 1, '#FFD84A').r(14, 30, 1, 1, '#FFD84A').r(15, 33, 1, 1, '#FFD84A')
	return g.par(6, 35, 5, 1, BLANCO).par(6, 36, 5, 1, ROSA)


def joltik():
	gris, oscuro = '#9A95A6', '#7E798B'
	g = Grilla()
	g.par(3, 1, 2, 6, gris).par(5, 3, 2, 4, gris).par(4, 3, 2, 4, ROSA).par(7, 5, 1, 2, gris)
	g.r(3, 7, 18, 10, gris).r(4, 6, 16, 1, gris).r(5, 17, 14, 1, gris)
	g.r(4, 8, 2, 1, oscuro).r(18, 9, 2, 1, oscuro).r(8, 6, 1, 1, oscuro)
	g.r(11, 6, 2, 4, BLANCO).r(10, 10, 4, 3, BLANCO).r(7, 14, 10, 4, BLANCO)
	g.par(5, 9, 5, 1, NEGRO).par(5, 10, 5, 1, '#5E596B').par(5, 11, 5, 2, '#F2A01E').par(7, 11, 1, 2, NEGRO).par(4, 11, 1, 2, NEGRO)
	g.par(4, 14, 2, 1, ROSA).r(11, 14, 2, 1, '#FF7F9C').r(10, 16, 1, 1, NEGRO).r(13, 16, 1, 1, NEGRO).r(11, 15, 2, 1, NEGRO)
	g.r(5, 18, 14, 11, NEGRO).par(3, 19, 2, 8, '#2B2636').par(8, 18, 2, 3, BLANCO).r(10, 18, 4, 4, BLANCO)
	g.r(11, 19, 2, 9, '#E3263A').r(10, 19, 4, 1, '#E3263A').par(3, 27, 2, 2, BLANCO)
	g.par(7, 29, 4, 5, gris).par(6, 34, 5, 2, BLANCO).par(7, 35, 1, 1, NEGRO).par(9, 35, 1, 1, NEGRO)
	return g


def copito():
	oreja = '#FFEBC8'
	g = Grilla()
	g.r(9, 1, 7, 2, BLANCO).r(7, 2, 10, 3, BLANCO).r(6, 5, 12, 2, BLANCO).r(5, 7, 14, 10, BLANCO).r(6, 17, 12, 2, BLANCO)
	g.par(2, 9, 3, 10, oreja).par(1, 11, 1, 6, oreja).par(3, 8, 2, 1, oreja).par(2, 19, 2, 1, oreja)
	for x, y in ((10, 2), (13, 3), (8, 4), (15, 5), (9, 7), (13, 7), (6, 8), (17, 8), (6, 17), (16, 18)):
		g.r(x, y, 2 if x % 2 else 1, 1, SOMBRA)
	g.par(7, 10, 3, 4, NEGRO).par(7, 10, 1, 1, BLANCO).par(8, 12, 1, 1, '#8A4B2A')
	g.par(5, 14, 2, 1, ROSA).r(11, 13, 2, 2, NEGRO).r(10, 16, 1, 1, NEGRO).r(13, 16, 1, 1, NEGRO).r(11, 17, 2, 1, NEGRO)
	g.r(6, 19, 12, 2, FUCSIA).r(11, 21, 2, 2, '#3BD3EE')
	g.r(5, 21, 6, 8, BLANCO).r(13, 21, 6, 8, BLANCO).r(11, 23, 2, 6, BLANCO).par(4, 22, 1, 5, BLANCO)
	for x, y in ((6, 23), (15, 22), (9, 26), (13, 27), (17, 25), (5, 27)):
		g.r(x, y, 2, 1, SOMBRA)
	return g.par(6, 29, 4, 3, BLANCO).par(6, 31, 1, 1, NEGRO).par(8, 31, 1, 1, NEGRO)


# Párpados: tapan los ojos un instante. (x, y, ancho, alto, color) sobre la grilla de cada uno.
PARPADOS = {
	'zetamel': [(7, 10, 3, 3, '#FFE7C9'), (14, 10, 3, 3, '#FFE7C9')],
	'joltik': [(5, 11, 5, 1, '#5E596B'), (14, 11, 5, 1, '#5E596B')],
	'copito': [(7, 10, 3, 3, BLANCO), (14, 10, 3, 3, BLANCO)],
	'claudito': [(7, 17, 3, 2, NEGRO), (14, 17, 3, 2, NEGRO)], 'geppeto': [(5, 12, 5, 1, NEGRO), (14, 12, 5, 1, NEGRO)],
	'dseek': [(5, 11, 5, 3, NEGRO), (14, 11, 5, 3, NEGRO)],
}
ALTURA = {'zetamel': 37, 'joltik': 36, 'copito': 32, 'claudito': 36, 'geppeto': 36, 'dseek': 36}
