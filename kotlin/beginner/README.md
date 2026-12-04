# Ejercicios y proyectos Kotlin para principiantes

Esta carpeta contiene aplicaciones pequeñas de consola. Dos proyectos incluyen una tarea
Gradle `run`; `sistema-registro` se puede compilar con Gradle y ejecutar desde un IDE Kotlin.

| Proyecto | Tipo | Ejecución |
| --- | --- | --- |
| [quiz-ciencias](./quiz-ciencias/README.md) | Quiz interactivo de física | `.\gradlew.bat run` |
| [sheldon-rock-paper-scissors](./sheldon-rock-paper-scissors/README.md) | Piedra, papel, tijeras, lagarto, Spock | `.\gradlew.bat run` |
| [sistema-registro](./sistema-registro/README.md) | Control de asistencia a eventos académicos con QR | `.\gradlew.bat build`; ejecutar `Main.kt` desde IntelliJ IDEA |

Ejecuta cada comando desde la carpeta del proyecto correspondiente. Se requiere un JDK
compatible con la versión de Kotlin indicada en su `build.gradle.kts`.
