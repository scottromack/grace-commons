---
title: "Bonds: Outcome"
nav_order: 6
---

# Bonds: Outcome

## Outcome

Why a kind: a render atom that shows what every call of an app comes to, but for one case it cannot know how to show, cannot say with the kinds before it that it leaves that case to another atom (their rows, under *What it is*; Dropped Connection is the case). The case is a call that gets no answer, which may have landed all the same (Execution Contract Error model 1), and the render keeps no records; what the case asks is a showing on the needing atom's pages, not an action. So outcome is written.

Term outcome: the showing, on the needing atom's pages, of one case of a call that the needing atom leaves to another atom: the needing atom gives the case room, and the offering atom says what stands in it.

Term outcome need fields: case, the case of a call the needing atom leaves, as a word its own rules name; calls, the app's calls whose case the needing atom leaves, each named by the kind of call it is, action or read (Term closed list); places, the one or more areas on its pages it gives the case, an area of a page and not Term place; row, the row of the app's message table (Contact Layer Term message table) naming the case's message, named where the needing atom's own rules name it, as an atom that offers an outcome names the no answer row (Term outcome offer fields), and blank where they name none, the app then taking the message from the row of the table that names the case's message (Outcome 9) where the need names none or names a row the table has not and the table has a row that names the case's message, or wording it as its copy of Contact Layer words a message where the table has none for the need's case, read only where the need meets no offer (Outcome 3).

Term outcome offer fields: case, the case the offering atom shows; calls, the calls whose case it shows, each named by the kind of call it is, action or read; places, the areas of a needing atom's pages it shows the case in (Term outcome), an area of a page and not Term place; controls, the controls it puts in those places, where it puts any.

Term outcome call: a call made from the needing atom's pages that a need names under calls by its kind and that comes to the case the need names under case.

Term render: the app's render, the pure function from projected state to the page that the section titled `UI projection contract` in `execution-contract.md` writes as `UI = render(Q(state))`.

```
Outcome 1: IF an outcome need meets an offer of the app's atoms THEN the render MUST show EVERY outcome call as the rules of the atom whose offer serves the need say, in the places the need names under places, worded as the app's copy of Contact Layer words a message (Term render).
Outcome 2: The render MUST show an outcome call's case ONLY in a place an outcome need that names the call and the case names under places.
Outcome 3: IF an outcome need meets no offer of the app's atoms THEN the app MUST declare on the app's page what an outcome call shows, in the places the need names under places that no outcome need of the same atom that meets an offer of the app's atoms names under places for the same case and calls, worded as the app's copy of Contact Layer words a message (Term render), the message the need's row names where the need names a row the table has (Term outcome need fields), the message Outcome 9 words where the need names no row the table has, and the message the render words from what the app's page declares where neither of those names one (Term render).
Outcome 4: A control an outcome offer names under controls MUST call ONLY a read of the app.
Outcome 5: An outcome offer MUST NOT keep anything on the device but the view state of the page the render shows.
Outcome 6: A needing atom's rules MUST NOT say what the render shows for an outcome call, except as what the app declares where the need meets no offer of the app's atoms (Outcome 3).
Outcome 7: An outcome need MAY meet an outcome offer ONLY IF the need's case and the offer's case name one word AND EVERY place the need names under places IS IN the offer's places.
Outcome 8: The render MUST NOT show an outcome offer's case for a call that is no outcome call of a need the offer serves (Term parent key).
Outcome 9: IF an outcome need meets no offer of the app's atoms AND the need names no row the table has AND the app's message table has a row that names the case's message, which the table holds once (Contact Layer Message 20, Message 24) THEN the app's page MUST word the message of the case as that row's message (Outcome 3).
```

The view state is the render's own (the section titled `UI projection contract` in `execution-contract.md`). The offering atom never learns which atom needs it: it names its own case, calls, places and controls, the needing atom names the case it leaves, and the app writes nothing where one offer meets the need (Bond 8). A control in the case's places calls a read and never an action (Outcome 4), so the offering atom cannot send what the needing atom's page holds.

