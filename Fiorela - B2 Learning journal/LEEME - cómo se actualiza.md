# Cuaderno de Fio (HTML): cómo se actualiza

**Archivo para Fio:** `Fio's B2 Journal.html`. Es un solo archivo, funciona sin internet y se ve bien en el celular. Envíaselo por WhatsApp después de cada clase; ella lo abre con el navegador.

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

## Artifact (claude.ai)
El cuaderno también está publicado como artifact privado: https://claude.ai/artifact/URFVuSoYdM4yVvPyT8kPwS
Después de cada clase, Claude lo republica en ese mismo enlace (no crea uno nuevo). Si quieres que Fio lo vea ahí, compártelo tú desde el botón Share del artifact; si no, sigue enviándole el archivo HTML por WhatsApp.
