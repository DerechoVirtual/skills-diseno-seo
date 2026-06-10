# Ejemplo de referencia: "Cómo usar Claude para Abogados — el sistema que te devuelve 15-20 horas semanales"

Este es el caso canónico que Carlos pegó al crear esta skill. Sirve como template mental cuando trabajemos webinars de estructura similar (sistema/herramienta + transformación cuantificable + nicho profesional concreto). No copiar literal — usar para ver cómo se ven las 5 fases bien hechas y qué nivel de concreción esperar.

## Datos del caso

- **Audiencia**: abogados con bufete propio, generalmente 1-3 personas, en España.
- **Promesa**: aplicando un sistema de prompts y demos con Claude, recuperan 18-22 horas semanales sin perder facturación.
- **Quién lo da**: abogado real con bufete propio (Carlos en este ejemplo, o uno de sus colaboradores).
- **Duración**: 60 minutos (55-56 min de contenido + transición a oferta).

## Guión modelo (resumen, no literal)

### FASE 1 · Intro + Rapport (0-6 min)

**Minuto 0-1 · Hook**
> "Buenas. Soy [Nombre]. Llevo 11 años de bufete. Durante todos esos años hacía 55-60 h/semana. Hace 14 meses empecé a usar Claude en serio. Hoy facturo lo mismo trabajando 18-22 h menos a la semana."

**Minuto 1-3 · Promesa**
> "Esto no es un truco de productividad de 5 minutos. Es un sistema que he probado y refinado en mi propio bufete con casos reales. Hoy te enseño exactamente cómo lo hago, paso a paso, con ejemplos del último mes. Sin teoría. Solo lo que funciona."

**Minuto 3-5 · Por qué creerme**
> "Soy abogado colegiado, X casos llevados en los últimos 12 años, [credencial 2], [credencial 3]."

**Minuto 5-6 · Promesa de no-venta**
> "Os prometo que la próxima hora va a ser puro contenido aplicable. Si al final queréis profundizar, ya os contaré cómo. Pero hasta el minuto 56 esto es solo enseñanza."

### FASE 2 · Agitar dolor (6-13 min)

**Minuto 6-10 · Lista quirúrgica de dolores**
> "Voy a ser muy directo. La mayoría de abogados que conozco están perdiendo entre 18 y 25 horas semanales en tareas que no facturan directamente:
> - Revisar contratos de 50-80 páginas buscando cláusulas raras: 3-5 h/semana.
> - Investigar jurisprudencia para escritos: 4-6 h/semana.
> - Redactar la décima contestación a la demanda muy parecida a las anteriores: 3-4 h/semana.
> - Preparar alegatos desde cero cada vez: 2-3 h/semana.
> - Contestar emails de clientes que siempre preguntan lo mismo: 4-6 h/semana."

**Minuto 10-11 · Coste no recuperable**
> "Sumas. Son entre 16 y 24 horas semanales. Eso son 64-96 horas al mes. Eso son entre 700 y 1.150 horas al año. Eso son 5 años perdidos en una carrera de 30. Y esas horas no las vas a recuperar."

**Minuto 11-13 · Diferenciación por contraste**
> "Mientras tú las pierdes, hay abogados que ya las están recuperando y facturan más con menos esfuerzo. La diferencia no es que trabajen más. Es que usan una herramienta que razona mejor que el 95% de los abogados en tareas repetitivas. Y no es magia. Es un sistema."

### FASE 3 · Enseñanza pura (13-48 min) — 6 técnicas

Cada técnica: nombre → cuándo se usa → demo → prompt → output → mini-cierre.

**Técnica 1 (13-19 min) · Revisión de contratos como un abogado senior**

Cuándo: cuando recibes un contrato de la otra parte y tienes 30 minutos antes de la reunión.

Demo en pantalla: abrir Claude, pegar contrato (anonimizado), ejecutar el prompt:

```
Eres un abogado senior con 20 años de experiencia en derecho mercantil.
Revisa este contrato con lupa.

Tareas:
1. Identifica las 5 cláusulas más peligrosas para mi cliente.
2. Explica por qué son peligrosas y qué riesgo real suponen.
3. Propón redacción alternativa más protectora.
4. Marca cualquier cláusula que pueda ser abusiva según jurisprudencia reciente.

Contrato:
[pegar contrato]
```

Output mostrado en pantalla: las 5 cláusulas señaladas con su análisis.

Mini-cierre: "Esto solo te ahorra 1-2 horas por contrato. Si revisas 4 contratos a la semana, son 6-8 horas semanales recuperadas."

**Técnica 2 (19-25 min) · Redacción de escritos en minutos**

Cuándo: contestación a demanda, demanda nueva, alegaciones.

Prompt copy-paste:
```
Eres un abogado litigante experto en derecho civil.
Redacta una contestación a la demanda con la siguiente información:

[Datos del caso]
[Demanda completa anonimizada]

Requisitos:
- Tono firme pero respetuoso.
- Estructura clara: hechos, fundamentos de derecho, suplico.
- Cita 2-3 sentencias recientes relevantes (TS o AP).
- Sé conciso pero completo.
- Encaja en el formato LO 1/2025 (Tribunal de Instancia, no Juzgado).
```

Demo: ver el escrito redactado en pantalla en menos de 2 minutos. Carlos enseña su revisión: "esto NO se entrega tal cual. Yo le hago el control de calidad — pero la base ya está hecha. Ahorro: 2 horas por escrito."

Mini-cierre: "5 escritos al mes = 10 horas mensuales recuperadas."

**Técnica 3 (25-31 min) · Investigación jurisprudencial inteligente**

