(* The forms, in the order they are tried, written once (unit `proof: the form's name printed for every open
   statement`; Scott, 2026-12-24 10:05 AM Central: "somehow have 'all' proofs pre written in modules and dynamically
   apply them on fail"). Each form is the shared proof of one shape of statement, written once in its module:
   refusal_form (refusal_form.v), frame_form and call_form (call_form.v), kept_form (invariant_form.v). Every proof
   by the form's name is the same one line, `by_form`, which tries the forms in this order and stops at the first that
   closes the goal; that one says which it was (`by_form: <form>`, which tools/grace/rocq_forms.py reads). The order
   is cheapest first, by the seconds each form takes to close one of Task's statements (Task's proof folder,
   2026-12-24: refusal_form 0.029, frame_form 0.035, kept_form 0.132, call_form 0.19). A form written later goes into
   this list once, at its place by cost, and tools/grace/rocq_forms.py, run again, tries it on every open statement:
   nothing is proved again by hand and nothing is picked by a person. Nothing of one atom is named here. *)

Require Import refusal_form call_form invariant_form.

Ltac closed_by_refusal_form := solve [refusal_form]; idtac "by_form: refusal_form".
Ltac closed_by_frame_form := solve [frame_form]; idtac "by_form: frame_form".
Ltac closed_by_kept_form := solve [kept_form]; idtac "by_form: kept_form".
Ltac closed_by_call_form := solve [call_form]; idtac "by_form: call_form".

Ltac by_form := first [ closed_by_refusal_form | closed_by_frame_form | closed_by_kept_form | closed_by_call_form ].
