// The flags every Java run of the harness passes (unit `tooling: no Java run takes the window focus`, Scott
// 2026-12-08 10:03 PM Central): on macOS a JVM that loads any AWT class shows a Dock icon and takes the window
// focus; headless and UIElement keep it in the background. tools/java-headless.sh holds the same list for shell.
export const JAVA_HEADLESS = ["-Djava.awt.headless=true", "-Dapple.awt.UIElement=true"];
