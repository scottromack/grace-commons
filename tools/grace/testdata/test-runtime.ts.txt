// ai-built: the shared runtime pieces for the atoms' generated tests (lowering-task.md, *Runtime pieces every atom
// shares*). Written by hand once per target, not per atom; the form that replaces each piece is listed in
// demos/todo/CORNERS.md. gen_tests.py copies this file beside the generated tests.
const ms = (d: string) => {
  const m = /^P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?)?$/.exec(d);
  return m && d !== "P" && d !== "PT" ? ((+(m[1] ?? 0) * 24 + +(m[2] ?? 0)) * 60 + +(m[3] ?? 0)) * 60000 : null;
};
const blank = (s: string) => s == null || /^[\s\u0085]*$/u.test(s);
export const rt = {
  // GRACE-lang Term blank: absent, empty, or White_Space only
  isBlank: blank,
  // Execution Contract Input 1 and Input 3: no string, or text that is not well-formed (a lone surrogate)
  isMalformed: (s: string) => typeof s !== "string" ||
    /[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/.test(s),
  // the description policy (Term description): trim, then normal form C
  normalize: (s: string) => s.trim().normalize("NFC"),
  descriptionCap: 1024,
  // List's Term string cap: 1,024 code points where a deployment declares none
  stringCap: 1024,
  defaultWindow: "P7D",
  // Term window: not blank and not a duration
  isMalformedWindow: (w: string) => !blank(w) && ms(w) === null,
  instantKey: (i: string) => String(Date.parse(i)).padStart(16, "0"),
  instantMinus: (i: string, d: string) => new Date(Date.parse(i) - (ms(d) ?? 0)).toISOString(),
};
