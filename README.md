<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cabecera-oscuro.svg">
  <img src="assets/cabecera-claro.svg" width="100%" alt="Stephanie Velarde. Desarrollo software, lo testeo y lo hago sonar. Un piano roll animado toca una progresión de acordes.">
</picture>

**Soy tecnología que ama la música, y música que ama la tecnología.**

También soy una hechicera capaz de hacer realidad lo que nos propongamos. Construyo automatizaciones y agentes de IA, y los pruebo para que no inventen ni rompan nada. Sí, mis hechizos tienen tests.

## Mi equipo de agentes

<img src="assets/equipo.svg" width="100%" alt="Mi equipo en pixel art. Yo tengo la idea y decido, Joltik ordena y supervisa, consulto a Claudito, Geppeto y D-Seek, y Copito Kun escribe el guion. Lo que no pasa las pruebas se corrige, y yo doy la salida.">

La única humana soy yo. Así trabajamos:

- **Yo dirijo.** Las ideas, las decisiones y el último OK son míos.
- **Consulto varios motores.** Les llevo el mismo problema a Claudito (Claude), Geppeto (GPT) y D-Seek (DeepSeek), comparo sus respuestas y elijo. Si uno se equivoca, los otros me ayudan a verlo.
- **Claudito construye conmigo.** Escribimos el código, lo probamos y lo documentamos con Claude Code y Cursor.
- **Joltik y Copito Kun tienen rol propio.** Son los agentes de la Empresa ZML, mi proyecto en construcción: Joltik supervisa y me trae las decisiones, Copito Kun escribe los guiones.

**Antes de escribir código hay plan:** idea, investigación, alcance, primera versión, pruebas y salida. Cada etapa cierra con un informe de qué se hizo, qué se probó y qué falta. Cuando sale, vuelve a empezar: ahí está la mejora de la mejora.

## Cómo logro que un agente sea confiable

<img src="assets/terminal.svg" width="100%" alt="Controles de Copito Kun antes de salir en vivo: más de 200 pruebas automáticas pasan, el modo ensayo no toca nada real, los eventos repetidos se ignoran, si falta un dato no le saca el rol a nadie, hay freno de emergencia y el OK final lo doy yo.">

| Concepto | Cómo lo uso |
|---|---|
| **Diseño multiagente** | Un rol por agente, con entrada, salida y límites escritos |
| **Human-in-the-loop** | Nada se publica ni toca producción sin mi aprobación |
| **Contraste entre modelos** | Consulto varios motores sobre lo mismo antes de decidir |
| **MCP y herramientas** | Conecto agentes con tickets, repositorios, documentos y calendario |
| **Trazabilidad** | Cada afirmación apunta a su evidencia; si no hay, se marca |
| **Idempotencia** | Un evento que llega dos veces cuenta una sola vez |
| **Regresión** | Cada error corregido deja un test para que no vuelva |

## Qué podés pedirme

| Si te pasa esto | Hago esto | Te queda |
|---|---|---|
| Hay trabajo repetido que se come el día | Miro el proceso y marco qué conviene automatizar y qué no | Un mapa con prioridades |
| Ya sabés qué querés automatizar | Construyo el agente, el bot o la integración | Una primera versión andando y probada |
| Tenés IA, pero no sabés si confiar | La pongo a prueba con casos reales y busco dónde falla | Los riesgos y cómo corregirlos |
| Querés algo que la gente recuerde | Creo experiencias interactivas, en vivo o en 3D | Una pieza única para tu marca |

Empezamos por algo chico que se pueda medir. Si funciona, crece.

## Automatización y agentes

<p>
  <img src="assets/tarjeta-radar.svg" width="410" alt="Radar de tickets: revisa la cola cada 30 minutos, clasifica lo nuevo y arma el análisis. Una persona aprueba.">
  <img src="assets/tarjeta-carrera.svg" width="410" alt="Agente que no inventa: adapta un CV a cada oferta con datos reales. Si falta un dato, lo marca. Más de 200 controles.">
  <img src="assets/tarjeta-copito.svg" width="410" alt="Copito Kun: bot que une mi Discord con Kick, vincula cuentas, da roles y cuida los datos. Node.js, discord.js y Streamer.bot.">
  <a href="https://github.com/stephaniemelisav/zetamel-overlays"><img src="assets/tarjeta-overlays.svg" width="410" alt="zetamel-overlays: personajes 3D que escuchan mi voz y al chat en vivo. JavaScript, Three.js y WebSocket."></a>
</p>

El radar empezó como una idea mía para no perder ningún ticket en un equipo de soporte. Lo armé en mi máquina, funcionó, y el equipo lo tomó como base de su propio bot.

## Lo último del laboratorio

