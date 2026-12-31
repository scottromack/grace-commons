---
title: "Bonds: Seal"
nav_order: 7
---

# Bonds: Seal

## Seal

Why a kind: an atom that has another atom cut a proof over a record set it chose, and then reads how far that atom's proofs reach, cannot say so with the kinds before it (their rows, under *What it is*; the Sealer draft is the case). A follow-up cannot carry it: a scheduled leg owes no follow-up call (Bond 15). A lock holds a key for a span and makes no call apart from the app action's transaction (lock 1, seal 2), a key answers only whether a record carries a value, a permission answers permitted or denied, and a contract is an outside system's. A journal appends and reads and proves nothing, and an outcome shows. So seal is written, offered by an atom that cuts proofs (Tamper Evidence) and needed by an atom that decides which records a proof covers and when (the Sealer draft).

Term seal: the two calls the host makes of the offering atom for a needing atom (seal 2), a request for a checkpoint and a read of the latest checkpoint, over records the offering atom proves unchanged and the needing atom names. The bond kind has two calls and no more.

Term seal call: a request for a checkpoint or a read of the latest checkpoint.

Term checkpoint: one proof the offering atom cuts, at a request for a checkpoint, the seal call that asks for it, over one record set the needing atom names, a record set of the stream the needing atom's seal need names (Term seal need fields), or of one stream where the seal need names none, with the mechanism credential the needing atom gives, each as the rules of the action seal 2 names state it; the request answers the evidence id of the checkpoint or a refusal.

Term latest checkpoint: how far the offering atom's proofs reach in one stream, which a read of the latest checkpoint, the seal call that asks for it, answers for the stream seal 3 names for the call, which the host names in the call, as a place in the reach word of the offer (Term place), or none (seal 3); the host supplies in the call the places of that stream the journal offer serving the needing atom's sealed journal need for that stream keeps, each with the record the journal offer keeps there, at the commit journal 15 names, and the call reads no other place of the journal offer's; a proof covers a place where the proof's record set holds a record at that place, whether or not the journal offer keeps that record unchanged there at that commit (journal 14), and no other place.

Term seal need fields: calls, the seal calls the host makes for it at the needing atom's seam (seal 2, Term closed list); arms, the seal's answers it reads (Term closed list), a partial failure none of them (Term partial failure); reach, the word the needing atom reads the reach in, which the journal offer serving the journal need names under order (seal 5, seal 6); stream, the one stream of the sealed journal needs it is for (seal 5), named where it is for one and blank where it is for none, so an atom whose journal needs name `sealed` under tamper on two streams has exactly one seal need for each pair of a stream and a reach word the journal offers serving its needs on that stream name (seal 5, Bond 16).

Term seal offer fields: calls, the seal calls offered; arms, every answer each of those calls gives, named per call; reach, the word the offering atom writes the reach in, which orders the places of one stream (Term place).

```
seal 1: A seal need MAY meet a seal offer ONLY IF the need's reach and the offer's reach name one word.
seal 2: The host MUST make EVERY seal call the needing atom's seal need names under calls at the needing atom's seam, in a call of an action of the needing atom whose rules name the seal call (Execution Contract Logic confinement 8), each as a call of the offering atom in a transaction apart from the transaction of the needing atom's call and of the app action that makes the needing atom's call (Execution Contract Database 1), so a checkpoint whose request answered an evidence id stands whether the needing atom's call and that app action commit or refuse.
seal 3: A seal offer's read of the latest checkpoint MUST answer, for the stream the seal need names or, where the seal need names none, the stream of the record set of the request for a checkpoint the host made for the seal need that answered an evidence id and whose commit stands highest in the order every commit has (Execution Contract Order 1, Term checkpoint), the highest place of that stream that the journal offer serving the needing atom's sealed journal need for that stream, the one that names the seal need's reach under order (seal 5, seal 7), keeps such that EVERY place of that stream that journal offer keeps at or below that place, in the seal offer's reach word, is covered by a checkpoint whose request the host made for the seal need answered an evidence id, AND MUST answer none where that journal offer keeps no such place, where the journal offers serving a sealed journal need of the needing atom for that stream that name the seal need's reach under order are not exactly one (seal 7 fails an app's build where those journal offers are more than one, and Bond 10 or seal 6 where those journal offers are none, so the answer none stands only for an atom called alone), or where the seal need names no stream and no request for a checkpoint the host made for the seal need answered an evidence id.
seal 4: IF a seal call answers no answer (Term no answer) AND no rule of the needing atom names an answer for the seal call THEN the call of the needing atom in which the host makes the seal call MUST answer state-unavailable (Execution Contract Read 3).
seal 5: IF a journal need of an atom names sealed under tamper THEN the journal need MUST name a stream AND, where a journal offer of an app's atoms serves the journal need, the atom MUST have EXACTLY ONE seal need whose reach is the word that journal offer names under order AND whose stream is that stream AND whose calls name the read of the latest checkpoint.
seal 6: IF a journal need of an atom in an app names sealed under tamper AND a journal offer serves the journal need AND the atom does not have EXACTLY ONE seal need whose stream is a stream the journal need names AND whose reach is the word the journal offer names under order AND whose calls name the read of the latest checkpoint THEN the app's build MUST fail.
seal 7: IF, for one stream and one word under order, the journal offers that serve the journal needs of an atom in an app that name sealed under tamper and that stream, and name that word under order, are more than one THEN the app's build MUST fail.
```

A needing atom keeps nothing of the proofs: the reach is read at each use and the proofs are the offering atom's (seal 3). `sealed` in a journal need's tamper field names that a change to a kept record shows as journal 14 says; the seal offering atom need not be the journal offering atom.

