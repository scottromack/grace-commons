---
title: Contact Layer
nav_order: 1.5
---

# Contact Layer

<details markdown="block">
<summary>Table of contents</summary>
1. TOC
{:toc}
</details>

## What it is

Contact Layer is what a person sees and touches of an app: one page frame that every page of the app sits in, one page for each read the app answers and one for each action that acts on nothing a read shows or that is called with no session, and a message for every refusal or failure, saying what happened and what to do, in plain words; what a call that gets no answer shows is left, by an outcome bond (a bond of Bonds by which an app picks an atom to show that one case), to an atom an app may pick, and an app that picks none declares a message of its own. Every app takes its own copy of this atom, a freestanding piece of the library, tied to the commit, the saved version of the library, it was copied from, and may change its copy; the copy is what the app's render, the screens the app builds for the person, is built from.

<details markdown="block">
<summary>WHY</summary>

One root that every app takes keeps what a person sees the same from app to app, because the frame, the map from actions to pages and the wording of refusals recur in every app and differ only in their content (Scott, 2026-11-28 9:33 in the morning Central: "one root UX atom that each app inherits. Optional UX atoms per flow (which is undefined now). Honestly with a root layout we just need what maps to pages and error message handling."). The name is Scott's own term for the part of software a person touches, and UX is an abbreviation no named standard carries (Scott, 2026-11-17: "even front end is not frontend it is the contact layer").

The atom is copied down, not inherited, because an app that owns its copy can change it without waiting on the library, and a diff against the pinned source shows every change it made (Scott, 2026-11-28 9:36 in the morning Central: "I would rather follow the shadcn style of just copying it down"). Style lives in the app's Tailwind configuration and this one layout, and nothing else (Scott, 9:37 in the morning: "The way I do styles now is simply tailwind config and a layout"). Dark mode follows the system's preference the way shadcn/ui documents it, with no toggle (Scott, 10:14 in the morning and 10:18 in the morning: "shadcn/ui does auto darkmode by default so just use their system for default. We will build out our own headless version if it constrains us"; and at 10:18, in capitals, no toggles). Per-flow atoms are not made: a flow takes optional hints, kept with its app (Scott, 9:37 in the morning: "after that it is just (flow) hints and those can iterate if needed").

</details>

## What it keeps

The atom keeps no records. It keeps three parts of an app's render: the layouts, which the app's copy names (Layout 14), the page map, derived from the app's page and the app's copy (Page map 1), and the messages, derived from the app's page, the atoms' refuses lines and the app's copy (Message 9), and it holds the view state of each page the render shows as the page state table places it (Term page state table).

### Layout

- **layout**
  Term layout: a named page frame a page of an app sits in: a header holding the app's name and the person's sign out, a nav naming the app's pages, the main region holding the page, and a footer.

  Term header: the region of a layout that holds the app's name and the header action.

  Term nav: the region of a layout that names the app's pages.

  Term main region: the region of a layout that holds the page.

  Term footer: the region of a layout that closes the page, below the main region.

  Term sticky region: the header or the nav of a layout where the layout holds it in view while the main region scrolls.

  Term layouts: the set of named layouts the copy holds, EXACTLY ONE of them marked default. *Default:* one layout, named `default` and marked default.

  Term default layout: the layout of the set marked default.

  Term sign in: an action of the app whose success starts the person's session, such as the to-do app's sign in.

  Term sign out: the action of the app that does nothing but end the call's session, such as the to-do app's sign out; an action that ends a session beside another write, such as delete account or finish reset, is no sign out.

  Term screen: what the render shows a person at one time, in a layout; a page is a screen standing at one path of the page map, and the screen Operation 2 shows stands at none.

  Term app's page: the document that defines the app, holding its Jobs, its Actions table and the line that names its copy, a page of the library and no page of the render.

  Term header action: the person's sign out, the one action the header of the layout holds on every screen; the page map places it on no page, and an app with no sign out has no header action.

  Term signed-out action: an action of the app the app's page declares as called with no session, such as the to-do app's sign in and its request sign up.

  Term style home: one of the two places a style of the app stands, the app's Tailwind configuration and the layout, where a style standing in the layout is a list of classes on an element (Layout 6), the style sheet that declares the theme variables of `shadcn/ui` being part of the app's Tailwind configuration.

  ```
  Layout 1: EVERY page of the app MUST sit in the layout the page map names for the page.
  Layout 14: The copy MUST hold a set of named layouts, EXACTLY ONE layout of the set marked default.
  Layout 15: IF the page map names no layout for a page THEN the page MUST sit in the default layout.
  Layout 16: EVERY rule that names the layout or the header, and Layout 3, MUST hold for EVERY named layout of the set and for the pages that sit in the layout.
  Layout 17: The header MUST hold the header action on EVERY screen.
  Layout 2: The layout MUST mark up the header, the nav, the main region AND the footer as the elements `header`, `nav`, `main` AND `footer`.
  Layout 3: A page, or the screen Operation 2 shows, MUST mark up the parts of the page or of the screen as the elements the parts' roles name: `section`, `article`, `aside`, `form`, `button`, `label`, `input`, `select`, `textarea`, `a` AND `p`.
  Layout 4: A `div` MAY wrap a part ONLY IF the `div` carries the reason for the `div` as the attribute `why` of the render's source that the render leaves out of what the render sends.
  Layout 5: The layout MUST place the header, the nav, the main region AND the footer on one grid.
  Layout 6: A sticky region of the layout MUST carry the classes `sticky top-0 self-start`.
  Layout 7: An ancestor of a sticky region MUST NOT carry an `overflow` other than `visible`, on either axis.
  Layout 8: The layout MUST take EVERY colour from the theme variables of `shadcn/ui` in the release the copy carries (Copy 11).
  Layout 9: The layout MUST NOT declare a design token.
  Layout 19: The layout MUST NOT declare a style rule of Cascading Style Sheets.
  Layout 10: The app MUST set EVERY style in a style home.
  Layout 11: The layout MUST follow the system's colour scheme preference by the mechanism the `ThemeProvider` of `shadcn/ui` documents for the preference in the release the copy carries (Copy 11).
  Layout 20: The layout MUST show no transition on a change of the colour scheme preference.
  Layout 12: The render MUST NOT show a theme toggle.
  Layout 13: The layout MUST NOT use the layout of the `Sidebar` block of `shadcn/ui` in the release the copy carries (Copy 11).
  NOTE: the page shell (the grid, the sticky header and the nav) is the layout's own, and the components of `shadcn/ui` sit inside it.
  ```

NOTE: the mechanism of Layout 11 and Layout 20, in the release of `shadcn/ui` the copy carries (Copy 11) — the props `attribute="class"`, `defaultTheme="system"`, `enableSystem` and `disableTransitionOnChange` of the `ThemeProvider` of `shadcn/ui`.
  Term part: one item of the content of a page or of the screen Operation 2 shows: a group of the read's answer, one record the answer holds, a side note, an action's form, a control that calls an action, a menu button, a copy control, a control that takes a confirm step away, the name of a field, the input of a field, a link, a message the render shows, a done notice or a warning.

  Term role: what a part is for, which names the element that marks the part up: a group, `section`; one record, `article`; a side note, `aside`; an action's form, the element named form; a control that calls an action, a menu button or a copy control, `button`; the name of a field, `label`; the input of a field, `input`, `select` or `textarea`; a link, `a`; a message, `p`; a done notice, `p`; a warning, `p`; a control that takes a confirm step away, `button`.

  Term form: the part of a page that holds the inputs of one action and one control that calls the action; every action a page places but the header action has one form for each control of the page that calls the action, a confirm control and an undo control aside (Term undo control).

  Term element: an element of the HyperText Markup Language (the HTML Living Standard), named by its tag.

  Term grid: a grid container of Cascading Style Sheets (CSS) Grid Layout (CSS Grid Layout Module Level 1), whose items are the regions it places.

  A grid item stretches to the height of its row by default, and a stretched item has no room to stick in, so the sticky header or nav takes `self-start` (Layout 6); an ancestor with any overflow but visible becomes the scroll container and stops the stick there (Layout 7). The worked case is jtd-inks 9f921ee and a57848e (Scott, 2026-11-28 9:53 in the morning Central: "you have removed the only problem with CSS grid as main layout. Now we can move main sections anywhere").

### Page map

- **page map**
  Term page map: the table of an app's pages, each with its path, its layout, the read whose answer it shows, none for a page of an action's own (Page map 4), the actions of the app called from it and the jobs whose checks its answer shows, which the generator derives from the app's page: its Jobs, its Actions table and the inputs and answers of the atoms' actions each row calls, and from the app's copy: the layout it names for a page and the page path it sets for a page (Page map 10, Term page path).

  Term call's session: the session token of the person who made a call, the bearer value that proves the session and never the session's id, or blank where the person has no session at that call; the render passes it as Operation 82 says, and a read the render calls after an action's success is passed the session the person holds when the read is called, not when the action was called.

  Term reached records: of an action, the records the action acts on and the records whose ids the action's inputs carry, the call's session aside, and aside a record the action's inputs name by a token and by no id, as the to-do app's accept names an invitation by its invitation token.

  Term changed records: of an action, its reached records and the records the atoms' actions the app's Actions table row of the action calls write.

  Term holding reads: of some records, the reads of the app that answer, for some inputs the read takes, records of an atom that holds one of those records, the answers of the atoms' actions each read calls included. An answer holds a record where the answer shows a row of the record; a count of records holds none.

  Term nearest read: of some records and some ids, the first, in page-map order, of the holding reads of any of the records that take one of the ids as the read's input; where none of the holding reads of any of the records takes one of the ids, the first holding read of any of the records in page-map order. An input takes an id of a record where the app's Actions table passes the input to an input of an atom's action that names the record; where the table names no such input, an input named for the record the id names takes the id, as an input named list id takes a list id.

  Term arrived records: of the success of an action with a page of the action's own, the records whose ids the success answers or names that the deciding read's answer holds (Term holding reads) after the success, and all of them where the deciding read answers a refusal or state-unavailable, which Page map 12 and Page map 13 show, the deciding read being the nearest read of those records and the ids the success answers or names, called with the call's session and with EVERY input that takes one of the ids the success answers or names given, input by input, the first, in the order the success answers or names the ids, of the ids the input takes, and with EVERY input that takes none of those ids left blank. The page the action was called from is the action's own page, which shows no read's answer (Page map 4), so no record is held before the success. The arrived records are none where no read holds one of those records. The deciding read decides what has arrived only, and the page the render shows is the page of the nearest read of the arrived records and the ids the success answers or names (Page map 8), which may be another read; where it is the deciding read called with the same inputs, the render may show the deciding read's answer or call the read again, the deciding read's call standing as the read's call for the success (Operation 86).

  ```
  Page map 1: The generator MUST derive the page map from the app's Jobs, the app's Actions table, the inputs and answers of the atoms' actions each row of the table calls AND the app's copy.
  Page map 2: The page map MUST give EVERY read of the app EXACTLY ONE page, which shows the read's answer.
  Page map 3: The page map MUST place EVERY action whose reached records have a holding read, the header action, the reads and the signed-out actions aside, on the page of the nearest read of the action's reached records and the ids the action's inputs carry, the call's session aside.
  Page map 4: The page map MUST give EVERY signed-out action, AND EVERY action whose reached records have no holding read, the header action and the reads aside, a page of the action's own, which holds the action's form AND no other action's form AND no read's answer (Page map 2).
  Page map 5: The page map MUST name, for EVERY job of the app, EVERY page whose answer shows the job's check.
  Page map 6: The page map MUST NOT hold a page that no read AND no action of the app gives.
  Page map 7: IF an action placed on the page of a read answers the action's success AND the showing of the page the action was called from stands THEN the render MUST show the page of the read, with the read called again with the call's session and with the inputs of the read's last call made for the showing of the page the action was called from, a left call aside (Page map 24).
  Page map 8: IF an action with a page of the action's own, a signed-out action that starts no session aside, answers the action's success AND the success has an arrived record AND the showing of the page the action was called from stands THEN the render MUST show the page of the nearest read of the arrived records and the ids the success answers or names, the read called with the call's session AND with EVERY input that takes one of the ids the success answers or names given, input by input, the first of the ids the input takes, in the order the success answers or names the ids, AND with EVERY input that takes none of those ids left blank, a left call aside (Page map 24).
  Page map 16: The page map MUST NOT give ONE page the answers of two reads.
  Page map 18: The page map MUST NOT give ONE path to two pages.
  Page map 20: The render MUST NOT call a read for a left call's success at or after the instant of the left call's leaving (Page map 12, Page map 13, Page map 24, Term left call).
  Page map 21: IF script runs on a page AND the person taps an action control inside a piece of the page of a read AND the control's call answers the action's success AND the showing of the page the action was called from stands THEN the render MUST show the page of the read under Page map 7 by drawing the piece again in place AND EVERY other piece of the page that shows a record of the action's changed records, a left call aside (Page map 22, Page map 24, Operation 92, Term showing, Term piece, Operation 67, Operation 72).
  Page map 22: IF script runs on a page AND an action placed on the page of a read answers the action's success AND the read the render calls again for the success answers no message answer AND the showing of the page the action was called from stands THEN the render MUST show the page of the read in the showing of the page the action was called from by drawing again in place only the piece the call came from AND EVERY other piece of the page that shows a record of the action's changed records, or only the page's pieces where the call came from no piece, a left call aside (Page map 7, Page map 24, Page map 21, Page map 23, Operation 67, Operation 72, Operation 92, Term piece, Term script, Term showing).
  Page map 23: IF script runs on a page AND an action placed on the page of a read answers the action's success AND the read the render calls again for the success answers a message answer AND the showing of the page the action was called from stands THEN the render MUST show the page of the read in the showing of the page the action was called from by drawing again in place EVERY piece of the page AND EVERY other part of the page that shows what the read answered, a left call aside (Page map 7, Page map 12, Page map 13, Page map 24, Page map 22, Operation 67, Operation 68, Operation 72, Term message answer, Term piece, Term script, Term showing).
  Page map 24: IF an event a row of the showing table names comes THEN the render MUST show the outcome the row names, the outcome of a call that gets no answer aside (Page map 25, Term showing table, Term call outcome).
  Page map 25: The render MUST show a page, or the screen Operation 2 shows, ONLY IF an event a row of the showing table names comes, the outcome of a call that gets no answer aside (Page map 24, Term showing table, Term call outcome).
  Page map 10: The page map MAY name, for a page, a layout of the set.
  Page map 12: IF the read of a page the render shows after an action's success answers a refusal OR a read the render calls with the call's session after the success answers a refusal THEN the render MUST show the refusal's message at the top of the main region of the layout of the page the render shows, a refusal that comes once the showing of the page the read was called from has ended aside, a superseded answer aside (Page map 7, Page map 8, Page map 24, Message 1, Operation 41, Operation 50).
  Page map 13: IF the read of a page the render shows after an action's success answers state-unavailable OR a read the render calls with the call's session after the success answers state-unavailable THEN the render MUST show the message of state-unavailable after a success at the top of the main region of the layout of the page the render shows, an answer that comes once the showing of the page the read was called from has ended aside, a superseded answer aside (Page map 7, Page map 8, Page map 24, Message 9, Message 11, Operation 41, Operation 50).
  ```
  Term showing table: the table below, one row for each event at which the render shows a page, or the screen Operation 2 shows, a new showing of the same page included, naming the event, the outcome the render shows for the event and the rules that hold the row; each outcome is a named page, the same page with a named message, or nothing, and no event falls under two rows. What the render shows for a call that gets no answer is the call outcome's own, outside the table (Page map 24, Page map 25, Term call outcome).

