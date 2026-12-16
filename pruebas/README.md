# Pruebas de la base

Ejecutá desde la raíz con Python 3.9 o posterior y Node.js 18 o posterior. No se instalan paquetes. Las pruebas funcionan sin conexión.

```sh
python3 pruebas/validar.py
node pruebas/calculadora.cjs
node pruebas/buscador.cjs
```

- [Validación documental](validar.py) revisa destinos de los enlaces internos, alcance desde el inicio, estructura de los CSV y correspondencia entre el registro de casos y los módulos. Las URL externas se controlan por formato. La vigencia requiere abrir la fuente.
- [Calculadora](calculadora.cjs) ejercita el caso, mínimos, créditos, escenarios, edición y exportación sin cargar sitios externos.
- [Buscador](buscador.cjs) prueba el índice, los filtros, las coincidencias sin acentos y el restablecimiento.
- Tras editar el [registro](../foros/evidencia.json), corré `python3 herramientas/generar_foros.py` para regenerar las cinco guías y el buscador. Revisá manualmente los índices y las cifras publicadas.

Los controles de HTML usan una interfaz de prueba simulada. No validan el diseño visual en cada navegador ni certifican que la información de un tercero siga vigente.
