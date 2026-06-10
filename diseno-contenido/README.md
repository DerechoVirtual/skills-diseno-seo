# skills-contenido-dv — Diseño de contenido (Derecho Virtual)

Colección de **Agent Skills de Claude**. Cada carpeta es una skill autónoma con su `SKILL.md`.

## Instalación

Copia la carpeta de la skill a tu directorio de skills:

```
~/.claude/skills/<nombre-skill>/
```

## Catálogo (7 skills)

| Skill | Qué hace |
|---|---|
| `carruseles-ia` | >- |
| `gamma-derecho-virtual` | Crear presentaciones de Gamma para Carlos Rivero / Derecho Virtual con sus reglas fijas (copy literal preservado, modelo imagen Nano Banana 2, theme azul claro,… |
| `infografias-clases-dv` | Genera infografías educativas para clases/temarios/tips trampa de oposiciones de Derecho Virtual con gpt-image-2. Reglas FIJAS NEGOCIABLES NUNCA — fondo marrón … |
| `miniatura-clase-directo-ia` | Genera miniaturas (thumbnails) para CLASES EN DIRECTO de 'IA Para Abogados' / Derecho Virtual. Carlos a la izquierda (foto modelo en assets/), texto del título … |
| `miniaturas-youtube-ia-abogados` | >- |
| `ppt-master` | > |
| `presentaciones-webinarios` | Asesor estratégico para construir webinars en directo de Carlos Rivero / Derecho Virtual siguiendo el framework Hormozi + Andrés Millán (5 fases, 55-60 min de c… |

## Notas
- Las API keys se leen de variables de entorno; **no** hay credenciales en el código.
- Se excluyeron outputs generados, ejemplos pesados y binarios grandes; las imágenes se optimizaron a <1 MB.