| Event | Outcome | Rules |
|---|---|---|
| The person opens a path the page map holds, by typing it or by a link, a move by the browser's back or forward aside | The page at the path, the page's read, where the page has a read, called with the link values, a new showing | Operation 1, Operation 3, Operation 27, Term link values |
| The person opens a path at which the page map holds no page | The screen Operation 2 shows, with the message of not-found and a link to the first page | Operation 2, Message 9 |
| The read [Open Page] calls answers a refusal or state-unavailable while the showing of the page stands, a superseded answer aside | The same page, with the refusal's message or the message of state-unavailable at the top of the main region | Operation 4, Operation 9, Operation 50 |
| The success of an action placed on the page of a read, while the showing of the page the action was called from stands, a left call aside | The page of the read, the read called again with the inputs of the read's last call for that showing, drawn again in place | Page map 7, Page map 21, Page map 22, Page map 23, Operation 42 |
| The success, with an arrived record, of an action with a page of the action's own, a signed-out action that starts no session aside, while the showing of the page the action was called from stands, a left call aside | The page of the nearest read of the arrived records and the ids the success answers or names, a new showing | Page map 8, Operation 86 |
| The success, with no arrived record, of an action with a page of the action's own, a signed-out action that starts no session aside, while the showing of the page the action was called from stands, a left call aside | The first page, with the first page's read, where the first page has a read, called with EVERY input of the read left blank, a new showing | Term first page, Operation 86 |
| The success of a signed-out action that starts no session, while the showing of the page the action was called from stands, a left call aside | The action's own page, with the action's done notice in the main region of the layout above the action's form, a new showing | Term done notice, Operation 86 |
| The header action's success, while the showing of the page the header action was called from stands, a left call aside | The first page, with the first page's read, where the first page has a read, called with EVERY input of the read left blank, a new showing | Term header action, Term first page, Operation 86 |
| A read the render calls after a success answers a refusal or state-unavailable, while the showing of the page the read was called for stands, a superseded answer aside | The page the render shows for the success, with the refusal's message or the message of state-unavailable after a success at the top of the main region | Page map 12, Page map 13, Operation 50 |
| An action called from the page or from the screen Operation 2 shows, a read aside, answers a message answer, while the showing of the page the action was called from stands | The same page or screen, with the message beside the form that called the action, or at the top of the main region, in the same showing | Message 4, Message 10, Message 23, Message 28, Operation 64, Operation 65 |
| A warned tap, or a tap of a confirm step's cancel control | The same page, with the confirm step shown or taken away, in the same showing | Operation 28, Operation 32, Operation 38, Term showing |
| A control of the page calls the page's read, the outcome atom's read control aside, an answer that comes once the showing of the page the control was tapped in has ended aside, a superseded answer aside | The same page, with the read's answer, in the same showing | Operation 51, Operation 93, Operation 94, Operation 62, Operation 41, Operation 50, Message 10 |
| A tap of the outcome atom's read control, a read answer that comes once the person has opened another page aside | The same page, the page's read, where the page has a read, called anew, a new showing | Operation 80, Operation 41 |
| A call of an action the page does not place | The page the action was called from, with no call | Operation 8, Operation 11 |
| The answer of a left call, or any answer that comes once the showing of the page the call was made from has ended | Nothing for the call: no page and no message; the page the person opened stands | Operation 41, Page map 20, Term left call |
| The person reaches a page by the browser's back or forward | The page at the address, the page's read, where the page has a read, called with the address's link values, a new showing, a refusal or state-unavailable the read answers shown at the top of the main region as Operation 4 and Operation 9 show it, a superseded answer aside | Operation 73, Operation 4, Operation 9, Operation 50, Term link values |
| A full load: a reload of the address the browser holds | The page at the address, the page's read, where the page has a read, called with the address's link values and no other action, a new showing, a refusal or state-unavailable the read answers shown at the top of the main region as Operation 4 and Operation 9 show it, a superseded answer aside | Operation 87, Operation 4, Operation 9, Operation 50, Term reload, Term link values |

<details markdown="block">
<summary>WHY</summary>

The table closes how a page comes to be shown, as the page state table closed what a page holds: an event no row names shows nothing, and a cell left empty is a gap anyone can see (Scott, 2026-12-05 9:54 in the morning Central, forwarding Grok's "exhaustive page transitions": "We need to map the output shape so we can move faster"; and "yes, after", for after the page grounded). Four rules that said no more than a row, once numbered 9, 11, 15 and 19 in the page map, are rows now; a rule that says more, such as how the read's inputs are found, keeps its words and the row cites it. The no answer outcome stays out: it arrives through the outcome bond (Term need outcome).

</details>

  Term page-map order: the order of the page map's rows: the pages of the app's reads first, in the order the app's Actions table lists the reads, then the pages of the actions that have a page of their own, in the order the Actions table lists those actions.

  Term page path: the path a page answers at. *Default:* the name of the page's read or action, lower case, its words joined by hyphens, after a slash (`/read-list`).

  Term reload: of an address the browser holds, the person's browser asking the render for that address again, with no tap of an action control of the page, no path the person types, no link the person follows and no move by the browser's back or forward.

  Term link values: of a page opened by a link or by an address the person types, or shown at the address a success sends the browser to (Operation 86), the values the address carries, each name in lower case with its words joined by hyphens (Term page path), each named for an input of the page's read or of an action the page places, or, of the values Operation 86 adds, for the thing the page state table places under one response that the success shows, the thing's name being the words its row's first cell holds up to the first comma or colon, a leading article aside, and never the name of an input of the page's read or of an action the page places; a person who types the path alone carries none. A page the person reaches by the browser's back or forward counts as opened by a link carrying the values the address the browser asks the page at holds (Operation 73). The link values of a reload are the values the address the browser holds carries.

  Term read: an action of the app that commits nothing and answers records, such as the to-do app's read list.

  Term job: a numbered entry of the app's Jobs, each with one acceptance check; a page's answer shows the check where the answer holds a record or a count the check names.

  Term first page: the page the render shows after a success with no arrived record of an action with a page of the action's own, a signed-out action that starts no session aside, sign in's success with no arrived record included, and after the header action's success. *Default:* the first page of the page map, in page-map order, that holds a form and holds no sign in; where no page does, the first page of the page map, in page-map order, that holds no sign in; where every page of the page map holds a sign in, the first page of the page map, in page-map order; the app's copy changes it.

### Messages

- **message**
  Term message: the words the render shows a person for one refusal an action of the app answers, for not-found, which [Open Page] answers, or for state-unavailable, which every action answers (Execution Contract Read 1), or for state-unavailable after a success, which a read the render calls after an action's success answers (Page map 13), or for storage-failure, which an action that writes answers (Execution Contract Effect failure), or for a call that gets no answer, worded by the no answer row where the outcome is met (Term no answer row) and by the app's page where the outcome is not met (Composition note 3): what happened, then what to do.

  Term message answer: an answer of an action of the app that a message is worded for: a refusal, state-unavailable or storage-failure (Message 1, Message 11, Message 18).

  ```
  Message 1: EVERY refusal an action of the app answers MUST show a message, a refusal that comes once the showing of the page the action was called from has ended aside, a superseded answer aside (Operation 41, Operation 50).
  Message 11: A state-unavailable answer of an action of the app MUST show a message, an answer that comes once the showing of the page the action was called from has ended aside, a superseded answer aside (Operation 41, Operation 50).
  Message 18: A storage-failure answer of an action of the app MUST show a message, an answer that comes once the showing of the page the action was called from has ended aside (Operation 41).
  Message 2: EVERY message MUST carry a what happened AND a what to do.
  Message 3: A message MUST NOT show a refusal code.
  Message 7: A message or a done notice MUST NOT show an id.
  Message 8: A message or a done notice MUST NOT show a value the person did not enter.
  Message 4: IF a form called the action AND the action answers a message answer AND the showing of the page the action was called from stands THEN a message MUST stand on the page the action was called from, beside the form that called the action, a form the render has taken away aside, a message Operation 83 takes away aside (Message 23, Operation 83, Term taken away).
  Message 6: IF no row of the message table names the refusal for the action that answers the refusal THEN the refusal's message MUST carry the words of the default message.
  Message 24: The message table MUST NOT name ONE action in two rows of ONE refusal (Message 9, Term action refusal).
  Message 10: IF a control outside a form calls an action AND the action answers a message answer AND the showing of the page the action was called from stands THEN a message MUST stand at the top of the main region of the page the action was called from, a message Operation 83 takes away aside (Operation 83).
  Message 28: IF a call of the page's read made under Operation 64 answers a message answer THEN a message MUST stand at the top of the main region of the page, an answer that comes once the showing of the page has ended aside, a superseded answer aside (Operation 41, Operation 50, Operation 64, Message 1, Term message answer).
  Message 23: IF a form called the action AND the action answers a message answer AND the render has taken the form away AND the showing of the page the action was called from stands THEN a message MUST stand at the top of the main region of the page the action was called from, a message Operation 83 takes away aside (Message 4, Operation 83, Term taken away).
  Message 9: The generator MUST derive the message table from the app's Actions table, the app's copy AND the refuses lines of the atoms' actions each row calls, with each rejection the row renames, or lands as a code of the app's own, under the code the row gives, with one row for not-found, one row for storage-failure, one row for state-unavailable AND one row for state-unavailable after a success.
  Message 17: IF the app's copy words a warning for an action AND a form holds the action THEN the action's form MUST show the warning above the form's control.
  Message 20: IF the outcome is met THEN the generator MUST derive one no answer row of the message table.
  Message 21: IF the outcome is not met THEN the message table MUST NOT hold a no answer row.
  Message 22: The no answer row MUST carry a what happened that names the outcome of the call that gets no answer as not known, a what to do AND the words of the outcome atom's read control (Operation 79).
  Message 25: IF a form called the action AND the render shows the outcome Operation 57 shows THEN the outcome MUST stand beside the form that called the action, a form the render has taken away aside (Message 26, Term taken away).
  Message 26: IF the render shows the outcome Operation 57 shows AND no form that called the action stands on the page the action was called from THEN the outcome MUST stand at the top of the main region of the page the action was called from (Message 10, Message 23).
  ```
  Term message table: the table of an app's messages, one row for each wording of a refusal an action of the app can answer, naming the refusal, or each of the refusals the wording stands for, and the actions, the reads the render calls included, that answer it with that wording, and none for a refusal the app's copy words no message for (Message 6), one for not-found, one for storage-failure, one for state-unavailable and one for state-unavailable after a success, and one no answer row where the outcome is met and none where it is not, which the generator derives from the app's Actions table, the app's copy and the refuses lines of the atoms' actions each row calls, a rejection the row renames, or lands as a code of the app's own, standing under the code the row gives (Execution Contract Mapping an atom's answers), and whose wording the app's copy holds.

  Term default message: "That did not go through. Try again, and if it happens again, come back later." *Default:* this wording; the app's copy changes it.

  Term no answer row: the row of the message table for a call that gets no answer, where the outcome is met: a what happened that names the outcome of the call as not known, a what to do and the words of the outcome atom's read control, which the no answer showing shows and which stand in this row as the app's copy words them (Bonds Outcome 1). *Default:* "No connection. That may not have gone through." for what happened, "Your words are still here. Tap Check again when you are back." for what to do, and "Check again" for the control; the app's copy changes them.

  Term what happened: the part of a message or of a done notice that says, in the person's words, what the app did, did not do, or may not have done, and why.

  Term what to do: the part of a message or of a done notice that says what the person can do next.

  Term done notice: of a signed-out action that starts no session, the words the render shows a person for the action's success, such as the to-do app's request sign up: what happened, then what to do. *Default:* "Done." for what happened and "Follow the next step you were sent." for what to do; the app's copy words it for each action. The link value named done-notice carries as its content the name of the action the success shows the done notice of (Operation 86, Term link values).

  Term unread answer: of an action's success, the values the atom's action answers that no read of the app answers (Term holding reads), such as the to-do app's issue agent key's agent key, which the atom answers once; the call's session aside.

  Term unread answer notice: the words the render shows beside an unread answer, with, where script runs on the page, a copy control that puts the answer on the person's clipboard. *Default:* "You won't see this again."; the app's copy words it.

  Term warning: of an action, the words its form shows above the form's control, where a form holds the action, and its confirm step shows, which the app's copy words for the action: what cannot be undone, as Execution Contract Undo 3 asks; an action the copy words no warning for shows none.


### The app's copy

- **copy**
  Term copy: an app's own copy of this atom, kept in the app's `.grace/` folder, pinned to the commit of the library it was copied from and to the Secure Hash Algorithm 256 (SHA-256) digest of the copied text.

  ```
  Copy 1: EVERY app MUST take a copy of this atom.
  Copy 2: EVERY copy MUST carry the commit the copy was taken from AND the digest of the text at that commit.
  Copy 3: The app MAY change the app's copy.
  Copy 4: The gate MUST flag a copy whose message handling holds a message with no what happened, or whose done notice for a signed-out action that starts no session has none.
  Copy 5: The app MUST NOT take a second copy of this atom.
  Copy 6: The gate MUST flag a copy whose message handling holds a message with no what to do, or whose done notice for a signed-out action that starts no session has none.
  Copy 7: The gate MUST run on the copy when the app takes the copy AND before EVERY build of the render from the copy.
  Copy 8: The generator MUST NOT build the render from a copy the gate flags.
  Copy 11: EVERY copy MUST carry the release of `shadcn/ui` the copy was written against.
  Copy 10: The gate MUST flag a copy whose message handling lacks a message for not-found, for storage-failure, for state-unavailable or for state-unavailable after a success (Message 9).
  Copy 9: The app's copy MUST word a warning for EVERY irreversible action of the app (Execution Contract Undo 1, Undo 3).
  Copy 12: The gate MUST flag a copy that words no warning for an irreversible action of the app (Copy 9).
  Copy 13: The app's copy MUST NOT word a warning for a reversible action that another action of the app undoes (Execution Contract Undo 1, Undo 4).
  Copy 14: The gate MUST flag a copy that words a warning for a reversible action that another action of the app undoes (Copy 13).
  Copy 15: The gate MUST flag a copy under which the page map gives ONE path to two pages (Page map 18).
  Copy 16: The gate MUST flag a copy under which the message table names ONE action in two rows of ONE refusal (Message 24).
  Copy 17: The gate MUST flag a copy of an app that holds a second copy of this atom (Copy 5).
  Copy 18: The gate MUST flag a copy under which an action of the app's Actions table, a read aside, falls under no row of the showing table for the action's success, or under which a message answer an action of the app can answer falls under no row of the showing table (Page map 24, Page map 25, Term message answer, Term showing table).
  Copy 19: The gate MUST flag a copy of an app whose page names no copy in the app's Atoms section (Composition note 1).
  Copy 20: The gate MUST flag a copy of an app where the outcome is not met whose page declares no message for a call that gets no answer beside the line that names the copy (Composition note 3, Operation 57).
  NOTE: a flow's hints, the form a flow takes once a flow is defined, are forthcoming; they stand with the app's copy and change as the app needs.
  ```
  Term message handling: the copy's message table, default message AND done notices, the three places the copy words what the render shows a person after a call.

  Term digest: the SHA-256 digest (Federal Information Processing Standard 180-4) of the copied text, as the library held it at the copy's commit.

  Term reversible: of an action of the app, one that Execution Contract Undo 1 does not make irreversible.

  A diff of a copy against the text of its pinned commit shows every change the app made (Copy 2).

## What people do

### Every action

Two actions are the person's: opening a page and calling an action from its form. A call of a read that the render makes for a tap of a control or after an action's success is the render's own, under the rules below, and not a call [Call Action] makes (Operation 8, Operation 62, Operation 64, Page map 7).

One page, one action at a time: from the person's tap of one of a page's action controls, one that is not off, until the render shows what the call came to or the person leaves the page, every action control of the page is off, the header's sign out among them, since a sign out from the page during a save is a second action from the same page, and so is every input of the page's forms, since a value edited while a call is out is a value the call may or may not carry (Operation 35). A link that only opens another page is no action control, so a person can always leave a slow page. Where the app's copy words a warning for the action, the hold begins at the first tap, which makes no call of the action and shows the action's confirm step: the warning, a confirm control and a cancel control, the step's own and the only controls of the page that act while it stands. Confirm makes the one call and the hold runs on to its outcome; cancel takes the step away and lets the page go with no call. What the person typed stays in the form while the step opens and when it goes, since the browser holds it (Operation 72), and the confirm control calls with what the form held at the warned tap (Term control's call). Where a rule of a picked atom holds the action controls off while the step stands, the render takes the step away itself, with no call. A second tap of the action's own control confirms nothing, since the control is off, and the second tap of a double-click that lands on the step's confirm control confirms nothing either (Operation 52). A control that calls the page's read, such as the outcome atom's read control, is off only from its own call to its own outcome or until the person leaves the page. Where script runs, the read's answer is drawn in the same showing, so a call still out from the page keeps its outcome and its hold, and the words a person typed stay (Operation 51); check again is the exception, since it shows the page as a new showing (Operation 80). What a call made before the warned tap comes to, an answer or the app's declared outcome, takes no standing confirm step away unless it shows another page (Operation 53).

<details markdown="block">
<summary>WHY</summary>

Scott ruled on 2026-11-30 at 5:25 in the afternoon Central, "Any button on click goes guarded.", and at 9:55 in the evening Central widened the guard from the tapped control to the page ("yes"): two calls in flight from one page let one call's reply window end while the other's is out, so the second's success is hidden and its values unkept (GLM's second review of Dropped Connection, its 2 and 3). The cost, put to him: on a slow connection a person waits for one action's outcome before starting the next. The hold begins at the tap, not at the call, because a warned action calls only at the confirmation, and a hold that began at the call let a second tap stack a second warning (GLM's re-review of Contact Layer, its 1). A warning is confirmed by a step of its own, never by a second tap of the same control, because a double-click is a second tap and would confirm an irreversible action by accident (Scott, 2026-12-01 9:53 in the morning Central: "Go with a separate confirm step, not a second tap on the same button").

