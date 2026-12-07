# Web Development

Repositorio de aprendizaje, documentación y experimentos sobre desarrollo web, Kotlin,
Android, análisis de datos y tecnologías móviles.

## Índice

- [Documentación](#documentación)
- [Ejemplos de Kotlin](#ejemplos-de-kotlin)
- [Pruebas móviles](#pruebas-móviles)
- [Ejecución rápida](#ejecución-rápida)
- [Requisitos](#requisitos)
- [Estado del repositorio](#estado-del-repositorio)

## Contenido por carpeta

| Carpeta | Contenido |
| --- | --- |
| [docs/languages](./docs/languages/README.md) | Kotlin, TypeScript, Rust, Go y tendencias emergentes. |
| [docs/frameworks](./docs/frameworks/README.md) | Flutter, Tokio, Gin, Laravel, Spring, Android Studio y Cordova. |
| [kotlin](./kotlin/README.md) | Ejercicios, cursos, aplicaciones de consola y análisis de datos en Kotlin. |
| [testing/hyperos](./testing/hyperos/README.md) | Smoke tests para Android nativo y Cordova en dispositivos HyperOS. |
| [configuration](./configuration/Readme%20.md) | Ideas y configuración de un ecosistema integrado de datos y analítica. |

## Documentación

- [Lenguajes y tecnologías emergentes](./docs/languages/README.md)
- [Frameworks y runtimes](./docs/frameworks/README.md)
- [Guía de Android Studio](./docs/frameworks/android-studio.md)
- [Guía de Cordova](./docs/frameworks/cordova.md)
- [Configuración de Linux](./docs/frameworks/linux.md)

## Ejemplos de Kotlin

La carpeta [kotlin](./kotlin/README.md) contiene los siguientes ejemplos:

| Proyecto | Propósito |
| --- | --- |
| [basic_example](./kotlin/basic_example/Readme.md) | Servidor web básico con Gradle y Ktor. |
| [kotlin-essential-training](./kotlin/kotlin-essential-training/Readme.md) | Ejercicios por temas: variables, funciones, colecciones, clases e interfaces. |
| [02-Kotlin Koans](./kotlin/kotlin-essential-training/02-Kotlin%20Koans/README.md) | Ejercicios prácticos organizados por conceptos. |
| [quiz-ciencias](./kotlin/beginner/quiz-ciencias/Readme.md) | Quiz de física ejecutado desde consola. |
| [sheldon-rock-paper-scissors](./kotlin/beginner/sheldon-rock-paper-scissors/) | Piedra, papel o tijera. |
| [sistema-registro](./kotlin/beginner/sistema-registro/) | Ejemplo básico de registro de datos. |
| [kotlin-for-data-analysis](./kotlin/kotlin-for-data-analysis/Readme.md) | Pipeline con DataFrame, Kandy, Ktor, Exposed y coroutines. |
| [opensourcephysics](./kotlin/opensourcephysics/Readme.md) | Diseño para migrar simulaciones físicas a Android con Compose. |
| [test-kotlin](./kotlin/test-kotlin/Readme.md) | Proyecto Kotlin mínimo para pruebas. |

## Pruebas móviles

- [Android smoke test](./testing/hyperos/android-smoke/README.md): compila, instala y abre
  una aplicación Android mínima.
- [Cordova smoke test](./testing/hyperos/cordova-smoke/README.md): genera y ejecuta una
  aplicación híbrida con Apache Cordova.

Consulta también [las instrucciones específicas para HyperOS](./testing/hyperos/README.md).

## Ejecución rápida

Ejecuta los proyectos desde Windows usando los scripts incluidos:

```powershell
# Ejemplo básico con Ktor
cd kotlin\basic_example
.\gradlew.bat run

# Análisis de datos
cd ..\kotlin-for-data-analysis
.\gradlew.bat run

# Android smoke test
cd ..\..\testing\hyperos\android-smoke
gradle test
gradle assembleDebug

# Cordova smoke test
cd ..\cordova-smoke
npm install
npx cordova build android
```

Los proyectos bajo `kotlin/kotlin-essential-training` contienen módulos independientes.
Abre la carpeta correspondiente en IntelliJ IDEA o ejecuta su script Gradle cuando esté disponible.

## Requisitos

- **Kotlin y Android:** JDK 11 o superior, Android Studio y Android SDK.
- **Ejemplos Gradle:** Gradle Wrapper incluido en la mayoría de proyectos.
- **Cordova:** Node.js, npm y el SDK de Android.
- **Dispositivos físicos:** `adb` disponible en `PATH` y depuración USB autorizada.

Consulta [la guía de configuración de Android Studio](./docs/frameworks/android-studio.md)
para Android y [la guía de Linux](./docs/frameworks/linux.md) para herramientas adicionales.

## Estado del repositorio

Este repositorio combina material educativo, proyectos ejecutables y notas de arquitectura.
No todos los proyectos tienen el mismo nivel de preparación:

- Los directorios `kotlin/beginner` y `kotlin/kotlin-essential-training` sirven para práctica.
- `kotlin/kotlin-for-data-analysis` es el ejemplo más amplio de procesamiento de datos.
- `testing/hyperos` contiene smoke tests de compatibilidad, no una suite completa.
- Las carpetas `docs` son referencias técnicas y no módulos ejecutables.

