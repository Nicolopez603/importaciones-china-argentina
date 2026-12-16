# Calculadora de una importación para reventa

Para buscar experiencias por tema y comunidad usá el [explorador de foros](buscar-foros.html). Los dos archivos HTML funcionan al descargarlos y abrirlos en el navegador.

**[Abrir el archivo en GitHub](calculadora.html)** y usar el botón de descarga del archivo original. Abrí el HTML descargado con tu navegador. También podés bajar el repositorio desde Code → Download ZIP y abrir el archivo en la carpeta herramientas. GitHub normalmente muestra el código al navegar al archivo.

Funciona localmente, sin instalación, credenciales ni conexiones externas. No guarda los cambios al cerrar. Exportá el CSV o elegí imprimir para guardar un PDF. El CSV usa punto y coma y coma decimal.

## Primero probá el ejemplo

1. Con los valores iniciales, verificá USD 730 de caja, USD 6,84 por unidad apta y 11,32% de margen. El adverso combina subas de flete y dólar con cinco bajas adicionales. [Cuenta a mano](../casos/lote.md).
2. Cambiá a cero la suba del tipo de cambio. El margen adverso debería quedar en 4,54%. Poné en cero también las bajas adicionales y queda en 7,89%.
3. Seleccioná **Empezar en blanco** para tu propio caso. Ingresá sólo importes conocidos, incluido cero cuando esté justificado. Si falta un costo, pedí un rango y simulá ambos extremos.

## Qué cargar

Usá una variante por corrida. Para un lote mixto, [prorrateá](../costos/costo-puesto.md) el transporte y los gastos comunes. Ingresá todos los cargos del lote en USD equivalentes. Los tributos totales incluyen el componente computable, que se carga otra vez en la casilla de crédito para separarlo, sin aumentar el desembolso. Usá pesos para la venta y sus gastos. El tipo de conversión y los escenarios son tuyos.

La herramienta mantiene fijos los otros importes en dólares al cambiar el flete y el tipo de cambio. [Revisá el tratamiento de las comisiones](../costos/precio.md) y repetí con otra preliquidación si cambia la base imponible. El objetivo se compara sin redondear. La caja para recibir es distinta del [máximo déficit acumulado](../costos/caja.md).

**Verificación técnica opcional.** Con Node.js 18 o posterior ejecutá `node pruebas/calculadora.cjs` desde la raíz. No requiere instalar paquetes. La prueba evalúa las mismas fórmulas y acciones del archivo con una página simulada.

---

[Inicio](../README.md) · [Índice](../INDEX.md) · [Fuentes y vigencia](../fuentes/README.md) · Revisión 16/12/2026
