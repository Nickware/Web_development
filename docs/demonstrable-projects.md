# Recomendaciones para proyectos demostrables

Esta guía propone proyectos cuyo comportamiento se pueda ejecutar, observar y reproducir.
Los resultados esperados que siguen describen el contrato del código o los datos de muestra;
no sustituyen el registro de una ejecución real.

## Entorno de ejecución

Aunque el equipo anfitrión use Windows, ejecuta los comandos de esta guía desde la terminal
Bash del entorno Linux de desarrollo. El repositorio debe estar accesible allí y el JDK debe
estar instalado en ese entorno. Usa las rutas Linux y los Gradle Wrappers `./gradlew`; no
ejecutes `gradlew.bat` desde PowerShell para estas demos.

## Qué hace demostrable un proyecto

Antes de presentarlo como completo, documenta:

1. **Caso de uso y alcance:** qué problema resuelve y qué no incluye.
2. **Requisitos y entorno:** sistema operativo, JDK/SDK, versiones y servicios necesarios.
3. **Comando exacto:** desde qué carpeta se ejecuta y cómo detener o limpiar el proyecto.
4. **Entradas reproducibles:** archivos de muestra, valores y configuración utilizada.
5. **Resultado esperado verificable:** salida de consola, respuesta HTTP, archivo creado o pantalla.
6. **Resultado observado:** fecha, commit, código de salida, captura o log de la ejecución.
7. **Pruebas automatizadas:** casos normales y al menos un caso de error relevante.

Separa siempre el **resultado esperado** del **resultado observado**. Si la ejecución no se
ha repetido en el entorno descrito, indícalo como pendiente de verificación. Evita depender
de APIs públicas, datos aleatorios o servicios externos en la ruta principal de la demo;
cuando sean necesarios, ofrece un modo local con fixtures deterministas.

## Casos recomendados

### 1. Servicio HTTP mínimo con Ktor

**Base existente:** [basic_example](../kotlin/basic_example/README.md).

**Caso de uso:** demostrar cómo iniciar un servicio y comprobar desde un cliente que responde.
El código actual escucha en el puerto `9590` y responde a `GET /`.

Desde la raíz del repositorio:

```bash
cd kotlin/basic_example
./gradlew run
```

En otra terminal, consulta la ruta:

```bash
curl -i http://localhost:9590/
```

**Resultado esperado según el código:** estado HTTP `200` y cuerpo `¡Ktorx funciona! 🌐`.
Para documentar una ejecución real, registra el resultado que devolvió `curl` y agrega
una prueba HTTP automatizada que verifique el estado y el cuerpo.

**Prioridad:** alta. Es una demo pequeña, rápida y no requiere base de datos ni credenciales.

### 2. Análisis reproducible de ventas con CSV y JSON

**Base existente:** [kotlin-for-data-analysis](../kotlin/kotlin-for-data-analysis/README.md),
con datos en `data/sample_sales.csv` y `data/sample_products.json`.

**Caso de uso:** cargar datos locales, calcular métricas por región o categoría y generar
un reporte y visualizaciones.

Los fixtures actuales contienen **12 ventas**, **12 productos** y un total de ventas de
**1910.71**. Esos valores se pueden usar como aserciones de referencia, después de comprobar
que el cálculo de la aplicación produce los mismos resultados.

**Trabajo necesario antes de presentarlo como demo completa:**

- Completar y validar las dependencias de base de datos usadas por `DatabaseAnalyzer`.
- Añadir un modo local determinista que no dependa de servicios HTTP externos.
- Hacer que la exportación escriba realmente los CSV que anuncia el reporte.
- Documentar la salida, los archivos generados y los errores esperados.
- Reducir o configurar la espera de monitoreo en tiempo real para que la demo no requiera
  dos minutos por ejecución.

**Prioridad:** media. Es una buena demo de datos una vez que su ruta local sea repetible.

### 3. Smoke test móvil en un dispositivo HyperOS

**Bases existentes:** [Android smoke test](../testing/hyperos/android-smoke/README.md) y
[Cordova smoke test](../testing/hyperos/cordova-smoke/README.md).

**Caso de uso:** comprobar que una aplicación de prueba compila, se instala, se abre y muestra
contenido en un dispositivo real. El ejemplo nativo muestra `HyperOS smoke test` y
`Instalacion y arranque: OK`; Cordova presenta una pantalla de WebView.

Para cada ejecución, registra modelo del teléfono, versión de HyperOS y Android, nivel de API,
comando de compilación/instalación, resultado de arranque y cualquier log o captura relevante.
Un resultado en emulador no debe presentarse como verificación en un dispositivo HyperOS real.

**Prioridad:** alta para demostrar compatibilidad móvil; requiere dispositivo físico y una
ejecución documentada por modelo.

## Formato sugerido para registrar una ejecución

Usa una tabla como esta en el README del proyecto:

| Campo | Valor |
| --- | --- |
| Proyecto y commit | Nombre del proyecto y hash probado |
| Entorno | Sistema operativo, JDK/SDK y versiones relevantes |
| Comando | Comando exacto y carpeta desde la que se ejecutó |
| Entradas | Fixtures, parámetros o dispositivo utilizado |
| Esperado | Criterio observable y medible |
| Observado | Salida real, código de salida y enlaces a capturas/logs |
| Estado | Pendiente, aprobado o fallido |

Actualiza el resultado observado solo después de repetir el procedimiento. Si falla, conserva
el error y el entorno para que otra persona pueda reproducirlo.
