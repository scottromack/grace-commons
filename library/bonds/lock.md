---
title: "Bonds: Lock"
nav_order: 1
---

# Bonds: Lock

## Lock

Term lock: one holder at a time over a key of one atom instance (Term atom instance), each holder's hold of it a lease (Term lease).

Term lock need fields: key, the value the needing atom acquires the lock on, no foreign key's key; holder, the value its acquire names; span, how long its acquire asks for; calls, the lock calls the app makes for it (Term closed list); arms, the lock's answers it reads (Term closed list), a partial failure none of them (Term partial failure); writes, the records it writes under the lock.

Term lock offer fields: key, the keys the lock is given over; holder, the holders an acquire may name; span, the length an acquire may ask for; calls, the lock calls offered; arms, every answer each of those calls gives, named per call.

Term acquire: the lock call that asks for the lock on a key, for a holder and a span, and waits while the key is held, by the asking holder too.

Term try_acquire: the lock call that asks for the lock without waiting, and gives no lease while the key is held, by the asking holder too.

Term time left: the lock call that answers how much of a holder's lease is left, or none, an answer of none reading no lease as left from that answer until a later call answers one as left (lock 1), unless a call's no answer for the holder, a time left's included, has come since in the same app action, a run Bond 15 names standing in the app action's place, which holds that reading until a call answers a new lease given to the holder in that app action (lock 2).

Term lease: a holder's hold of the lock on a key, from the acquire or try_acquire that gives it until the holder releases the lock or the lease expiry passes.

Term release: the lock call that ends the asking holder's lease.

Term lease expiry: the instant past which a lease does not hold unless the holder releases the lock first: the instant the offering host gives the lease, on the offering host's clock (lock 3), an answer from a clock of its own that Execution Contract Logic confinement 19 leaves the host's: (its own reading at the giving + the span the acquire or the try_acquire asks for), and not the app action's one reading, which the giving follows by the acquire's wait, at the longest the offer states (lock 5).

Term lock wait timeout: the longest wait the offering atom's rules give an acquire, which lock 5 has the offer state as a length.

```
lock 1: An action of the needing atom MUST write a record a lock need names under writes ONLY IF a call the need names under calls, made in the app action that makes the write, answered the holder's lease on the need's key as left before the write, as the offering atom's rules say, a write in a run Bond 15 names excepted.
lock 2: IF an acquire, a try_acquire, a time left or a release on a lock for a holder answers no answer THEN the needing atom MUST NOT read any of the holder's lease as left, from the answer of a time left as from any other call's, BEFORE a call answers a new lease given to the holder in the same app action, a run Bond 15 names standing in the app action's place (Term no answer).
lock 3: A needing atom MUST NOT read a lease expiry or a span on the lock from a clock other than the offering host's (Execution Contract Logic confinement 7, Logic confinement 19).
lock 4: IF a lock call for a holder answers no answer THEN the needing atom MUST NOT write a record the need names under writes BEFORE a call answers a new lease given to the holder in the same app action, a write in a run Bond 15 names excepted.
lock 5: An offer MUST state, in the rules of the atom that makes the offer, when a holder reads a lease as left AND the longest wait the offer gives an acquire, as a length.
lock 7: An offer MUST NOT read a lease as left, or a lease expiry as passed, from a clock other than the offering host's, the host's own reading at the call, which Execution Contract Logic confinement 19 leaves the host's (Term lease expiry, lock 3).
```

