# The flags every Java run passes (unit `tooling: no Java run takes the window focus`, Scott 2026-12-08
# 10:03 PM Central): on macOS a JVM that loads any AWT class shows a Dock icon and takes the window focus.
# Source it and write "$JAVA" $JAVA_HEADLESS ...; tools/harness/java-flags.mjs holds the same list for node.
JAVA_HEADLESS="-Djava.awt.headless=true -Dapple.awt.UIElement=true"