</details>

  Term control's call: of a control, the call the render makes for the person's tap of the control: a call of the form's action with the inputs the form holds for a form's control, and, for a control outside a form, a call of the control's own action with every input left blank but the input that names the record, which takes the id of the record the control carries (Term undo control), the header action's call carrying no input, sign out taking none, or a call of the page's read; where the app's copy words a warning for the action, the render makes the call at a tap of the confirm step's confirm control, with the inputs the form held at the warned tap, the second tap of a double-click whose first tap was the warned tap aside (Operation 22, Operation 28, Operation 31, Operation 52), and a warned tap the person cancels, or whose step the render takes away, makes no call of the action (Operation 32, Operation 48).

  Term call outcome: of a control's call, what the render shows the call came to: the page the call's answer shows, the message the call's answer shows, or what the render shows for a call that gets no answer, which the outcome atom shows where the outcome is met (Term no answer showing) and the app's page declares where it is not (Composition note 3, Execution Contract Error model 1).

  Term outcome met: of an app, this atom's outcome need (Term need outcome) meeting an outcome offer of an atom the app picks (Bonds Bond 1, Bonds Bond 2, Bonds Bond 3).

  Term outcome atom: the atom whose outcome offer meets this atom's outcome need, where the outcome is met.

  Term no answer showing: what the outcome atom shows for a call that gets no answer, where the outcome is met, in the places the outcome need names (Bonds Outcome 1, Bonds Outcome 2).

  Term read control: a control the outcome atom puts in the no answer showing, which calls the page's read where the page has one (Bonds Outcome 4).

  Term answer wait: of a call where the outcome is not met, a call of a read included, the read a control calls and the read the render calls after an action's success among them, the time from the call that the render waits for the call's answer before the render shows the outcome the app's page declares for a call that gets no answer. *Default:* 10 seconds; the app's page changes it.

  Term off: of a control, shown as taking no tap, and of an input, shown as taking no entry; how an off control or input looks is a style the app sets in a style home (Layout 10), and an off control shows the words it shows when it is not off, the render adding none.

  Term action controls: of a page or of the screen Operation 2 shows, the controls that call an action of the app: the control of each form, each control outside a form that calls an action, and the control of the header action; a control that calls a read, such as the outcome atom's read control, a link that only opens another page, and the confirm control and cancel control of a confirm step, which are the step's own, are no action controls.

  Term warned tap: of an action control whose action the app's copy words a warning for, the person's tap of the control where the control is not off, which makes no call of the action and stands, with the confirm step it shows, until a tap of the step's confirm control makes the call (Operation 31) or a tap of the step's cancel control ends it with no call (Operation 32), or the render takes the step away with no call where a rule of a picked atom holds the page's action controls off (Operation 48, Term picked atom).

  Term picked atom: an atom the app's page names in the app's Atoms section, this atom aside (Copy 1), such as the outcome atom.

  Term menu: of a page, a list of controls the render shows under the menu's menu button while the menu is open and takes away otherwise, as the list's ⋯ menu and the account menu of the to-do app (The to-do app).

  Term menu button: of a menu, the control whose tap opens the menu.

  Term confirm step: of an action the app's copy words a warning for, what the render shows for a warned tap: the action's warning, a confirm control and a cancel control, both the step's own; it stands on a page or on the screen Operation 2 shows, and every rule of this page that says what a confirm step standing on a page does speaks of a step standing on that screen too.

  Term confirm control: of a confirm step, the control whose tap makes the action's call. *Default:* it reads the action's own name, as the form's control does ("Delete account"); the app's copy changes it.

  Term double-click: two taps of one pointer that the person's device counts as one double-click.

  Term cancel control: of a confirm step, the control whose tap takes the step away with no call. *Default:* it reads "Cancel", and it is the step's marked control, which takes the focus when the step opens (Operation 45); the app's copy changes both.

  Term busy: of a page or of the screen Operation 2 shows, the span from the person's tap of one of the action controls of the page or of the screen, where the control is not off at the tap, until the render shows the call outcome of the control's call, until the confirm step of a warned tap ends with no call, or until the showing of the page ends, whichever comes first.

