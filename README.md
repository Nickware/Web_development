# Web Development

Repositorio de aprendizaje con ejercicios, ejemplos Kotlin ejecutables, pruebas móviles
y documentación técnica. Cada sección indica si contiene código ejecutable o material
de referencia.

## Ejercicios

- [Kotlin para principiantes](./kotlin/beginner/README.md): pequeños programas de consola.
- [Kotlin Essential Training](./kotlin/kotlin-essential-training/README.md): lecciones progresivas.
- [Kotlin Koans](./kotlin/kotlin-essential-training/02-Kotlin%20Koans/README.md): ejercicios guiados por pruebas.

Los Koans incluyen pruebas que fallan intencionalmente hasta que se completan los ejercicios.

## Proyectos ejecutables y ejemplos de código

- [Servidor Ktor](./kotlin/basic_example/README.md): aplicación Gradle que inicia un servidor local.
- [Análisis de datos en Kotlin](./kotlin/kotlin-for-data-analysis/README.md): ejemplo con DataFrame, Kandy y Ktor.
- [Pruebas móviles](./testing/README.md): smoke tests Android nativo y Cordova.
- [Ejemplo de gestión de estudiantes](./kotlin/test-kotlin/README.md): archivo Kotlin ejecutable desde un IDE; no es un build Gradle independiente.

Los programas de consola para principiantes están listados en [kotlin/beginner](./kotlin/beginner/README.md).

## Documentación y propuestas

- [Documentación técnica](./docs/README.md): lenguajes, frameworks y guías de configuración.
- [Configuración y arquitectura de datos](./configuration/README.md): guía de referencia, no una aplicación incluida.
- [Propuesta Open Source Physics](./kotlin/opensourcephysics/README.md): diseño de migración, no una app implementada.

## Ejecutar ejemplos

Requieren un JDK compatible. Desde PowerShell, ejecuta cada ejemplo desde su carpeta:

```powershell
# Servidor Ktor
Set-Location kotlin\basic_example
.\gradlew.bat run
```

```powershell
# Quiz de ciencias
Set-Location kotlin\beginner\quiz-ciencias
.\gradlew.bat run
```

```powershell
# Juego de consola
Set-Location kotlin\beginner\sheldon-rock-paper-scissors
.\gradlew.bat run
```

Para requisitos y comandos de compilación de Android o Cordova, consulta
[las instrucciones de pruebas móviles](./testing/hyperos/README.md).
