# Cuaderno de Fio (HTML): cómo se actualiza

**Para Fio hay un solo link:** https://plagunal.github.io/CLASSES/fio/ (GitHub Pages). Ahí está siempre la última versión; no hace falta mandarle archivos. `Fio's B2 Journal.html` es la copia local.

## Qué sale automático
- **Word families** → de `4 - Vocabulary\Word families - my notebook.xlsx`
- **Puntajes (Progress)** → de `progress.xlsx` (solo fecha, paper, tarea y puntaje; no salen las notas para ti ni la escala)

## Qué se edita a mano (lo hace Claude después de cada sesión)
`journal_data.py` contiene:
- `RECAPS`: una ficha por clase. Al final de la lista hay una **PLANTILLA** comentada para copiar.
- `NEXT_CLASS`: la ficha "Next class".
- `MISTAKES`: errores reescritos para la alumna, con la regla, un ejemplo mejor y una práctica.
- `TOPICS`: vocabulario por los 8 temas B2 (solo palabras vistas en clase).
- `GRAMMAR`, `UOE`, `SPEAKING`, `WRITING_*`, `HOMEWORK`, `STRENGTHS` / `TO_IMPROVE`.

Estados: `done` = hecho en clase · `pend` = pendiente · `check` = por revisar en clase.

## Regenerar
```
python -X utf8 build_journal.py
```

## Nunca va en el cuaderno
La decisión B1/B2, la conversión a la escala Cambridge, los pagos y las notas internas del profile/error log.

## Dónde se publica
Solo en GitHub (repositorio https://github.com/plagunal/CLASSES, carpeta local `D:\Documentos\.PClaude\CLASSES`). Después de cada clase Claude regenera el HTML, lo copia a `CLASSES\fio\index.html` y a `CLASSES\Fiorela - B2 Learning journal\`, y lo sube. El artifact de claude.ai se eliminó el 14 dic 2026.
