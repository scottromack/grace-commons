(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Definition Value : Type := string.

Record Call : Type := Build_Call {
call_atom : string ;
call_action : string ;
call_args : (list) (grace.shared_todo_seam.Value) ;
call_answersRefusal : bool ;
call_seam : grace.shared_todo_seam.Value ;
}.

Record Each : Type := Build_Each {
each_atom : string ;
each_action : string ;
each_args : (list) ((list) (grace.shared_todo_seam.Value)) ;
}.

Record Refusal : Type := Build_Refusal {
refusal_code : string ;
refusal_carries : grace.shared_todo_seam.Value ;
}.

Inductive Next : Type :=
| Next_Call : forall (_ : grace.shared_todo_seam.Call) , Next
| Next_Each : forall (_ : grace.shared_todo_seam.Each) , Next
| Next_Refuse : forall (_ : string) , Next
| Next_RefuseCarrying : forall (_ : grace.shared_todo_seam.Refusal) , Next
| Next_Answer : forall (_ : grace.shared_todo_seam.Value) , Next.

Record Runtime : Type := Build_Runtime {
runtime_tagOf : forall (_ : grace.shared_todo_seam.Value) , string ;
runtime_valueOf : forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_field : forall (_ : string) , forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_omitted : forall (_ : string) , forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_text : forall (_ : string) , grace.shared_todo_seam.Value ;
runtime_arm : forall (_ : string) , grace.shared_todo_seam.Value ;
runtime_isText : forall (_ : grace.shared_todo_seam.Value) , bool ;
runtime_isWhole : forall (_ : grace.shared_todo_seam.Value) , bool ;
runtime_same : forall (_ : grace.shared_todo_seam.Value) , forall (_ : grace.shared_todo_seam.Value) , bool ;
runtime_filter : forall (_ : (list) (string)) , forall (_ : (list) (grace.shared_todo_seam.Value)) , grace.shared_todo_seam.Value ;
runtime_items : forall (_ : grace.shared_todo_seam.Value) , (list) (grace.shared_todo_seam.Value) ;
runtime_listOf : forall (_ : (list) (grace.shared_todo_seam.Value)) , grace.shared_todo_seam.Value ;
runtime_once : forall (_ : (list) (grace.shared_todo_seam.Value)) , (list) (grace.shared_todo_seam.Value) ;
runtime_precedes : forall (_ : grace.shared_todo_seam.Value) , forall (_ : grace.shared_todo_seam.Value) , bool ;
runtime_truth : forall (_ : bool) , grace.shared_todo_seam.Value ;
runtime_number : forall (_ : Z) , grace.shared_todo_seam.Value ;
runtime_blank : grace.shared_todo_seam.Value ;
runtime_dropSuffix : forall (_ : string) , forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_ordered : forall (_ : (list) (grace.shared_todo_seam.Value)) , (list) (grace.shared_todo_seam.Value) ;
runtime_isAbsent : forall (_ : grace.shared_todo_seam.Value) , bool ;
runtime_isBlank : forall (_ : grace.shared_todo_seam.Value) , bool ;
runtime_join : forall (_ : (list) (grace.shared_todo_seam.Value)) , grace.shared_todo_seam.Value ;
runtime_find : forall (_ : string) , forall (_ : grace.shared_todo_seam.Value) , forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_seconds : forall (_ : Z) , grace.shared_todo_seam.Value ;
runtime_wholeSeconds : forall (_ : Z) , grace.shared_todo_seam.Value ;
runtime_beforeLast : forall (_ : string) , forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_afterLast : forall (_ : string) , forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_record : forall (_ : (list) (string)) , forall (_ : (list) (grace.shared_todo_seam.Value)) , grace.shared_todo_seam.Value ;
runtime_nothing : grace.shared_todo_seam.Value ;
runtime_noExpiry : grace.shared_todo_seam.Value ;
runtime_normalizedEmail : forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_trimmed : forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_domainOf : forall (_ : grace.shared_todo_seam.Value) , grace.shared_todo_seam.Value ;
runtime_inValidEmails : forall (_ : grace.shared_todo_seam.Value) , bool ;
runtime_longerThan : forall (_ : grace.shared_todo_seam.Value) , forall (_ : Z) , bool ;
runtime_shorterThan : forall (_ : grace.shared_todo_seam.Value) , forall (_ : Z) , bool ;
}.

