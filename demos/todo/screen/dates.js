// ai-built: the date words the browser draws (screen.sdd; library/apps/shared-todo/index.md, the date), with Temporal,
// the browser's own or temporal-polyfill where it has none (the page script loads it). Every date here is the reader's
// own day: `today` is the local date the browser's clock reads in the time zone it passed to set my place (Term caller's
// place). A due day is a calendar date, never a moment; a completion instant is read as a local date in that same zone.
// Pure functions of their inputs, so the page script and the tests (screen.test.tsx) share them: the script runs this
// file as a classic script, and it sets `globalThis.todoDates`.
(function (root) {
  const T = () => root.Temporal;
  const day = (s) => T().PlainDate.from(s);
  /** The browser's time zone, as Temporal reads it. */
  const zone = () => T().Now.timeZoneId();
  /** The local date now in a time zone. */
  const today = (tz) => T().Now.plainDateISO(tz ?? zone()).toString();
  /** The days of the week as Calendar Time names them (Calendar Time Term week start), Monday first as ISO counts. */
  const DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"];
  /** The week start the browser's locale gives (Intl.Locale's week info, 1 Monday to 7 Sunday); Sunday where the
   *  browser tells none and its region is the United States', else Monday, ISO 8601's. */
  function weekStart(locale) {
    try {
      const l = new Intl.Locale(locale ?? (root.navigator?.language || "en-US"));
      const info = typeof l.getWeekInfo === "function" ? l.getWeekInfo() : l.weekInfo;
      if (info && info.firstDay >= 1 && info.firstDay <= 7) return DAYS[info.firstDay - 1];
      return (l.maximize?.().region ?? l.region) === "US" ? "sunday" : "monday";
    } catch { return "sunday"; }
  }
  const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
  /** A day's words against the reader's date: `Today`, `Tomorrow`, `Yesterday`; the weekday, short, for a day 2 to 6
   *  days ahead; the short date (`Dec 28`) for any other day; never a year (the page's date; Scott: "no years. lol"). */
  function words(due, now) {
    const d = day(due), n = day(now);
    const ahead = n.until(d, { largestUnit: "days" }).days;
    if (ahead === 0) return "Today";
    if (ahead === 1) return "Tomorrow";
    if (ahead === -1) return "Yesterday";
    if (ahead >= 2 && ahead <= 6) return WEEKDAYS[d.dayOfWeek - 1];
    return `${MONTHS[d.month - 1]} ${d.day}`;
  }
  /** The first day of the week that holds a date, the week taken by a week start. */
  function weekOf(d, start) {
    const s = DAYS.indexOf(start) + 1;   // ISO day number of the week's first day
    return d.subtract({ days: (d.dayOfWeek - s + 7) % 7 });
  }
  /** The date picker's shortcuts (the page's date): Today, Tomorrow; This week and Next week, the Friday of this week and of the
   *  next, the week taken by the reader's week start; This month and Next month, each month's last day. */
  function picks(now, start) {
    const n = day(now);
    const friday = (w) => { for (let k = 0; k < 7; k++) { const x = w.add({ days: k }); if (x.dayOfWeek === 5) return x; } return w; };
    const thisWeek = weekOf(n, start), nextWeek = thisWeek.add({ days: 7 });
    const end = (m) => m.with({ day: m.daysInMonth });
    const first = n.with({ day: 1 });
    return [["Today", n], ["Tomorrow", n.add({ days: 1 })], ["This week", friday(thisWeek)], ["Next week", friday(nextWeek)],
            ["This month", end(first)], ["Next month", end(first.add({ months: 1 }))]].map(([w, x]) => [w, x.toString()]);
  }
  /** One month's calendar, its weeks from the reader's week start: each week seven cells, a date or null outside the
   *  month (`weeks`), and the same weeks with every cell's date, the months either side's too (`days`, which the
   *  picker shows muted, shadcn/ui Calendar's showOutsideDays); with the month's name and the heads of the days. */
  function month(year, monthNumber, start) {
    const first = T().PlainDate.from({ year, month: monthNumber, day: 1 });
    const name = first.toLocaleString("en-US", { month: "long" });   // no year (the comp's drawing)
    const s = DAYS.indexOf(start);
    const heads = [...Array(7)].map((_, k) => ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"][(s + k) % 7]);
    const weeks = [], days = [];
    let d = weekOf(first, start);
    while (weeks.length < 6) {
      const all = [...Array(7)].map((_, k) => d.add({ days: k }));
      const w = all.map((x) => (x.month === monthNumber ? x.toString() : null));
      if (w.every((x) => x === null) && weeks.length) break;
      weeks.push(w);
      days.push(all.map((x) => x.toString()));
      d = d.add({ days: 7 });
    }
    return { name, heads, weeks, days };
  }
  root.todoDates = { zone, today, weekStart, words, picks, month };
})(globalThis);