<p>
  <img src="assets/tarjeta-baul.svg" width="410" alt="Baúl Zetamel: realidad aumentada. Hago una pose o digo una frase, y el objeto aparece en 3D. MediaPipe, Three.js y Web Workers.">
  <img src="assets/tarjeta-jam.svg" width="410" alt="Jam ZML: una banda 3D que toca con vos. Le hablás, improvisás y todo queda en tono. Web Audio, Three.js, voz y MIDI.">
  <a href="https://github.com/stephaniemelisav/fl-studio-python-scripting"><img src="assets/tarjeta-fl-studio.svg" width="410" alt="fl-studio-python-scripting: tres scripts en Python para componer en el piano roll, con acordes, inversiones y 25 progresiones."></a>
  <a href="https://github.com/stephaniemelisav/InmuneGame"><img src="assets/tarjeta-inmunegame.svg" width="410" alt="InmuneGame, La Previa: historia que se ramifica con cada decisión. Hice motor, pantallas y tests en un equipo de tres. Kotlin y Jetpack Compose."></a>
</p>

Uso este GitHub para guardar mis productos de laboratorio, al menos los que me acuerdo de subir, jaja. Ya voy a publicar más.

Las tarjetas de overlays, FL Studio e InmuneGame llevan al código. El resto es privado por ahora: pedime una demo.

<sub>El piano roll de arriba también es código mío: cada día, una GitHub Action ejecuta [mi script de FL Studio](https://github.com/stephaniemelisav/fl-studio-python-scripting/blob/main/piano-roll-scripts/progresiones-por-genero.pyscript) y dibuja las notas que devuelve. [Así funciona](generador/cabecera.py).</sub>

## Cómo programo

**Los datos van aparte del motor.** Para sumar un ritmo nuevo agrego una línea y no toco la lógica.

```python
RHYTHM_PATTERNS = {
	'Regular (1 acorde por compas)': {'split_beat': None, 'split_ratio': 0},
	'Anticipar el acorde siguiente (ultimo tiempo)': {'split_beat': 4, 'split_ratio': 1.0},
	'Corte doble en el 3er tiempo': {'split_beat': 3, 'split_ratio': 0.5},
	'Corte doble en el ultimo tiempo': {'split_beat': 4, 'split_ratio': 0.5},
}
```

<sub>[progresiones-por-genero.pyscript](https://github.com/stephaniemelisav/fl-studio-python-scripting/blob/76dd931be938fbfac36404b1e1ca04a48ba3b22f/piano-roll-scripts/progresiones-por-genero.pyscript#L138)</sub>

**El estado no se pisa.** Cada decisión devuelve una partida nueva, así que la lógica se prueba sin abrir el celular.

```kotlin
fun elegir(indice: Int): Historia {
    // Ignora toques repetidos y opciones que no existen.
    if (terminada || elegida != null) return this
    val opcion = actual.opciones.getOrNull(indice) ?: return this
    return copy(elegida = opcion, recorrido = recorrido + Paso(actual, opcion))
}
```

<sub>[Historia.kt](https://github.com/stephaniemelisav/InmuneGame/blob/85a5c2beb2313f5d405965e7e237b17c6a7ad33e/app/src/main/java/com/example/tpjuego/game/Historia.kt#L41) y [sus 10 tests](https://github.com/stephaniemelisav/InmuneGame/blob/85a5c2beb2313f5d405965e7e237b17c6a7ad33e/app/src/test/java/com/example/tpjuego/game/HistoriaTest.kt)</sub>

## Con qué trabajo

| Área | Herramientas |
|---|---|
| **IA y agentes** | Claude Code, Cursor, MCP, agentes y skills propias, diseño de prompts. GPT y DeepSeek para contrastar |
| **Automatización** | APIs, webhooks, bots, eventos en tiempo real, tareas programadas, GitHub Actions |
| **Lenguajes** | Python, JavaScript y Node.js, Kotlin, SQL, Java, C# y .NET |
| **Tiempo real y 3D** | Three.js, MediaPipe, Web Audio, WebSocket, OBS, Streamer.bot |
| **Datos** | SQL Server, MySQL, PostgreSQL, SQLite, Firebase, Power BI |
| **Nube** | AWS: IAM, EC2, S3, RDS, Lambda, CloudFormation. Sigo sumando y preparo Cloud Practitioner |
| **Calidad** | Playwright, JUnit, Azure DevOps, pruebas funcionales, de integración, regresión, performance y APIs |

## De dónde vengo

Todo empezó con un Windows 98, el MAME32, el Forsaken y un Vice City portable. A los 14 ya sabía que lo mío era la tecnología. En la secundaria técnica programaba con hoja y lapicera, y desde ahí no paré: me formé en Desarrollo de Software, sigo con Análisis de Sistemas en la UTN y todos los días aprendo algo de lo que se viene.

El arte y la música van conmigo en el mismo viaje. Por eso acá hay agentes de IA al lado de un piano roll.

Pasé por soporte de aplicaciones, análisis funcional, calidad y desarrollo. Por eso puedo seguir un problema desde lo que le pasa al usuario hasta la consulta en la base de datos.

## Colaboremos

Seguime para estar en contacto. Si sos un equipo, una empresa o un cliente con algo para mejorar, o te interesa crear algo juntos, estoy a disposición, amigos tecnos.

Escribime por [LinkedIn](https://www.linkedin.com/in/melisavelarde/) o pasá a verme construir en vivo en [Twitch](https://twitch.tv/zetamel).