The person's click wins: a person who leaves a page while a call from it is out stays where they went. The render never brings back the page the call was made from (Page map 24, Page map 20); a success shows on any later page whose read holds what it wrote, and a message answer that comes after the showing ended shows nowhere (Operation 41). Where the outcome is not met, the render shows the app's declared outcome when the answer wait ends and does not drop the call, and, where script runs, shows it in the same showing, so an answer that comes while the person is still on the page shows as any other does (Operation 57, Operation 58, Operation 61). The declared outcome is a message, one for each call that gets no answer, so two can stand beside one form: it stands where a message of the call would stand, the form keeps what the person typed, and it stays, in that showing, until the answer of its own call comes, when it goes (Message 25, Message 26, Operation 60, Operation 74, Operation 84, Operation 85). The page takes taps again when the declared outcome shows, which is the call outcome of the call (Term call outcome, Operation 26), with the call perhaps still out, and a person who then opens another page has left the call all the same; where the first call's late success starts another showing, the answer of a call made after the declared outcome shows nowhere (Operation 41, Term showing); holding a page until the app knows what happened is the outcome atom's, where the outcome is met (Operation 26, Term left call). What a page shows open, shown or chosen is the render's, drawn from the request that asked for the page or for its piece, and nothing on the device holds it, a confirm step that stands included; the one exception is the words a person has typed into an input and not sent, which a piece drawn again keeps (Operation 38, Operation 39, Operation 72). Where script runs, a success on a read's page does not load the page again: the piece the call came from is drawn again in place with every other piece that shows a record of the action's changed records, or the page's pieces for a call from no piece, and nothing else where the page's read answers records, so the words typed in the page's other inputs stay (Page map 21, Page map 22, Term script). Where the page's read answers a refusal or state-unavailable in that showing, the render draws again in place every piece and every other part that shows what the read answered, in the same showing, and the page shows the message and nothing the read answered before, but for a form that holds what the person typed (Page map 23, Operation 72); the same holds where a control of the page calls the page's read and it answers a message answer (Operation 93, Operation 94). A page the render reads again to show it for a tap that came to no success, a confirm step and its cancel included, reads with the inputs of the showing the tap was made in, and a refusal that read answers stands at the top of the page (Operation 64, Message 28). Where script runs, a message shows in the same showing (Operation 65). A message and a done notice of an earlier call go when the person makes the next call from the page, a message or done notice the page was newly shown with included, so no refusal or notice that stood at that call stands beside what the call comes to, the declared outcome aside, which goes when its own call's answer comes (Operation 60, Operation 83). Data flows one way: every showing, and every piece drawn again, is drawn from the server's state and what its request carried, and nothing lives only on the screen but what the browser alone holds and the few things that keep their own state, which are the only things the page keeps on the device; one table names each thing a page holds, its kind and its rule (Operation 67, Operation 88, Term page state table). A form whose call came to a message shows again what the call carried, but for a password, which no response carries back; where the declared outcome showed first, the form keeps what it holds when the answer comes (Operation 70, Operation 74, Operation 85). A success draws the form fresh, as a new showing of the page holds it, so a value the call sent does not stay in an input (Operation 81; Scott, 2026-12-05 12:04 AM Central, "yes" to a success drawing the form fresh). A write's outcome is said as the app answered it, and a write that got no answer is said as not known, never guessed; check again is a new showing (Operation 78, Operation 79, Operation 80; Scott, 2026-12-04 11:44 PM Central: "It is better to just let the user know if something broke than guess wrong."). A page reached by back or forward is a new showing, read anew; the app manages no history or scroll, and sets the address at one point only: after a success that shows a page, a page drawn again in place aside, the browser is sent to that page's own address, carrying every input its read is called with for the success and the values that name every thing the page state table places under one response that the success shows, so a reload, back or forward shows the page as the success showed the page and never sends the tap again (Operation 86, Operation 87); after a call that came to no success the address stays as it was; a place worth reaching is a plain link to the id it carries (Operation 73, Operation 75, Operation 76, Operation 77, Operation 86, Operation 87; Scott, 2026-12-05 9:09 AM Central, "yes" to sending the browser to the page's own address after a success). A piece, its rows and each row's controls carry ids built from the records they show and, for a row, its place among the rows that show the record, so the piece drawn again meets the same parts (Operation 36, Operation 37). An action offers its undo where the person took it when the same page holds another action that undoes it, and an action no other action of the app undoes MAY take a warning and a confirm step, which an irreversible action MUST take (Operation 42, Copy 9, Copy 13). After a call's outcome the focus, where the person has moved it to no other control and to no input, goes back to the control that had it, or to the control the outcome marks where that control is gone (Operation 44).

<details markdown="block">
<summary>WHY</summary>

The first screen of the to-do app (demos/todo/screen, Scott's review of 2026-12-03 12:16 PM Central: "looks good.") is the reference for this part. A person who left the list page while an add was out stayed where they went, the add committed, and its only trace was the task on the list's next read (the trial of 2026-12-02 00:55Z; Scott, 2026-12-01 1:22 PM Central: "Let them stay where they went"). The server opens the confirm, so a page loaded fresh shows none and a redraw that does not name it closes it (Scott, 2026-12-02 9:22 and 9:23 AM Central: "did we try reversing the polarity on the loading state. open by default?", "yeah, seems backwards"; eda06640). Ids on every piece and row let a piece drawn again keep the person's place (Scott, 2026-12-01 9:30 PM Central: "Yes I actually want IDs on any 'dynamic islands'"; 7286bea0). Scott ruled on 2026-12-03 at 8:20 PM Central that a success redraws only the part of the page the call came from, since a whole load loses the words typed in the page's other inputs. Undo where the action was taken (Scott, 2026-12-01 8:26 PM Central: "of course, all ui stuff is undoable"; 8:55 PM: delete task removes at once with Undo, no confirm, and delete list keeps its confirm).

</details>

  Term showing: of a page, or of the screen Operation 2 shows, the span from an instant the render shows the page or that screen until the first instant after that instant at which the render shows another page, or that screen, in its place or the render ends; a locked screen or a hidden window ends no showing, a piece, or another part of the page, drawn again in place ends none, a confirm step the render shows, or takes away with no call, ends none, the page shown again for the step included, a page the render shows again for anything else starts a new showing, and a page the render has yet to show when the person opens another page, or a path at which the page map holds no page, has a showing that ends at that instant.

  Term left call: a call of an action but a read where, after the tap that makes the call and before the render shows the call outcome, the outcome Operation 57 shows aside, the person opens a page, or a path at which the page map holds no page, in the place of the page the action was called from, the call's leaving being the instant the person opens that page or path.

  Term superseded answer: of a call of the read of a page, the call's answer where the answer comes once a call of the read made later in the same showing of the page has answered.

  Term piece: of a page, a part the render draws again in place, without the page loading again, after a call from inside the part, a success of a call from no piece (Page map 22) or a call of the page's read from a control of the page (Operation 51): a read's answer with the forms and the controls that act on it, such as the to-do app's tasks of a list; the render draws each piece by one handler, the part of the render that answers a request for the piece, at the piece's own address, the path the browser asks for the piece at, alone or inside the whole page, and the piece names, as an attribute, the record whose records it shows, or, where no one record holds the records it shows, the read whose answer it shows.

  Term request: of a page or of a piece, what the person's browser asks the render for: the page's path or the piece's address, with the values that name what stands open on it, such as the action whose confirm step stands and the undo offer that stands, and the action control a cancelled confirm step was opened from, named by the id Operation 37 gives the control (Operation 97); the render keeps nothing of a request once it answers it.

  Term script: the code the render sends with a page, or with the screen Operation 2 shows, for the person's browser to run; script runs on a page where the browser runs the code the render sent with the page, all of it or part of it, and a page where the browser runs none of it, script being off or blocked, is a page with no script, and the screen Operation 2 shows is a screen with no script where the browser runs none of the code the render sent with it; every other rule of this page that says what a page shows or holds, the layout's rules included (Layout 1, Layout 17), Operation 103 and Operation 104 aside, speaks of a page where script runs, and every rule that says what the screen Operation 2 shows or holds, of that screen where script runs.

  Term script notice: the words a page with no script, or the screen Operation 2 shows with no script, shows, marked up as one `p`: "Javascript Required" (Scott, 2026-12-06 8:21 AM Central: JavaScript is required, and a page with script off shows only that notice).

  Term taken away: of a form that called an action, no longer standing on the page the action was called from, or on the page the render shows again for the call, because the render drew a piece or the page again without the form: where the read's answer no longer shows the record of the row the form stood on, such as a task a later call deleted, or where a read's message answer leaves out what the read answered before (Page map 23, Operation 68); nothing else takes a form away.

  Term undo offer: of the success of an action that another action of the app undoes (Execution Contract Undo 4), the control that calls the undoing action, standing where the person took the action: the row's own control where the success leaves the row standing, as a done task's checkbox, which is a `button` (Term role), calls reopen task, and an undo control in the row's place where the success takes the row away, as a deleted task's place calls restore task, both in the app Todo ([its page](./apps/todo/index.md)).

  Term undo control: the control an undo offer shows in the place of a row the success took away, carrying the id of the record the row showed as the value the input that names the record takes, beside the id Operation 37 gives the control, the id of the record being the id that the values of the request naming the offer carry (Term request, Operation 86, Operation 37). *Default:* it reads "Undo"; the app's copy changes it.

  Term marked control: of a confirm step, the control that takes the focus when the step opens, the step's cancel control where the app's copy marks no other; of a call outcome, the control the render marks to take the focus where the control that held the focus at the tap is gone or takes no tap: the action control the confirm step was opened from where a tap of the step's confirm control made the call, and the undo control in the row's place where the success takes the tapped control's row away. No other call outcome marks a control.

  Term page state table: the table below, one row for each thing a page holds, naming the thing's kind and the rules that place it; data flows one way, so each kind says where a drawing of the page, or of a piece, takes the thing from (Operation 67).

  Term server state: of a thing a page holds, drawn fresh from the server's state in every drawing, the server reading what stands open from the values the request names (Operation 38), with nothing of an earlier drawing kept (Operation 68).

  Term request carried: of a thing a page holds, shown only in a drawing whose request carried it, a password never (Operation 69, Operation 70).

  Term one response: of a thing a page holds, shown only in the response that made it and dropped from every other drawing, so an answer that comes once the showing has ended shows in no drawing (Operation 41, Operation 71).

  Term browser held: of a thing a page holds, held by the person's browser alone, which no drawing sets (Scott, 2026-12-04 11:37 PM Central: "Let the browser be clever and ride it.").

  Term own rule: of a thing a page holds, kept on the device by a rule of its own, with no drawing from the server, for the span the thing's row of the page state table names (Scott, 2026-12-04 11:13 PM Central: "some of this like modals are self contained").

| What the page holds | Kind | Rules |
|---|---|---|
| The read's answer: the records, their counts and their order | server state | Operation 68, Page map 21, Page map 22, Page map 23 |
| Whether a confirm step stands open | server state, from what the request names | Operation 38, Operation 68, Term confirm step |
| Whether a part a tap opened stands open, such as a list | server state, from what the request names | Operation 38, Operation 39, Operation 68 |
| The record id a row's form holds | server state | Operation 59, Operation 68, Operation 105 |
| The values of the form that made the call, a value Operation 85 keeps aside | request carried | Operation 69, Operation 74, Operation 81 |
| A value a link carried into a form | request carried | Operation 27, Operation 69 |
| A password | request carried, and never carried back | Operation 70, Operation 74 |
| Where focus lands once the render shows a call outcome | own rule, held by the page's showing and by nothing that outlives it: the control that had it at the tap, or the outcome's marked control | Operation 44, Operation 47 |
| Where focus lands for a confirm step | request carried: the step's marked control where the step opens, the action control the step was opened from where the step is cancelled | Operation 45, Operation 46, Operation 69, Operation 97 |
| A message beside a control, the outcome Operation 57 shows and the no answer showing aside | one response | Message 4, Operation 65, Operation 71, Operation 83 |
| A message at the top of the main region, the outcome Operation 57 shows and the no answer showing aside | one response | Message 10, Message 23, Message 28, Operation 4, Operation 9, Page map 12, Page map 13, Operation 71, Operation 83 |
| A done notice | one response | Page map 24, Operation 71, Operation 83 |
| What a write came to: done, failed, or not known, the outcome Operation 57 shows and the no answer showing aside | one response, never guessed | Message 18, Operation 71, Operation 78, Operation 79 |
| An undo offer | one response | Operation 42, Operation 43, Operation 71 |
| Words typed into an input and not sent | browser held | Operation 72 |
| Scroll | browser held | Operation 72, Operation 77 |
| Whether a menu is open | browser held | Operation 72, Operation 98, Operation 99, Operation 101, Operation 102 |
| The page's address, its fragment and the browser's history | browser held, the address a success sends the browser to aside | Operation 72, Operation 73, Operation 75, Operation 76, Operation 86 |
| The guard: controls and inputs off | own rule, for the span the page is busy | Operation 24, Operation 26, Operation 29, Operation 35, Term busy |
| The answer of an action that no read answers, shown once | own rule, held by the page's showing and by nothing that outlives it | Operation 103, Operation 104 |
| The outcome Operation 57 shows for a call with no answer | own rule, held by the page's showing and by nothing that outlives it | Message 25, Message 26, Operation 57, Operation 60, Operation 61, Operation 74, Operation 84 |
| The timer of a call that waits for its answer and whether the call waits, one for each call in flight, where the outcome is not met | own rule, held while the call waits and by nothing that outlives the page's showing | Term answer wait, Operation 57, Operation 58, Operation 60, Operation 84 |
| A value Operation 85 keeps in a form | own rule through the drawing that first shows the answer | Operation 85 |
| The inputs the form held at the warned tap | own rule, held while the confirm step stands and by nothing that outlives it | Operation 31, Term control's call |
| What the outcome atom keeps of a page, where the outcome is met | the kind the outcome atom's rules give each part of it from this table | Bonds Outcome 1, Bonds Outcome 5 |

```
Operation 24: IF the render makes a control's call THEN the render MUST show the control as off from the call until the render shows the call outcome or until the showing of the page the control stands on ends, whichever comes first, the control being the action control the warned tap was made on where the call is made at a tap of a confirm control, since Operation 31 takes the confirm step away at the call.
Operation 25: IF a control is off at the person's tap of the control THEN the render MUST NOT make a call for the tap.
Operation 26: IF the render shows the call outcome of a control's call OR the confirm step of a warned tap of a page or of the screen Operation 2 shows ends with no call THEN the render MUST NOT show as off a control of the page or of that screen, or an input of a form of the page, that no other rule holds off (the no answer showing, where the outcome is met, Bonds Outcome 1).
Operation 29: IF a page or the screen Operation 2 shows is busy THEN the render MUST show EVERY action control of the page or of the screen as off.
Operation 31: IF a confirm step stands on a page AND a tap of the step's confirm control comes AND no rule of a picked atom holds the page's action controls off THEN the render MUST make the control's call of the warned tap once AND take the confirm step away at that call, the second tap of a double-click whose first tap is the warned tap aside (Operation 52, Term picked atom).
Operation 32: IF a confirm step stands on a page AND a tap of the step's cancel control comes THEN the render MUST make no call AND take the confirm step away.
Operation 33: A page MUST NOT show more than one confirm step at a time.
Operation 35: IF a page is busy THEN the render MUST show EVERY input of a form of the page as off.
Operation 36: EVERY piece MUST carry an id the render builds from the record the piece names, or from the read the piece names where the piece names no record.
Operation 37: EVERY row of a piece, EVERY control of the row and EVERY action control of a page or of the screen Operation 2 shows that stands in no row MUST carry an id the render builds from the record the row shows and the row's place among the rows of the piece that show the record, or, of a control of the row, from the record the row shows, the row's place among the rows of the piece that show the record, the action the control calls and the control's place among the controls of the row, or, of an action control that stands in no row, from the action the control calls and the control's place on the page or on the screen, no other part carrying the id.
Operation 38: The render MUST take what a page shows open, shown or chosen from the request for the page or for the page's piece, a confirm step Operation 48 takes away aside, a confirm step Operation 53 keeps aside.
Operation 39: The render MUST NOT keep on the device what a person's tap opens, shows or chooses on a page.
Operation 41: IF an action of the app answers at or after the instant the showing of the page the action was called from ends THEN the render MUST NOT show what the action answered (Operation 71).
Operation 42: IF an action placed on the page of a read answers the action's success AND the page map places another action that undoes the action on the page of the read AND the showing of the page the action was called from stands THEN the render MUST show the success's undo offer, a left call aside (Page map 3, Page map 24).
Operation 43: IF the person taps an action control of a page AND the control is not off at the tap THEN the render MUST take EVERY undo control of the page away.
Operation 44: IF the render shows the call outcome of a control's call AND the focus moved to no other control AND to no input after the tap THEN the render MUST put the focus on the control that held the focus at the tap where that control stands AND takes a tap, AND on the marked control of the call outcome otherwise, an outcome Operation 47 covers aside (Operation 47).
Operation 45: IF the render shows a confirm step THEN the render MUST put the focus on the step's marked control.
Operation 46: IF a tap of a confirm step's cancel control takes the step away AND no rule of a picked atom holds the page's action controls off THEN the render MUST put the focus on the action control the step was opened from (Operation 48, Operation 49, Term picked atom).
Operation 47: IF the render shows the call outcome of a control's call AND the control that held the focus at the tap takes no tap, a gone control included, AND no marked control of the call outcome takes a tap THEN the render MUST NOT move the focus.
Operation 48: IF a confirm step stands on a page AND a rule of a picked atom holds the page's action controls off THEN the render MUST take the confirm step away AND make no call of the step's action (Operation 31, Term picked atom).
Operation 49: IF the render takes a confirm step away under Operation 48 THEN the render MUST NOT move the focus.
Operation 98: IF a menu is open AND the person taps outside the menu AND outside the menu's menu button THEN the render MUST take the menu away.
Operation 99: IF a menu is open AND the person presses Escape THEN the render MUST take the menu away.
Operation 100: IF the render takes a menu away under Operation 98, Operation 99 or Operation 101 AND the focus moved to no other control AND to no input after the tap or the press that took the menu away THEN the render MUST put the focus on the menu's menu button.
Operation 101: IF a menu is open AND the person taps the menu's menu button THEN the render MUST take the menu away.
Operation 102: IF a menu is open AND the person taps a control of the menu that takes a tap THEN the render MUST take the menu away, the focus left to the control's own call or link (Operation 44, Operation 47, Term menu).
Operation 103: IF the render shows a page for the success of a call of an action AND the success holds an unread answer THEN the render MUST show the unread answer once, in the main region of the shown page, a page drawn again in place included, with the unread answer notice and, where script runs on the page, a copy control, in that showing only (Operation 86, Operation 87, Operation 104, Term unread answer, Term unread answer notice).
Operation 104: IF the render shows a page for the success of a call of an action AND the success holds an unread answer THEN the render MUST NOT put the unread answer in the address Operation 86 sends the browser to, in a link value, in a request the browser makes, or in anything the browser's history or a reload keeps, so that a reload of the address, or back or forward to the address, draws the page without the unread answer (Operation 86, Operation 87, Operation 103, Term link values, Term unread answer).
Operation 105: IF a form stands on a row of a piece AND an input of the form's action names the record the row shows THEN the form MUST hold the input as an `input` of type `hidden` (Operation 59, Operation 91, Term role).
NOTE: the mechanism of Operation 98, Operation 99 and Operation 101, the attribute `popover` of the menu and the attribute `popovertarget` of its menu button (the HTML Living Standard), which take the menu away on a tap outside it, on Escape and on a second tap of the menu button with no script the render sends with the page; where the browser cannot place a popover under its button by the browser's own anchoring, a few lines of the app's script place it.
Operation 50: IF a call of the read of a page answers once a call of the read made later in the same showing of the page has answered THEN the render MUST NOT show what the earlier call answered (Operation 3, Page map 7).
Operation 51: IF script runs on a page AND a control of the page calls the page's read THEN the render MUST show the read's answer in the showing of the page the read was called from, an answer that comes once the showing of the page has ended aside, a superseded answer aside, the outcome atom's read control aside (Operation 80, Operation 41, Operation 50, Operation 67, Operation 72, Term showing, Term piece).
Operation 52: IF a tap of a confirm step's confirm control is the second tap of a double-click whose first tap is the warned tap THEN the render MUST make no call for the tap (Operation 31, Term warned tap).
Operation 53: IF a confirm step stands on a page AND the render shows the call outcome of a call made from the page before the warned tap THEN the render MUST NOT take the confirm step away for the call outcome, a call outcome that shows another page aside, a confirm step Operation 48 takes away aside (Operation 38, Operation 51, Operation 57, Operation 60, Page map 8, Page map 24, Term call outcome).
Operation 57: IF the outcome is not met AND a call's answer wait ends before the call's answer comes AND the showing of the page the action was called from stands THEN the render MUST show the outcome the app's page declares for a call that gets no answer (Composition note 3, Term answer wait, Term showing).
Operation 58: IF the outcome is not met AND a call's answer wait ends before the call's answer comes THEN the render MUST NOT drop the call (Page map 7, Message 1, Message 11, Message 18, Operation 41, Execution Contract Error model 1, Term answer wait).
Operation 59: IF a form stands on a row of a piece AND an input of the form's action names the record the row shows THEN the form MUST hold the record's id as the input's value (Operation 5, Operation 27, Operation 37, Operation 68).
Operation 60: IF the render shows the outcome Operation 57 shows for a call AND that call's answer comes in the showing of the page the action was called from THEN the render MUST take the outcome away (Operation 58).
Operation 84: IF the render shows the outcome Operation 57 shows for a call AND the showing of the page the action was called from stands THEN the render MUST NOT take the outcome away BEFORE that call's answer comes, the outcomes of two calls of the showing that stand together standing in the order of the calls, the earlier call's first (Message 25, Message 26, Operation 60, Operation 67, Operation 71, Operation 83, Term showing).
Operation 85: IF the render shows the outcome Operation 57 shows for a call made from a form AND the render draws the form again in the showing of the page the action was called from, the drawing that first shows the call's answer included, THEN the drawing MUST leave in the form EVERY value the form held before the drawing, a drawing for the success of a call made from the form aside, a form the render has taken away aside, a value of an `input` of type `password` aside (Operation 70, Operation 72, Operation 74, Operation 81, Term showing, Term taken away).
Operation 61: IF script runs on a page AND the render shows the outcome Operation 57 shows for a call made from the page THEN the render MUST show the outcome in the showing of the page the action was called from (Operation 41, Operation 58, Operation 60, Term showing).
Operation 62: IF a control of a page calls the page's read THEN the render MUST call the page's read with the call's session and with the inputs of the read's last call made for the showing of the page the control was tapped in (Operation 3, Operation 51, Page map 7, Term call's session, Term control's call, Term showing).
Operation 64: IF the render calls the page's read to show the page again for a tap of a control of the page AND no call the tap makes has answered the action's success THEN the render MUST call the page's read with the call's session and with the inputs of the read's last call made for the showing of the page the control was tapped in, a control that calls a read aside (Operation 3, Operation 62, Page map 7, Term call's session, Term control's call, Term showing).
Operation 67: The render MUST draw EVERY showing of a page, AND EVERY piece the render draws again, from the server's state AND from what the request for the drawing carried, a thing the page state table places under browser held or under own rule aside (Operation 38, Operation 41, Term page state table, Term request).
Operation 68: IF the page state table places a thing under server state THEN the render MUST draw the thing from the server's state in EVERY drawing of the thing's page or of the thing's piece, AND keep nothing of the thing from an earlier drawing (Operation 67, Term server state).
Operation 69: IF the page state table places a thing under request carried THEN the render MUST show the thing ONLY IF the request for the drawing carried the thing (Operation 67, Term request carried).
Operation 70: The render MUST NOT carry the value of an `input` of type `password` back in a response (Operation 69).
Operation 74: IF a call of a form's action answers a message answer OR the render shows the outcome Operation 57 shows for the call THEN the drawing that first shows the answer or the outcome MUST show in the form EVERY value the call carried, a form the render has taken away aside, a value of an `input` of type `password` aside, an answer that comes once the render shows the outcome Operation 57 shows for the call aside (Operation 69, Operation 70, Operation 85, Term taken away).
Operation 71: IF the page state table places a thing under one response THEN the render MUST drop the thing from EVERY drawing but the response that made the thing (Operation 41, Operation 67, Term one response).
Operation 72: IF the page state table places a thing under browser held THEN the render MUST NOT set the thing in a drawing (Operation 67, Term browser held).
Operation 73: IF the person reaches a page by the browser's back or forward THEN the render MUST draw the page as a new showing from the server's state AND from the request, AND restore nothing of an earlier showing (Operation 67, Term showing).
Operation 75: A response MUST leave the fragment of the page's address as the browser holds the fragment (Operation 72, Term browser held).
Operation 77: A response MUST NOT set a scroll position (Operation 72, Term browser held).
Operation 78: The render MUST NOT show the success of a call of an action unless the app answered the call with the action's success (Operation 71).
Operation 79: IF a call of an action that writes gets no answer THEN the message the render shows for the call MUST name the write's outcome as not known (Message 2, Message 22, Operation 57, Composition note 3).
Operation 80: IF the person taps the outcome atom's read control THEN the render MUST show the page as a new showing, drawn from the server's state AND from the request (Operation 67, Operation 73, Term showing).
Operation 76: The render MUST reach a place on a page by a plain link to the id the place carries (Operation 36, Operation 37, Operation 75).
Operation 65: IF script runs on a page AND an action called from the page answers a message answer AND the showing of the page the action was called from stands THEN the render MUST show the message in the showing of the page the action was called from (Message 4, Message 10, Message 23, Operation 61, Operation 71, Operation 74, Term message answer, Term script, Term showing).
Operation 81: IF the render shows the success of a call of a form's action AND the form stands once the success shows THEN the form MUST hold what a new showing of the page holds in the form, a value the person entered after the tap that makes the call aside (Operation 67, Operation 72, Operation 73).
Operation 82: The render MUST pass the call's session with EVERY call of an action of the app, a signed-out action's call carrying none.
Operation 83: IF the render makes a control's call from a showing of a page THEN the render MUST take away EVERY message AND EVERY done notice that an earlier call put on the page before the call, the message of the no answer showing aside, the outcome Operation 57 shows aside (Operation 43, Operation 60, Operation 71, Term no answer showing, Term one response).
Operation 86: IF the render shows a page for the success of a call of an action, a page drawn again in place aside, THEN the response to the call MUST send the person's browser to the shown page's own address, the page's path carrying as link values EVERY input the page's read is called with for the success, the call's session aside, none where the page has no read, and the values that name EVERY thing the page state table places under one response that the success shows, a message Page map 12 or Page map 13 shows aside (Page map 7, Page map 8, Page map 12, Page map 13, Page map 24, Term link values, Term request).
Operation 87: IF the render sends the person's browser to the shown page's own address THEN the render MUST draw the page at EVERY request for that address, the drawing at that address counting as the response that made EVERY thing the request's values name of what the page state table places under one response that the success shows, a message Page map 12 or Page map 13 shows aside, so that a reload of the address, or back or forward to the address, shows the page as the success showed the page, an unread answer aside, AND calls no action, the page's read aside (Operation 71, Operation 73, Operation 86, Operation 104, Term one response, Term reload, Term request, Term unread answer).
Operation 88: The render MUST NOT keep on the device a thing a page holds unless the page state table places the thing under own rule (Operation 67, Term own rule, Term page state table).
Operation 90: IF a page is a page with no script OR the screen Operation 2 shows is a screen with no script THEN the page or the screen MUST show the script notice AND nothing else, the unread answer of the success the page shows and the unread answer notice aside (Operation 1, Operation 2, Operation 103, Term script, Term script notice).
Operation 91: IF a warned tap shows a confirm step OR a tap of a confirm step's cancel control takes the step away THEN the render MUST leave EVERY input of the page holding EVERY word the person typed into the input and did not send (Operation 72, Term browser held, Term confirm step).
Operation 92: EVERY part of a page that shows a record of the changed records of an action of the page MUST stand inside a piece of the page (Operation 36, Page map 22, Term piece).
Operation 93: IF script runs on a page AND a control of the page calls the page's read AND the read answers a message answer AND the showing of the page the read was called from stands THEN the render MUST show nothing of an earlier answer of the read in the showing, by drawing again in place EVERY piece of the page AND EVERY other part of the page that shows what the read answered, an answer that comes once the showing of the page has ended aside, a superseded answer aside, the outcome atom's read control aside (Operation 51, Operation 50, Operation 68, Page map 23, Operation 94, Term message answer, Term piece, Term showing).
Operation 94: IF script runs on a page AND a control of the page calls the page's read AND the read answers a message answer AND the showing of the page the read was called from stands THEN a message MUST stand at the top of the main region of the page, an answer that comes once the showing of the page has ended aside, a superseded answer aside, the outcome atom's read control aside (Operation 51, Operation 50, Operation 41, Message 28, Term message answer, Term showing).
Operation 95: IF the render shows a confirm step THEN the render MUST show the step over the page in a `dialog` element of the step's own (Operation 38, Term confirm step).
Operation 96: IF a confirm step stands on a page THEN the rest of the page MUST take no tap AND no key (Operation 95, Term confirm step).
Operation 97: IF a tap of a confirm step's cancel control comes AND no rule of a picked atom holds the page's action controls off THEN the request for the page with the step closed MUST name the action control the step was opened from (Operation 32, Operation 38, Operation 46, Operation 48).
```

### Open Page

Kind: Operation

```
open_page(page_path)
  answers page
  refuses not-found
```

```
Operation 1: [Open Page] MUST answer the [Page] the page map gives at the path, sitting in the layout (Layout 1).
Operation 2: IF the page map holds no page at the path THEN [Open Page] MUST answer not-found AND show the message of not-found in the main region of the default layout, with a link to the first page, on a screen of the render that is no page standing at a path of the page map (Invariant 2.1, Check 2).
Operation 3: IF the page has a read THEN [Open Page] MUST call the page's read with the link values named for the read's inputs AND with EVERY input of the read that no link value names left blank, the call's session aside, AND show the read's answer, an answer that comes once the showing of the page has ended aside, a superseded answer aside (Operation 41, Operation 50).
Operation 4: IF the page's read answers a refusal THEN [Open Page] MUST answer the [Page] AND show the refusal's message at the top of the main region of the layout, a refusal that comes once the showing of the page has ended aside, a superseded answer aside (Message 1, Operation 41, Operation 50).
Operation 9: IF the page's read answers state-unavailable THEN [Open Page] MUST answer the [Page] AND show the message of state-unavailable at the top of the main region of the layout, an answer that comes once the showing of the page has ended aside, a superseded answer aside (Message 11, Operation 41, Operation 50).
```

#### Not Found

Kind:       Member
Member of:  the open page rejections
Role:       Rejection
Projection: not-found

**[Open Page] → [Not Found]:** A person follows an old link to `/lists`, which the to-do app's page map does not hold, so [Open Page] answers [Not Found] and the person reads "That page is not here. Go to your lists." with a link to the first page, my lists.

### Call Action

Kind: Operation

```
call_action(action, inputs)
  answers page
  refuses refusal(action refusal)
```

Term action refusal: the refusal the app's action answers, its code as the action answers it, which [Call Action] answers unchanged as its refusal (Operation 7, Message 9).

Term page the action was called from: of a call of an action, the page of the render, or the screen Operation 2 shows, on which the person tapped the action's control; of a read the render calls after an action's success with no tap of a control, the page the render shows for that success (Page map 7, Page map 8, Page map 24); and, of the read [Open Page] calls for a page, that page (Operation 3). The showing of the page the action was called from is the showing of that page in which the call was made, or, of a read the render calls to show a page, the showing that read was called for, and never a later showing of the same page (Term showing).

Term callable actions: of a page, the actions the page map places on the page, none of them a read (Page map 3, Page map 4), and the header action; of the screen Operation 2 shows, the header action.

```

Operation 5: IF the app's action IS IN the callable actions of the page THEN [Call Action] MUST call the app's action with the inputs the form holds, and with no inputs where the action is the header action, which no form holds.
Operation 6: IF the app's action answers the action's success THEN [Call Action] MUST answer the page the render shows, a left call aside (Page map 7, Page map 8, Page map 24).
Operation 7: IF the app's action answers a refusal THEN [Call Action] MUST answer the refusal (Message 1, Message 4, Message 10, Operation 41).
Operation 10: IF the app's action answers state-unavailable THEN [Call Action] MUST answer the page the render shows (Message 4, Message 10, Message 11, Operation 41).
Operation 23: IF the app's action answers storage-failure THEN [Call Action] MUST answer the page the render shows (Message 4, Message 10, Message 18, Operation 41).
Operation 22: IF the app's copy words a warning for the app's action THEN the render MUST NOT make a call of the app's action BEFORE the person confirms the warning, once for each call the person makes (Message 17, Operation 31).
Operation 27: IF the page's link values carry a link value named for an input of the app's action AND the form holds no value the person entered for the input THEN the form of the action MUST hold the link value as the input's value, a form on a row that shows the record the input names aside (Operation 59, Term link values).
Operation 28: IF the app's copy words a warning for the app's action THEN the render MUST show the action's confirm step for a tap of the control that calls the action, where the control is not off, AND make no call of the action for the tap.
Operation 8: IF the app's action IS NOT IN the callable actions of the page THEN [Call Action] MUST NOT call the app's action.
Operation 11: IF the app's action IS NOT IN the callable actions of the page THEN [Call Action] MUST answer the page the action was called from.
```

#### Refusal

Kind:       Member
Member of:  the call action rejections
Role:       Rejection
Projection: refusal

**[Call Action] → [Refusal]:** A member of a to-do list taps rename list; the app answers `denied`, so [Call Action] answers [Refusal] and the person reads "Only the list's author can do that. Ask the author." beside the rename form, the name they typed still in it.

## What is and what should never be (Invariants)

- **Invariant 1 — Every refusal reaches the person in plain words, unless the showing of the page the call was made from has ended when the refusal comes, or the refusal is a superseded answer.**
  ```
  Invariant 1.1: EVERY refusal an action of the app answers MUST reach the person as a message that says what happened AND what to do, a refusal that comes once the showing of the page the action was called from has ended aside, a superseded answer aside (Message 1, Message 2, Operation 41, Operation 50).
  Invariant 1.4: A state-unavailable answer of an action of the app MUST reach the person as a message that says what happened AND what to do, an answer that comes once the showing of the page the action was called from has ended aside, a superseded answer aside (Message 11, Message 2, Operation 41, Operation 50).
  Invariant 1.6: A storage-failure answer of an action of the app MUST reach the person as a message that says what happened AND what to do, an answer that comes once the showing of the page the action was called from has ended aside (Message 18, Message 2, Operation 41).
  Invariant 1.2: A message MUST NOT carry a refusal code (Message 3).
  Invariant 1.3: A message MUST NOT carry an id (Message 7).
  ```
- **Invariant 2 — Every page comes from the app's page.**
  ```
  Invariant 2.1: EVERY page of the render MUST stand in the page map.
  Invariant 2.2: EVERY action of the app but the header action MUST stand on EXACTLY ONE page of the page map.
  ```
- **Invariant 3 — A copy says where it came from.**
  ```
  Invariant 3.1: EVERY copy MUST carry the commit AND the digest the copy was taken at (Copy 2).
  ```
- **Invariant 4 — One page, one call of an action but a read until its outcome shows.**
  ```
  Invariant 4.1: The render MUST NOT make a call of an action but a read from a showing of a page BEFORE the render shows the call outcome of EVERY earlier call of an action but a read from the same showing.
  ```

## Optional

### Settings the app may change

- **page path**: *Default:* the read's or the action's name, lower case, hyphenated (Term page path).
- **default message**: *Default:* the wording of Term default message.
- **no answer row**: *Default:* the wording of Term no answer row, where the outcome is met.
- **first page**: *Default:* the first page of the page map, in page-map order, that holds a form and holds no sign in; where no page does, the first page of the page map, in page-map order, that holds no sign in; where every page of the page map holds a sign in, the first page of the page map, in page-map order (Term first page).
- **confirm step**: *Default:* the confirm control reads the action's own name and the cancel control reads "Cancel", taking the focus when the step opens; the copy may mark the confirm control to take it instead (Term confirm control, Term cancel control, Term marked control).
- **undo control**: *Default:* it reads "Undo" (Term undo control).
- **answer wait**: *Default:* 10 seconds, where the outcome is not met (Term answer wait).
- **layouts**: *Default:* one layout, named `default` and marked default (Term layouts); an app adds a named layout to its copy and names it for a page, and the generator takes that naming into the page map (Page map 1, Page map 10).

Every setting has a default, so an app's copy runs with none changed (spec-format, *Defaults, not decisions*).

## Needs

Contact Layer needs no atom by name. It leaves one case of a call to an atom the app may pick, by an outcome bond of [Bonds](./bonds.md): what a call that gets no answer shows, in the place beside the control that made the call, beside the form that holds the control where the control is a form's (Message 25), or at the top of the main region, worded by the no answer row of its message table.

Term need outcome: case no answer; calls action, read; places beside the control, top of the main region; row no answer row.

Where no atom of the app offers the case, the app's page declares it (Composition note 3, Bonds Outcome 3). It also reads the app's page, its Jobs, its Actions table, the app's copy and the refuses lines of the atoms' actions each row calls, through the generator. No bond kind of [Bonds](./bonds.md) carries that read: it is a candidate kind, a need of an app's whole action surface, met by the app the copy stands in.

## Left to others

```
Non-goal 1: Contact Layer MUST NOT hold the actions of an app; the app's page holds the actions.
Non-goal 2: Contact Layer MUST NOT word a flow's hints; the app's copy holds the hints.
Non-goal 3: Contact Layer MUST NOT declare a colour.
Non-goal 4: Contact Layer MUST NOT declare a font.
Non-goal 5: Contact Layer MUST NOT declare a spacing.
```
NOTE: the owners — the app's page (what the app does, its Jobs and its Actions table); the app's copy (its flow hints and the wording of its messages); the theme of `shadcn/ui` and the app's Tailwind configuration (colour, font and spacing, Non-goal 3 through 5). What the render does when a call gets no answer, and that nothing is queued or kept on the device, is the outcome atom's, where the outcome is met; where it is not, the render shows the message the app's page declares (Composition note 3, Operation 57, Operation 60, Message 25, Message 26, Operation 74).

```
Composition note 1: An app MUST name the app's copy of Contact Layer in the app's Atoms section.
Composition note 2: An app MAY word a message for EVERY refusal an action of the app can answer, the default message standing for each the app words none for, not-found, storage-failure, state-unavailable and state-unavailable after a success aside, which the app's copy words (Message 6, Message 9, Copy 10).
Composition note 3: IF the outcome is not met THEN the app MUST declare in the app's page, beside the line that names the app's copy, the message the render shows for a call that gets no answer (Composition note 1, Message 2, Execution Contract Error model 1).
Composition note 4: An app where the outcome is not met MAY declare, beside the line that names the app's copy, an answer wait for the app (Composition note 3, Term answer wait).
```

## Example

### The to-do app

The Shared Todo app ([its page](./apps/shared-todo/index.md)) has thirty-eight actions and five reads, read my lists, read today, read my email, read list and read completed. The page map gives each read its page (Page map 2): read my lists' page holds make list, set user name, delete account and make agent, whose inputs carry no id a read takes, so each stands on the first holding read of its records in page-map order (a list, and the profile whose display name read my lists shows), and issue agent key and revoke agent key, whose agent no read takes as an input, so each stands there too, read my lists answering the agents the caller keeps, and read list's page holds every action whose inputs carry a list id, add agent and remove agent among them, the id read list takes, ahead of read completed's page, which takes the same id and so holds none (Page map 3); read today's page takes no id and holds none; accept and decline name their invitation by its token and by no id, so they reach no record (Term reached records), and change password reaches no record a read answers, so each takes a page of its own, and so does each of the seven signed-out actions, whatever it reaches (Page map 4). The page of finish sign up is the page a sign-up link opens, and accept and sign up's is the page the link of an invitation to a new person opens. Sign out is the header action: it sits in the header, on every screen (Layout 17), and in no row of the page map. The app names no layout for any page, so every page sits in the default layout (Layout 15).

| Page | Path | Read shown | Actions called from it | Jobs it shows |
|---|---|---|---|---|
| My lists | `/read-my-lists` | read my lists | make list, set user name, delete account, make agent, issue agent key, revoke agent key | 5, 6 and 12 |
| Today | `/read-today` | read today | none | 8 and 9 |
| Your email | `/read-my-email` | read my email | none | 6 |
| List | `/read-list` | read list | rename list, delete list, add task, edit task, move task, delete task, restore task, claim, unclaim, reassign, complete, reopen task, invite, cancel invitation, move to list, set due date, clear due date, mark important, unmark important, add agent, remove agent | 1, 2, 3, 4, 6, 7, 8, 9, 10 and 12 |
| Completed | `/read-completed` | read completed | none | 3, 11 and 12 |
| Sign in | `/sign-in` | none | sign in | none |
| Accept | `/accept` | none | accept | none |
| Decline | `/decline` | none | decline | none |
| Change password | `/change-password` | none | change password | none |
| Sign in with a provider | `/sign-in-with-a-provider` | none | sign in with a provider | none |
| Sign up | `/request-sign-up` | none | request sign up | none |
| Finish sign up | `/finish-sign-up` | none | finish sign up | none |
| Join a list | `/accept-and-sign-up` | none | accept and sign up | none |
| Forgot password | `/request-reset` | none | request reset | none |
| New password | `/finish-reset` | none | finish reset | none |

Job 6's check shows on three pages: a person signed in on my lists, their own email on your email, and a former member's completed task on the list (Page map 5). Job 7's shows on the list: the persons on it, and, to its author, the invitations not yet accepted. Job 12's shows on three too: the agents the author keeps on my lists, and an agent's claim and check-off, by its name for the author, on the list and on completed. The agent itself calls through the app's connector and never through these pages, and issue agent key's answer, the agent key, is an unread answer (Term unread answer): after the success the render shows my lists again (Page map 7), Operation 103 shows the agent key once, in the main region of the shown page, with the unread answer notice and a copy control, and Operation 104 keeps the agent key out of the address Operation 86 sends the browser to.

My lists is the home page: after sign in, sign in with a provider, finish sign up, accept and sign up and change password the render shows the first page, my lists (Page map 24), and so it does after sign out (Page map 24), where its read answers `invalid` and the page shows that message, since the session ended (Page map 12); after make list and set user name it shows my lists again (Page map 7), and after delete account too, where its read answers `invalid` and the page shows that message, since the session ended with the account (Page map 12). After accept it shows the list page of the list joined (Page map 8); after decline, which names only the invitation and no record a read holds, it shows my lists (Page map 24). A person who types `/read-list` carries no list id (Term link values), so read list answers `invalid-list-id`, which the app's copy words as it words `invalid-request`, and the page shows those words (Operation 4). After request sign up, request reset and finish reset, which start no session, it shows the action's own page with its done notice (Page map 24). The delete account form shows the warning "You will lose all history." above its control; a tap of the control makes no call and shows the confirm step, the warning with a "Delete account" control and a "Cancel" control, Cancel taking the focus, and only a tap of the step's Delete account makes the call (Message 17, Operation 22, Operation 28, Operation 31).

The done notices for the to-do app:

| Action | What happened | What to do |
|---|---|---|
| request sign up | If that address can sign up, a link is on its way to it. | Open the link in the email to finish. |
| request reset | If that address has an account, a link is on its way to it. | Open the link within the hour to set a new password. |
| finish reset | Your new password is set, and you are signed out everywhere. | Sign in with your new password. |

The message table for the to-do app, one row for each wording of a refusal its actions can answer, one each for storage-failure, state-unavailable, state-unavailable after a success and not-found, and the no answer row, since the outcome is met (the app picks Dropped Connection, which offers the case); each row is the atom's own answer passed through or the app's own check:

| Refusal | Actions that answer it | What happened | What to do |
|---|---|---|---|
| `invalid` | every action called with a session whose Validate answers invalid (App answer 1), and a read the render calls after the session ended (Page map 24, Page map 12) | You are signed out. | Sign in again. |
| `failed-verification` | sign in (App answer 2), sign in with a provider (App answer 11) | That sign in did not match. | Check what you typed and try again. |
| `failed-verification` | finish sign up, accept and sign up, finish reset (App answer 7) | That link has been used, has run out, or was replaced by a newer one. | Ask for a new link. |
| `failed-verification` | change password | That is not your current password. | Check what you typed and try again. |
| `email-taken` | finish sign up, accept and sign up | That email already has an account. | Sign in, or reset your password. |
| `profile-exists` | finish sign up, accept and sign up | That link was already used. | Sign in. |
| `invalid-email` | finish sign up, accept and sign up, sign in with a provider | That email will not work. | Check the address and ask for a new link. |
| `invalid-user-name` | finish sign up, accept and sign up, set user name | That user name is too long. | Use a shorter one. |
| `password-too-short` | finish sign up, accept and sign up (App answer 22), finish reset (App answer 23), change password (App answer 26) | That password is too short. | Use a longer one. |
| `unknown-profile` | set user name | Your account is not set up. | Sign in again. |
| `denied` | rename list, delete list, add task, edit task, move task, delete task, restore task, invite, cancel invitation, set due date, clear due date (App permission 1) | Only the list's author can do that. | Ask the author. |
| `denied` | move to list (App permission 1, App permission 37) | Only the author of both lists can move a task between them. | Ask the author. |
| `denied` | read list, read completed, claim, complete, reopen task, mark important, unmark important (App permission 2) | Only people on this list can do that. | Ask the author to invite you. |
| `denied` | reassign (App permission 1, App check 22) | Only the list's author can reassign, and only to a person on the list. | Ask the author, or invite the person first. |
| `denied` | unclaim (App permission 2, App check 54) | Only the person on that task, or the list's author, can unclaim it. | Ask the person on it, or the author. |
| `not-known` | edit task, delete task, complete, reopen task, mark important, unmark important (App check 7), restore task (App check 18) | That task is not on this list any more. | Read the list again. |
| `not-known` | claim, unclaim, move task, set due date, clear due date (App check 7, App check 5) | That task is done, or is not on this list any more. | Read the list again. |
| `not-known` | move to list (App check 7, App check 5, App check 28) | That task is done or gone, or the list you picked is gone. | Read your lists again. |
| `not-known` | add task, invite, read list, read completed (App check 8) | That list is gone. | Make a new list. |
| `not-known` | cancel invitation (App check 8, App check 65; Invitation Operation 69) | That list or that invitation is gone. | Read the list again. |
| `not-known` | sign in, sign in with a provider, finish sign up, finish reset, change password (App check 9) | Your sign in is not set up. | Try again, and if it happens again, come back later. |
| `not-known` | reassign (App check 7, App check 5, App check 23) | That task is done, is gone, or has no claim to give. | Read the list again. |
| `not-known` | accept, decline | That invitation is not one we know. | Ask for a new invitation. |
| `not-known` | accept and sign up (App check 9, the invitation) | That invitation or sign in is not one we know. | Ask for a new invitation. |
| `expired` | accept, decline, accept and sign up | That invitation has run out. | Ask for a new invitation. |
| `expired` | cancel invitation | That invitation has already run out. | Read the list again. |
| `already-resolved` | accept, decline, accept and sign up | That invitation was already answered. | Open the list. |
| `already-resolved` | cancel invitation | That invitation was already answered or cancelled. | Read the list again. |
| `already-assigned` | claim | Someone has already claimed that task. | Pick another task. |
| `not-active` | reassign | That claim has ended. | Read the list again. |
| `not-pending` | complete | That task is already done. | Nothing to do. |
| `not-editable` | edit task | A done task cannot be changed. | Add a new task. |
| `duplicate-active` | edit task, restore task, reopen task | The list already has that task. | Change the wording, or use the one there. |
| `duplicate-active` | move to list (Task Operation 90) | The other list already has that task. | Use the one there, or change the wording first. |
| `invalid-date` | set due date (Due Date Operation 3) | That date will not work. | Pick a day on the calendar. |
| `invalid-name` | make list, rename list | That name will not work. | Use a shorter name with no blank start. |
| `invalid-description` | add task, edit task | That task will not work. | Use a shorter description. |
| `invalid-place` | move task | There is no such place in the list. | Pick a place within the list. |
| `unknown-item` | move task | That task is not in the list's order. | Read the list again. |
| `already-terminal` | sign out | You are already signed out. | Sign in again. |
| `invalid-request` | any action (a malformed input) | Something in that request was not right. | Check what you entered and try again. |
| `storage-failure` | any action | The app could not save that. | Try again in a moment. |
| `state-unavailable` | any action, a read the render calls after a success aside | The app could not reach what you asked for just now. | Try again in a moment. |
| `state-unavailable` after a success | a read the render calls after an action's success (Page map 13) | The app could not show what happened just now. | Look again in a moment before trying again. |
| not-found | open page | That page is not here. | Go to your lists. |
| no answer | any call (the outcome bond) | No connection. That may not have gone through. | Your words are still here. Tap Check again when you are back. |

The no answer row's check again control reads "Check again" (Term no answer row).

The app's copy words the `invalid-list-id`, `invalid-id`, `invalid-author`, `invalid-completer`, `invalid-actor`, `invalid-person-reference` and `invalid-item-reference` refusals of the atoms as it words `invalid-request`, the row of `invalid-request` naming them too (Term message table), since the render supplies those values and a person never types them. Credential's `duplicate-active-credential`, `not-active` and `already-terminal`, Permissions' and Assignment's `not-active`, and Deletion Record's `duplicate`, which the sign-up, reset and delete account calls answer only where two calls race, take the default message (Message 6) on those calls, as does a `not-known` of Permissions or Assignment on delete account: a row above words a code for the actions it lists and no others, so such a `not-known` on finish sign up, accept and sign up or finish reset shows the words of that call's `not-known` row.

The to-do app for one person, Todo ([its page](./apps/todo/index.md)), words in its copy the rows its actions share with the table above, the `password-too-short` row among them, which its finish sign up and finish reset answer for a password shorter than its password minimum (its App answer 22 and App answer 23).

Its read my email, called with a session, answers no refusal of its own (App check 20, App check 21), so it takes the `invalid` row, as every action called with a session does, and the `state-unavailable` row, as every action does.

## Source

The layout's markup is the HyperText Markup Language's sectioning and form elements (the HTML Living Standard, sections 4.3 and 4.10), and its grid is CSS Grid Layout (CSS Grid Layout Module Level 1). The digest of a copy is SHA-256 (Federal Information Processing Standard 180-4). The colour and theme handling is `shadcn/ui`'s, used its own way.

## Proof

### Generation acceptance

A derived render is acceptable when the following are provable from the render and the app's copy.

#### Conformance checks

```
Check 1: EVERY row of the app's message table, the default message and the message an app where the outcome is not met declares MUST show a message that carries a what happened AND a what to do (Composition note 3, Message 1, Message 2, Message 11, Message 18, Invariant 1.1).
Check 2: EVERY page of the render MUST stand in the page map, at the page's page path (Invariant 2.1, Page map 2).
Check 3: EVERY action of the app's Actions table but the header action MUST stand on EXACTLY ONE page (Invariant 2.2, Page map 2, Page map 3, Page map 4).
Check 4: IF the main region scrolls THEN a sticky region MUST stay in view (Layout 6, Layout 7).
Check 5: The copy MUST carry a commit AND a digest that match the library's text at that commit, the app's changes aside (Copy 2, Invariant 3.1).
Check 7: EVERY message of the app's message table, the default message and the message an app where the outcome is not met declares MUST carry no refusal code, no id AND no value the person did not enter (Composition note 3, Message 3, Message 7, Message 8, Invariant 1.2, Invariant 1.3).
Check 8: EVERY irreversible action of the app's Actions table MUST show a warning the app's copy words in the action's confirm step, AND above the form's control where a form holds the action (Copy 9, Message 17, Operation 22, Operation 28).
Check 9: The render MUST NOT make a call of an action but a read from a showing of a page BEFORE the render shows the call outcome of EVERY earlier call of an action but a read from the same showing (Invariant 4.1, Operation 25, Operation 29, Operation 31).
Check 10: The no answer row of the app's message table, where the outcome is met, MUST carry a what happened that names the outcome of the call that gets no answer as not known AND the words of the outcome atom's read control (Message 22, Operation 79, Term no answer row).
Check 11: IF a page or the screen Operation 2 shows is busy THEN the render MUST show EVERY action control of the page or of the screen as off (Operation 29).
Check 12: IF a page or the screen Operation 2 shows is not busy AND no rule of a picked atom holds the action controls of the page or of that screen off THEN the render MUST NOT show an action control of the page or of that screen, or an input of a form of the page, as off (Operation 26, Term picked atom).
Check 13: IF the app's copy words a warning for an action THEN the render MUST make the action's call for a tap of the confirm step's confirm control that comes while no rule of a picked atom holds the page's action controls off, the second tap of a double-click whose first tap is the warned tap aside, AND make no call of the action for a tap of the action's control (Operation 28, Operation 31, Operation 32, Operation 48, Operation 52, Term picked atom).
Check 14: EVERY done notice of the app's copy MUST carry no id AND no value the person did not enter (Message 7, Message 8).
Check 15: The render MUST mark up the layout's regions AND the parts of the pages and of the screen Operation 2 shows as the elements Layout 2 and Layout 3 name (Layout 2, Layout 3, Layout 4).
Check 16: The layout MUST place the header, the nav, the main region AND the footer on one grid (Layout 5).
Check 17: The header MUST hold the header action on EVERY screen (Layout 17).
Check 18: The layout MUST take EVERY colour from the theme variables of `shadcn/ui` in the release the copy carries (Layout 8, Copy 11).
Check 19: The layout MUST declare no design token AND no style rule (Layout 9, Layout 19).
Check 20: The app MUST set EVERY style in a style home (Layout 10).
Check 21: The render MUST NOT show a theme toggle (Layout 12).
Check 22: The layout MUST NOT use the layout of the `Sidebar` block of `shadcn/ui` in the release the copy carries (Layout 13, Copy 11).
Check 23: The copy MUST hold a set of named layouts, EXACTLY ONE layout of the set marked default (Layout 14, Layout 15, Layout 16).
Check 24: EVERY copy MUST carry the release of `shadcn/ui` the copy was written against (Copy 11).
Check 25: The page map MUST name, for EVERY job of the app, EVERY page whose answer shows the job's check (Page map 5).
Check 26: The page map MUST NOT hold a page that no read AND no action of the app gives (Page map 6).
Check 27: The page map MUST NOT give ONE page the answers of two reads (Page map 16).
Check 29: EVERY piece, EVERY row of a piece, EVERY control of a row and EVERY action control that stands in no row MUST carry an id built as Operation 36 and Operation 37 build the id, the same id in EVERY drawing (Operation 36, Operation 37).
Check 30: A page loaded by a request that names nothing open MUST show no confirm step AND nothing a person's tap opened, the render keeping nothing a tap opened on the device (Operation 38, Operation 39).
Check 31: IF an action of the app answers at or after the instant the showing of the page the action was called from ends THEN the render MUST show nothing of what the action answered (Operation 41).
Check 32: IF an action placed on the page of a read answers the action's success AND the page map places another action that undoes the action on the page of the read AND the showing of the page the action was called from stands THEN the render MUST show the success's undo offer until the person's next tap of an action control of the page that is not off at the tap, a left call aside (Operation 42, Operation 43, Page map 24).
Check 33: The app's copy MUST word no warning for a reversible action that another action of the app undoes (Copy 13, Copy 14).
Check 34: IF the render shows the call outcome of a control's call AND the focus moved to no other control AND to no input after the tap THEN the focus MUST stand on the control that held the focus at the tap where that control stands AND takes a tap, AND on the call outcome's marked control otherwise, an outcome Operation 47 covers aside (Operation 44, Operation 47).
Check 35: The page map MUST NOT give ONE path to two pages (Page map 18).
Check 36: IF the render shows a confirm step THEN the focus MUST stand on the step's marked control (Operation 45).
Check 37: IF a tap of a confirm step's cancel control takes the step away AND no rule of a picked atom holds the page's action controls off THEN the focus MUST stand on the action control the step was opened from (Operation 46).
Check 38: IF the render shows the call outcome of a control's call AND the control that held the focus at the tap takes no tap, a gone control included, AND no marked control of the call outcome takes a tap THEN the render MUST NOT move the focus (Operation 47).
Check 39: IF a left call's action answers the action's success THEN the render MUST NOT show a page for the success (Page map 24).
Check 40: The render MUST NOT call a read for a left call's success at or after the instant of the left call's leaving (Page map 20).
Check 41: IF a confirm step stands on a page AND a rule of a picked atom holds the page's action controls off THEN the render MUST take the confirm step away AND make no call of the step's action (Operation 48, Term picked atom).
Check 42: IF the render takes a confirm step away under Operation 48 THEN the render MUST NOT move the focus (Operation 49).
Check 97: IF a menu is open AND the person taps outside the menu AND outside the menu's menu button THEN the render MUST take the menu away (Operation 98).
Check 98: IF a menu is open AND the person presses Escape THEN the render MUST take the menu away (Operation 99).
Check 99: IF the render takes a menu away under Operation 98, Operation 99 or Operation 101 AND the focus moved to no other control AND to no input after the tap or the press that took the menu away THEN the focus MUST stand on the menu's menu button (Operation 100).
Check 100: IF a menu is open AND the person taps the menu's menu button THEN the render MUST take the menu away (Operation 101).
Check 101: IF a menu is open AND the person taps a control of the menu that takes a tap THEN the render MUST take the menu away (Operation 102).
Check 102: IF the render shows a page for the success of a call of an action AND the success holds an unread answer THEN the page MUST show the unread answer once, a page drawn again in place included, with the unread answer notice and, where script runs on the page, a copy control (Operation 103).
Check 103: IF the render shows a page for the success of a call of an action AND the success holds an unread answer THEN the address the browser holds, the browser's history and every request the browser makes after the success MUST NOT hold the unread answer (Operation 104).
Check 104: IF the render shows a page for the success of a call of an action AND the success holds an unread answer THEN a reload of the address MUST draw the page without the unread answer (Operation 104).
Check 105: IF a form stands on a row of a piece AND an input of the form's action names the record the row shows THEN the form MUST hold the input as an `input` of type `hidden` (Operation 105).
Check 43: IF a call of the read of a page answers once a call of the read made later in the same showing of the page has answered THEN the render MUST show nothing of what the earlier call answered (Operation 50).
Check 44: IF script runs on a page AND a control of the page calls the page's read THEN the render MUST show the read's answer in the showing of the page the read was called from, an answer that comes once the showing of the page has ended aside, a superseded answer aside, the outcome atom's read control aside (Operation 51).
Check 45: IF a tap of a confirm step's confirm control is the second tap of a double-click whose first tap is the warned tap THEN the render MUST make no call for the tap (Operation 52).
Check 46: IF a confirm step stands on a page AND the render shows the call outcome of a call made from the page before the warned tap THEN the render MUST NOT take the confirm step away for the call outcome, a call outcome that shows another page aside, a confirm step Operation 48 takes away aside (Operation 53).
Check 47: IF a form called the action AND the action answers a message answer AND the render has taken the form away AND the showing of the page the action was called from stands THEN a message MUST stand at the top of the main region of the page the action was called from, a message Operation 83 takes away aside (Message 23, Operation 83).
Check 51: IF script runs on a page AND the person taps an action control inside a piece of the page of a read AND the control's call answers the action's success AND the showing of the page the action was called from stands THEN the render MUST draw the piece again in place AND EVERY other piece of the page that shows a record of the action's changed records, a left call aside (Page map 21).
Check 52: IF script runs on a page AND an action placed on the page of a read answers the action's success AND the read the render calls again for the success answers no message answer AND the showing of the page the action was called from stands THEN the render MUST show the page of the read in the showing of the page the action was called from by drawing again in place only the piece the call came from AND EVERY other piece of the page that shows a record of the action's changed records, or only the page's pieces where the call came from no piece, a left call aside (Page map 22).
Check 70: IF script runs on a page AND an action placed on the page of a read answers the action's success AND the read the render calls again for the success answers a message answer AND the showing of the page the action was called from stands THEN the render MUST show the page of the read in the showing of the page the action was called from by drawing again in place EVERY piece of the page AND EVERY other part of the page that shows what the read answered, a left call aside (Page map 23).
Check 53: IF the outcome is not met AND a call's answer wait ends before the call's answer comes AND the showing of the page the action was called from stands THEN the render MUST show the outcome the app's page declares for a call that gets no answer (Operation 57).
Check 54: IF the outcome is not met AND an action answers once the call's answer wait has ended AND the showing of the page the action was called from stands THEN the render MUST show what the action answered, a left call's success aside, a superseded answer aside (Operation 58, Page map 7, Page map 24, Message 1).
Check 55: The app's message table MUST NOT name ONE action in two rows of ONE refusal (Message 24).
Check 56: IF the render shows the outcome Operation 57 shows THEN the outcome MUST stand beside the form that called the action where that form stands, AND at the top of the main region of the page the action was called from otherwise (Message 25, Message 26).
Check 57: IF the render shows the outcome Operation 57 shows for a call AND that call's answer comes in the showing of the page the action was called from THEN the render MUST take the outcome away (Operation 60).
Check 81: IF the render shows the outcome Operation 57 shows for a call AND the showing of the page the action was called from stands THEN the render MUST NOT take the outcome away BEFORE that call's answer comes, the outcomes of two calls of the showing that stand together standing in the order of the calls, the earlier call's first (Operation 84).
Check 82: IF the render shows the outcome Operation 57 shows for a call made from a form AND the render draws the form again in the showing of the page the action was called from, the drawing that first shows the call's answer included, THEN the drawing MUST leave in the form EVERY value the form held before the drawing, a drawing for the success of a call made from the form aside, a form the render has taken away aside, a value of an `input` of type `password` aside (Operation 85).
Check 83: IF the render shows a page for the success of a call of an action, a page drawn again in place aside, THEN the address the browser holds once the page shows MUST hold the shown page's path AND EVERY input the page's read was called with for the success, the call's session aside, AND the values that name EVERY thing the page state table places under one response that the success shows, each named as Term link values spells the name, a message Page map 12 or Page map 13 shows aside (Operation 86, Term link values).
Check 84: IF the render sends the person's browser to the shown page's own address AND the person makes a reload of that address THEN the render MUST show the page (Operation 87, Term reload).
Check 85: IF the render sends the person's browser to the shown page's own address AND the person makes a reload of that address THEN the render MUST NOT call an action, the page's read aside (Operation 3, Operation 87, Term reload).
Check 86: The render MUST NOT keep on the device a thing a page holds unless the page state table places the thing under own rule (Operation 88).
Check 87: The render MUST show a page, or the screen Operation 2 shows, ONLY IF an event a row of the showing table names comes, AND show for the event the outcome the row names, the outcome of a call that gets no answer aside (Page map 24, Page map 25).
Check 89: IF a page is a page with no script OR the screen Operation 2 shows is a screen with no script THEN the page or the screen MUST show the script notice AND nothing else, the unread answer of the success the page shows and the unread answer notice aside (Operation 90).
Check 90: IF a warned tap shows a confirm step OR a tap of a confirm step's cancel control takes the step away THEN EVERY input of the page MUST hold EVERY word the person typed into the input and did not send (Operation 91).
Check 91: EVERY part of a page that shows a record of the changed records of an action of the page MUST stand inside a piece of the page (Operation 92).
Check 92: IF script runs on a page AND a control of the page calls the page's read AND the read answers a message answer AND the showing of the page the read was called from stands THEN the render MUST show nothing of an earlier answer of the read in the showing, by drawing again in place EVERY piece of the page AND EVERY other part of the page that shows what the read answered, an answer that comes once the showing of the page has ended aside, a superseded answer aside, the outcome atom's read control aside (Operation 93).
Check 93: IF script runs on a page AND a control of the page calls the page's read AND the read answers a message answer AND the showing of the page the read was called from stands THEN a message MUST stand at the top of the main region of the page, an answer that comes once the showing of the page has ended aside, a superseded answer aside, the outcome atom's read control aside (Operation 94).
Check 94: IF the render shows a confirm step THEN the step MUST stand over the page in a `dialog` element of the step's own (Operation 95).
Check 95: IF a confirm step stands on a page THEN the rest of the page MUST take no tap AND no key (Operation 96).
Check 96: IF a tap of a confirm step's cancel control comes AND no rule of a picked atom holds the page's action controls off THEN the request for the page with the step closed MUST name the action control the step was opened from (Operation 97).
Check 58: IF script runs on a page AND the render shows the outcome Operation 57 shows for a call made from the page THEN the render MUST show the outcome in the showing of the page the action was called from (Operation 61).
Check 73: EVERY drawing of a page or of a piece MUST draw EVERY thing the page state table names as the rule the table names for the thing says, AND carry no value of an `input` of type `password` back (Operation 67, Operation 68, Operation 69, Operation 70, Operation 71, Operation 72, Operation 73, Operation 75, Operation 76, Operation 77, Term page state table).
Check 75: The render MUST NOT show the success of a call of an action unless the app answered the call with the action's success (Operation 78).
Check 76: IF a call of an action that writes gets no answer THEN the message the render shows for the call MUST name the write's outcome as not known (Operation 79).
Check 77: IF the person taps the outcome atom's read control THEN the render MUST show the page as a new showing, drawn from the server's state AND from the request (Operation 80).
Check 74: IF a call of a form's action answers a message answer OR the render shows the outcome Operation 57 shows for the call THEN the drawing that first shows the answer or the outcome MUST show in the form EVERY value the call carried, a form the render has taken away aside, a value of an `input` of type `password` aside, an answer that comes once the render shows the outcome Operation 57 shows for the call aside (Operation 74).
Check 71: IF script runs on a page AND an action called from the page answers a message answer AND the showing of the page the action was called from stands THEN the render MUST show the message in the showing of the page the action was called from (Operation 65).
Check 78: IF the render shows the success of a call of a form's action AND the form stands once the success shows THEN the form MUST hold what a new showing of the page holds in the form, a value the person entered after the tap that makes the call aside (Operation 81).
Check 79: The render MUST pass the call's session with EVERY call of an action of the app, a signed-out action's call carrying none (Operation 82).
Check 80: IF the render makes a control's call from a showing of a page THEN the page MUST show no message AND no done notice that an earlier call put on the page before the call, the message of the no answer showing aside, the outcome Operation 57 shows aside (Operation 83).
Check 59: IF a control of a page calls the page's read THEN the render MUST call the page's read with the call's session and with the inputs of the read's last call made for the showing of the page the control was tapped in (Operation 62).
Check 61: IF the render calls the page's read to show the page again for a tap of a control of the page AND no call the tap makes has answered the action's success THEN the render MUST call the page's read with the call's session and with the inputs of the read's last call made for the showing of the page the control was tapped in, a control that calls a read aside (Operation 64).
Check 62: IF a call of the page's read made under Operation 64 answers a message answer THEN a message MUST stand at the top of the main region of the page, an answer that comes once the showing of the page has ended aside, a superseded answer aside (Message 28).
Check 65: IF a form stands on a row of a piece AND an input of the form's action names the record the row shows THEN the form MUST hold the record's id as the input's value, whatever link value the page was opened with (Operation 59, Operation 27).
Check 66: EVERY `div` of the render's source that wraps a part MUST carry the attribute `why` (Layout 4).
Check 69: What the render sends MUST NOT carry the attribute `why` (Layout 4).
Check 67: EVERY app MUST hold EXACTLY ONE copy of this atom (Copy 1, Copy 5, Copy 17).
```

### Vocabulary

#### Page

Kind:       Type
Projection: page

Term actors: person; app; generator; render; gate; auditor.

Term records: none.

Term record verbs: run, build, show, sit, mark, wrap, place, carry, take, declare, set, follow, use, derive, give, name, hold, answer, call, stand, keep, word, flag, change, drop, reach, match, stay, scroll, read, open, pass, meet, make, pick, draw, leave, send, put, move, tap, type, undo, press.

Term value sets: open page answers = page | not-found. call action answers = page | refusal(action refusal). open page rejections — not-found. call action rejections — refusal.

Term qualifiers: migrated — drafted in GRACE lang v0.76 (2026-11-29) from Scott's ruling of 2026-11-28 at 9:33 in the morning, Central time.

Term cited: App answer 1, App answer 2, App answer 7, App check 1, App check 2, App check 3, App check 4, App check 5, App permission 1, App permission 2: Shared Todo as an app. App answer 22, App answer 23, App check 20, App check 21: Todo as an app.

Term terms: element, menu, menu button, grid, app's page, outcome met, outcome atom, no answer showing, read control, digest, layout, layouts, default layout, page map, showing table, page path, read, job, first page, message, message answer, message table, no answer row, default message, what happened, what to do, copy, sticky region, main region, header, nav, footer, call's session, reload, link values, page the action was called from, header action, action controls, warned tap, confirm step, confirm control, cancel control, double-click, busy, style home, reached records, changed records, holding reads, nearest read, arrived records, callable actions, action refusal, screen, control's call, call outcome, answer wait, off, page, part, role, form, reversible, sign in, sign out, page-map order, message handling, signed-out action, done notice, unread answer, unread answer notice, warning, showing, left call, superseded answer, piece, request, undo offer, undo control, marked control, picked atom, script, script notice, taken away, page state table, server state, request carried, one response, browser held, own rule.

[Open Page]: #open-page
[Call Action]: #call-action
[Not Found]: #not-found
[Refusal]: #refusal
[Page]: #page

## Status

`doing` — see the Ledger.

<details markdown="block">
<summary>
    <h2 id="ledger" style="display: inline-block; margin-left: 1.5rem;">Ledger</h2>
</summary>

```
status: doing
formal: pending — no model; the proof of record is Rocq against the generated code
last gate: 2026-12-14 — Final Critique 67, a full round, frozen at a5f163ea — foundational count 4, not clean
foundational: 2026-12-14 — Final Critique 67 — Operation 37 and Check 29 gave a row and every control of the row an id built from the same record and the same place while no other part might carry it, so a row with one control could not meet both clauses and two builds spelled the controls' ids differently; cured in Operation 37 and Check 29, which build a control's id from the record, the row's place, the action and the control's place among the controls of the row
foundational: 2026-12-14 — Final Critique 67 — Term control's call took the record input from the id the control carries and cited Operation 37 and Term undo control for it, which give an undo control two different ids, so one build restored the task and another answered not-known; cured in Term control's call and Term undo control, which take the record input from the id of the record the control carries, beside the id Operation 37 gives it
foundational: 2026-12-14 — Final Critique 67 — the showing table named no event for the refusal or state-unavailable a read answers at a reload or a back or forward, and says an event no row names shows nothing, while Operation 4 and Operation 9 place the message for the read of [Open Page] alone, so one build showed the message and another showed nothing; cured in the two rows of the showing table
foundational: 2026-12-14 — Final Critique 67 — Page map 3 placed accept and decline on the page of read list, whose answer shows the invitations to the list's author, while the Example and its page map put each on a page of its own, so one build seeded the table and another derived the page map and put both on read list; cured in Term reached records, which sets aside a record an action's inputs name by a token and by no id, and in the Example's prose
retired labels: 52, listed in [the history](contact-layer.hist.md)
open: none
```

</details>

<details markdown="block">
<summary>
    <h2 id="decisions" style="display: inline-block; margin-left: 1.5rem;">Decisions</h2>
</summary>

Decisions are kept in [the pattern's history](./contact-layer.hist.md#decisions), one dated entry for each turn the pattern took; everything smaller lives in the commit that made it: `git log --follow -- library/contact-layer.md`.

</details>

NOTE: End of Contact Layer.
