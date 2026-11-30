// ai-built: a module hook for the generated tests run against a store (stored.sdd). Where GRACE_STORE names a store,
// a generated test's import of its service (`./<atom>_service.js`, from gen/<atom>.test.ts) is pointed at the
// atom's stored service (<atom>/<atom>.stored.ts), which runs each call through the runner. Nothing else moves.
export async function resolve(specifier, context, next) {
  const m = /^\.\/([a-z0-9_]+)_service\.[jt]s$/.exec(specifier); // tsx has already written .js as .ts
  if (process.env.GRACE_STORE && m && context.parentURL && /\/gen\/[a-z0-9-]+\.test\.ts$/.test(context.parentURL)) {
    const atom = new URL("..", context.parentURL).pathname.split("/").filter(Boolean).pop();
    return { url: new URL(`../${atom}.stored.ts`, context.parentURL).href, shortCircuit: true };
  }
  return next(specifier, context);
}
