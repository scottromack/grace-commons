// A shim the build writes: the generated tests' runtime, pointed at the render's runtime (AI-built),
// with each bound the page declares at the page's own default.
import { rt as shared } from "../../runtime/runtime.js";
export const rt = { ...shared, descriptionCap: 1024, noteCap: 4096 };