Cuándo: cualquier escrito que necesite jurisprudencia citada.

Prompt:
```
Actúa como investigador jurídico senior.
Busca y resume las 5 sentencias más relevantes del Tribunal Supremo y Audiencias Provinciales de los últimos 5 años sobre [tema concreto].

Para cada sentencia incluye:
- Número y fecha
- Resumen de los hechos
- Ratio decidendi
- Cómo se puede usar en mi caso
```

Importante: combinar con la skill `cendoj-jurisprudencia` o `vlex-jurisprudencia` para verificar que los ECLIs citados son reales y no inventados. **Aviso al asistente: Claude puede alucinar sentencias. Siempre verifica.** Esto da credibilidad — Carlos no oculta los riesgos.

Mini-cierre: "Investigación que antes me llevaba 3 horas, ahora 30 minutos."

**Técnica 4 (31-37 min) · Chain of Thought para estrategia de caso**

Prompt:
```
Vamos a razonar paso a paso como haría un abogado senior preparando un caso complejo.

Paso 1: Analiza los hechos.
Paso 2: Identifica las cuestiones jurídicas clave.
Paso 3: Busca posibles contraargumentos de la otra parte.
Paso 4: Diseña la estrategia procesal más fuerte.
Paso 5: Propón 3 líneas de ataque diferentes con sus riesgos y probabilidades.

Caso: [describir caso]
```

Demo: ver Claude desplegar el razonamiento. Mini-cierre: "Esto es lo que harías tú con una libreta y 2 horas. Lo tienes en 4 minutos."

**Técnica 5 (37-43 min) · Emails y comunicación con clientes**

Prompt:
```
Escribe un email a un cliente explicando el estado de su caso de forma clara, tranquilizadora y profesional.
Evita jerga jurídica excesiva pero mantén autoridad.
Incluye próximos pasos y plazos realistas.

Datos del caso: [datos]
Tono del cliente: [nervioso / informado / etc.]
```

Mini-cierre: "Tienes 30 clientes activos. Si cada uno te manda 1-2 emails a la semana, son 4-6 horas en respuestas. Reducidas a 1 hora con esto."

**Técnica 6 (43-48 min) · Anonimización + ética profesional**

Esta técnica NO es opcional — protege al asistente. Carlos enseña:

> "NUNCA subas datos reales del cliente. Esto es secreto profesional, art. 542.3 LOPJ. Sistema de anonimización en 8 segundos:
> 1. Buscar y reemplazar nombres → CLIENTE_1, CLIENTE_2.
> 2. Direcciones → DIRECCION_1.
> 3. DNIs → DNI_1, DNI_2.
> 4. Importes que sí pueden ir tal cual.
> 5. Subir el documento anonimizado a Claude.
> 6. Pegar el output, des-anonimizar manualmente."

Demo en pantalla: hacer la anonimización con un script o búsqueda-reemplazo.

Mini-cierre: "Sin esto, el sistema no es legal. Con esto, eres más rápido y más ético que la mayoría."

### FASE 4 · Por qué esto es diferente (48-52 min)

> "Lo que te he enseñado en los últimos 35 minutos no lo encuentras en YouTube ni en la mayoría de cursos. Esto es lo que uso yo todos los días, lo he refinado durante 14 meses con casos reales.
>
> Si lo tuvieras que aprender solo, te costaría fácilmente entre 6.000 y 9.000 € en tiempo perdido y errores. Yo me he comido esos errores por ti.
>
> Lo que te estoy dando hoy es el atajo que yo no tuve."

### FASE 5 · Prueba social (52-56 min)

> "Estos no son casos teóricos. Mira:
>
> - **Pedro Sánchez** (no el político 😉), abogado civil con bufete propio en Valencia: 118 → 167 horas facturables/mes en 4 meses. Sin contratar a nadie nuevo.
> - **Marta Gil**, laboralista en Madrid, 4 años de bufete: cierra expedientes un 40% más rápido y se ha cogido el primer agosto entero libre desde que abrió.
> - **Bufete García & Asociados**, 4 abogados en Sevilla: producen el doble y por fin pueden irse a las 18:00.
>
> Estos no son casos aislados. Son abogados normales que aplicaron exactamente lo que te he enseñado."

### Minuto 56 — fin del alcance

A partir de aquí Carlos abre la oferta. **No es trabajo de esta skill.**

## Por qué este ejemplo funciona

1. **Hook con cifra concreta** ("18-22 h menos") — específico, creíble.
2. **Dolor con números** (18-25 h/semana, 1.000 h/año) — el asistente los puede sumar mentalmente.
3. **6 técnicas cada una con prompt copy-paste** — el asistente sale con material aplicable.
4. **Demo en pantalla en cada técnica** — no son slides, es operativa real.
5. **Anonimización incluida** — Carlos protege al asistente y eso construye confianza.
6. **Testimonios con métrica** — no genéricos.
7. **Promesa de no-venta hasta el minuto 56** — el asistente baja la guardia y absorbe.

## Por qué este ejemplo NO sirve para todo

Si el webinar de Carlos NO es sobre IA + abogacía con sistema cuantificable, este ejemplo sobra. Carlos también monta directos:

- De **inversión / patrimonio** (más al estilo Millán: radiografía, 3 días, juegos para enseñar).
- De **oposiciones de Justicia** (más conferencia magistral con casos prácticos).
- De **carrera profesional / lanzar bufete** (más story-driven con caso central de un alumno).

En esos casos, mantener la estructura de 5 fases pero adaptar contenido. Esta skill cubre el qué (estructura + reglas), no el contenido específico de cada vertical de Carlos.
