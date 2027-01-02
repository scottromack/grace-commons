-- The typed grammar of a spec (the council's assets/design/spec-first/step-1.md, items 1 to 5).
--
-- Two start categories, one grammar:
--   Line   a line of a fixed form the spec holds alone: the need and the offer line, the Vocabulary's lists.
--   Entry  a term entry, one tree: its heading and the lines of its form under it (how/spec-format.md, the
--          entry's fields), or an action's: its heading, `Kind: Operation` and its signature, the first fence
--          under the heading (*The tree order*, 5), three lines (GRACE-lang Term signature form). A line
--          break inside an entry is the token ¶. The place ties an action's marker to its signature.
--   Rule   a rule, typed: its places are an action, a record, a field of that record, a value, a condition.
--
-- This module names no spec. A spec's own names (its actions, inputs, refusals, answer arms, records,
-- fields, bounds, actors) come as constants of GraceTypedLex, which tools/grammar/typed.py writes from the
-- trees of the Line category and compiles beside this module. The index of a category is its type:
--   Fld r   a field of the record r, and of no other record: "a field of a field" has no form;
--   Inp a   an input the action a takes; Rfs a  a refusal on a's refuses line; Pay a  an answer a's
--           signature gives; Cond a, Val a  what is said of the call a.
-- An answer arm is a declared name: a member (Mem) or a field of a record (Fld r) the page declares by that
-- spelling, so an arm two entries declare has two trees and one none declares has none.
-- A tree that does not type-check is no tree, so a name no line declares, an input another action takes,
-- a refusal off the refuses line and a payload the signature does not give each fail where they stand.
abstract GraceTyped = {
  flags startcat = Rule ;

  cat
    -- the page's words, free (a declaration line's own words), and the lists of them
    Wd ; Gw ; Nm ;
    [Wd]{1} ; [Gw]{1} ; [Nm]{1} ;
    -- the lines of a fixed form
    Line ; KindV ; RoleV ; Sw ; [Sw]{1} ; Snake ; [Snake]{1} ; Arm ; [Arm]{1} ; Rf ; [Rf]{1} ; Actr ; [Actr]{1} ;
    Cl ; [Cl]{1} ; FldE ; [FldE]{2} ; Sx ; [Sx]{2} ; Rc ; [Rc]{2} ;
    -- value sets, bounds, cited names and need/offer fields, as lines of several parts
    Gi ; [Gi]{1} ; Gp ; [Gp]{1} ; Gd ; [Gd]{1} ; Mb ; [Mb]{1} ; Ps ; Pw ; Pp ; Qp ; [Qp]{2} ; Qs ;
    Bd ; Bq ; [Bq]{1} ; Nc ; [Nc]{1} ; Ci ; [Ci]{2} ;
    Nj ; [Nj]{2} ; Ft ; Fy ; Fl ; Fo ; Fw ; Na ; [Na]{1} ; ArC ; [ArC]{1} ;
    -- the entry: its heading, its form lines, an action's signature, a member's name
    Entry ; Hd ; ELn ; [ELn]{1} ; Sig ; SigC ; SigA ; SigR ; Mem ;
    -- the rule, in the four places of step-1.md item 5
    Rule ; Run ; Chk ; Hst ; Hist ; Stm ; Lat Act ; UEff Mode Act ; Oth Rec ; ThE Rec ; [ThE Rec]{2} ;
    -- the typed places
    Act ; Rec ; Fld Rec ; Actor ; Bnd ;
    -- the names an answer's arm may be made of beside a record's fields: a record said as an identifier, a value set, a name a page cites, a term it defines
    Rsn Rec ; Rpl Rec ; Nmd Rec ; Rcd Rec ; Rol Rec ; Vs ; Cit ; [Cit]{1} ; Trm ; Nmv ;
    Inp Act ; Rfs Act ; Pay Act ;
    Mode ; Op ;
    Ref Mode Act ; Val Mode Act ; UVal Mode Act ; Cmp Mode Act ; UCmp Mode Act ; Cond Mode Act ; UCnd Mode Act ; UPrt Mode Act ; Prt Mode Act ; PrtA Mode Act ; [PrtA Mode Act]{1} ; PrtO Mode Act ; [PrtO Mode Act]{1} ; Qn ; Conj Mode Act ; [Conj Mode Act]{1} ; Disj Mode Act ; [Disj Mode Act]{1} ;
    Cnd Mode Act ; Eff Mode Act ; Src Mode Act Rec ; Verb ;
    Setn ; Pys Act ; RcE Mode Act Rec ; [RcE Mode Act Rec]{2} ; Bar Mode Act ; Cnn Mode Act ;
    -- a name a Term line defines by a condition of one record
    Def ; Dcn Rec ; DPrt Rec ; [DPrt Rec]{2} ; DVal Rec ;
    Cg Act Rec ; [Cg Act Rec]{2} ; FaE Rec ; [FaE Rec]{2} ; FaaE Rec ; [FaaE Rec]{2} ; FlE Rec ; [FlE Rec]{1} ;

  fun
    -- ---------------------------------------------------------------- words and names
    GwWord : Wd -> Gw ;
    GwComma : Gw ;
    MkNm : [Wd] -> Nm ;

    -- ---------------------------------------------------------------- the lines of a fixed form
    -- the entry
    EntryOf : Hd -> KindV -> [ELn] -> Entry ;            -- ### Invalid Id / Kind: Member / Member of: ... / Role: ... / Projection: invalid-id
    EntryKind : Hd -> KindV -> Entry ;                   -- ### List Record / Kind: Type
    EntryOp : Hd -> Sig -> Entry ;                       -- ### Make List / Kind: Operation / the signature's three lines
    H3, H4 : Nm -> Hd ;                                  -- ### Make List
    KType, KField, KMember, KParameter : KindV ;         -- Kind: Member
    EFieldOf, EMemberOf : Nm -> ELn ;                    -- Field of: List Record
    ERole : RoleV -> ELn ;                               -- Role: Outcome
    ROutcome, RRejection, RScope : RoleV ;
    EProj : Wd -> ELn ;                                  -- Projection: invalid-id
    SxOf : Wd -> Sx ;                                    -- one word of a projection of two or more words: cart_id is cart, _, id
    EProjSn : [Sx] -> ELn ;                              -- Projection: cart_id (a field's name said as a signature's input is)
    -- a signature: the call, the answers, the refusals
    SwOf : Wd -> Sw ;                                    -- one word of an identifier: list_id is list, _, id
    MkSnake : [Sw] -> Snake ;
    SigOf : SigC -> SigA -> SigR -> Sig ;
    SigNoRefuses : SigC -> SigA -> Sig ;                 -- a read that refuses nothing says no refuses line
    SigCall : Snake -> [Snake] -> SigC ;                 -- make_list(name, author)
    SigCall0 : Snake -> SigC ;                           -- read()  a call that takes no input
    MkSnakeOpt : [Sw] -> Snake ;                         -- optional reason   an input the call may leave out (no tree is its own argument)
    SigAnswers : [Arm] -> SigA ;                         -- answers list id   |   answers found(name, author) | none
    ArmMem : Mem -> Arm ;                                -- none
    ArmFld : (r : Rec) -> Fld r -> Arm ;                 -- list id
    ArmCall : Mem -> (r : Rec) -> [FlE r] -> Arm ;       -- found(name, author)
    FlOf : (r : Rec) -> Fld r -> FlE r ;                 -- name, author: one field or more of one record
    -- what an action answers beside those (library/execution-contract.md, the paragraph on return values; how/GRACE-lang.md, Term signature form):
    ArmSet : Mem -> Vs -> Arm ;                          -- failed-verification(credential failure): an outcome and its reason, one value set of the page
    ArmRec : (r : Rec) -> Rsn r -> Arm ;                 -- credential: a record, whole
    ArmRecCall : (r : Rec) -> Rsn r -> [FlE r] -> Arm ;  -- gift_card(balance, currency): some fields of one record
    ArmEveryRec : (r : Rec) -> Rsn r -> Arm ;            -- every credential
    ArmEveryFld : (r : Rec) -> Fld r -> Arm ;            -- every credential_id
    ArmEveryCall : (r : Rec) -> Rsn r -> [FlE r] -> Arm ; -- every post(post_id, title, status)
    ArmCite : Cit -> Arm ;                               -- event_id: a name the page cites from another
    ArmCiteCall : Mem -> [Cit] -> Arm ;                  -- accepted(event_id, sequence): a member and the names it carries, each cited
    ArmTrm : Trm -> Arm ;                                -- day_span: anything else the page defines by a Term line
    SigRefuses : [Rf] -> SigR ;                          -- refuses invalid-request | invalid-name
    RfOf : Wd -> Rf ;
    -- the need and the offer line
    LNeed, LOffer : Wd -> [Cl] -> Line ;                 -- Term need key: key actor id; pairs lists.
    ClKey, ClPairs, ClCarried, ClEnds, ClCalls : [Nm] -> Cl ;
    -- the Vocabulary's lists
    LActors : [Actr] -> Line ;                           -- Term actors: the atom; the host; ...
    ActrOf : Nm -> Actr ;
    ActrAlso : Nm -> Nm -> Actr ;                        -- the deployment (also: a deployment)
    ActrAlsoMany : Nm -> Nm -> [Nm] -> Actr ;            -- a pattern (also: a pattern, a writer, a third)
    LRecords : Nm -> [Gw] -> [FldE] -> Line ;            -- Term records: list — one name ..., carrying list id, name and author.
    FldOf : Nm -> FldE ;
    LRecordsGloss : Nm -> [Gw] -> Line ;                 -- Term records: list — one name with its author under one list id.   (the fields are the Field entries of the Type entry whose Projection is the name)
    RcGloss : Nm -> [Gw] -> Rc ;                         -- one record of several on one line
    RcCarry : Nm -> [Gw] -> [FldE] -> Rc ;               -- ... or one with the older carrying clause
    LRecordsMany : [Rc] -> Line ;                        -- Term records: cart — ...; line — ...   (two records or more, `;` between them)
    LVerbs : [Nm] -> Line ;                              -- Term record verbs: identify, carry, ...
    LValueSets : Nm -> [Rf] -> Line ;                    -- Term value sets: action rejection — invalid-request | ...
    LValueSetsNote : Nm -> [Rf] -> [Gw] -> Line ;        --   ; the set is what ...
    LBounds : Nm -> [Gw] -> Line ;
    LCited : [Nm] -> Nm -> Line ;                        -- Term cited: list id, actor id: Shared vocabulary.                       -- Term bounds: string cap (the bound on ...)

    -- ---------------------------------------------------------------- several parts on one line (the Bonds table, the value sets)
    -- A field of a need or an offer line, one constructor for each kind of value the table (library/bonds.md) gives
    -- it; the field's name is a constant of its kind. A field the table gives no kind has no tree: its line has none.
    FtHolder, FtSpan, FtKeep, FtTamper, FtSubject, FtScope : Ft ;       -- typed fields (key is ClKey above)
    FyTakes, FyCarries : Fy ;                                           -- typed list fields
    FlWrites, FlRecords, FlAnswering, FlPlaces, FlControls : Fl ;       -- list fields (pairs, carried by, ends, calls are above)
    FoOnEnd, FoRuns, FoAfter : Fo ;                                     -- one-action fields
    FwCase, FwRow, FwReach, FwStream, FwOrder : Fw ;                    -- fields the table gives no kind: words
    ClTyped : Ft -> Nm -> Cl ;                           -- holder lock holder
    ClTypedList : Fy -> [Na] -> Cl ;                     -- takes actor id, action scope
    ClList : Fl -> [Na] -> Cl ;                          -- records assignment events
    ClOneAction : Fo -> Nm -> Cl ;                       -- on end Recall For Task
    ClWords : Fw -> Nm -> Cl ;                           -- stream invocation journal
    NaOf : Nm -> Na ;                                    -- a name of a call's arm: event id ...
    NaSn : [Sx] -> Na ;                                  -- ... or said as an input is: event_id
    ClArms : [Na] -> Cl ;                                -- arms event_id, events        (a need's list)
    ArCall : Na -> [Na] -> ArC ;                         -- append: event_id, invalid-stream
    ClArmsPer : [ArC] -> Cl ;                            -- arms append: a, b / read: c  (an offer's per-call field)

    -- Words inside a bracket, and the parts of a line of several: a part is a set, a bound or a group of cited names, or words
    GiWord : Wd -> Gi ;
    GiComma, GiSemi, GiColon, GiDash : Gi ;
    GpWord : Wd -> Gp ;
    GpComma : Gp ;
    GpGroup : [Gi] -> Gp ;                               -- (GRACE-lang Closed vocabulary 15)
    GdWord : Wd -> Gd ;
    GdComma, GdDash : Gd ;
    MbOne : Wd -> Mb ;                                   -- a member of one word
    MbMany : Wd -> [Wd] -> Mb ;                          -- a member of two or more words
    MbSn : [Sx] -> Mb ;                                  -- a member said with an underscore: consent_records
    PsOf : Nm -> [Mb] -> Ps ;                            -- state = pending | done
    PsNoted : Nm -> [Mb] -> [Gp] -> Ps ;                 -- action rejection = invalid-request — the codes every action carries
    PwOf : [Gp] -> Pw ;                                  -- a part that lists nothing: words
    PpS : Ps -> Pp ;
    PpW : Pw -> Pp ;
    QpSemi, QpDot : Pp -> Qp ;                           -- a part with the mark that stands before it
    QsSemi, QsDot : Ps -> Qs ;
    LSets2 : Ps -> Qs -> Line ;                          -- Term value sets: two sets
    LSetsW2 : Pw -> Qp -> Line ;                         -- Term value sets: words, then a part
    LSetsN : Pp -> [Qp] -> Line ;                        -- Term value sets: three parts or more
    LSetsW1 : Pw -> Line ;                               -- Term value sets: empty.
    BdBare : Nm -> Bd ;                                  -- string cap
    BdNote : Nm -> [Gi] -> Bd ;                          -- string cap (the bound on ...)
    BqSemi, BqComma : Bd -> Bq ;
    LBounds1 : Nm -> Line ;                              -- Term bounds: string cap.
    LBoundsN : Bd -> [Bq] -> Line ;                      -- Term bounds: two bounds or more
    NcOf : Nm -> Nc ;
    NcSn : [Sx] -> Nc ;                                  -- try_acquire
    CiNames : [Nc] -> Nm -> Ci ;                         -- actor id, credential id: Shared vocabulary
    CiWords : [Gd] -> Ci ;                               -- Execution Contract Logic confinement 14 — the seam
    LCitedMany : [Ci] -> Line ;                          -- Term cited: two groups, or words and a group
    LCitedW1 : [Gd] -> Line ;                            -- Term cited: none.
    LRecordsNone : Nm -> Line ;                          -- Term records: none.
    EWirePinned : ELn ;                                  -- Wire: pinned
    EParamOf : Nm -> ELn ;                               -- Parameter of: Read
    NjOf : Nm -> Nj ;                                    -- one of several names an entry line joins with a comma and `and`
    EParamOfMany : [Nj] -> ELn ;                         -- Parameter of: Suspend, Reinstate and Close
    EMemberOfMany : [Nj] -> ELn ;                        -- Member of: the Attest rejection and the Mint Actor Id rejection

    -- ---------------------------------------------------------------- the rule, in four places
    PRun : Run -> Rule ;                                 -- run by the interpreter
    PChk : Chk -> Rule ;                                 -- checked against the declarations
    PHst : Hst -> Rule ;                                 -- a host rule, a hypothesis by name
    PHist : Hist -> Rule ;                               -- a statement over every history
    PLat : (a : Act) -> Lat a -> Rule ;                  -- a rule of one call that no run gives a meaning yet (the fifth kind: it stands beside the rules that run, and the check refuses a spec that says one)

    -- a rule of one call (run): an action, a condition or none, and one effect (rule-forms.md, *The two compared, and settled*, 2 and 5).
    -- The effects are the language's verbs (GRACE-lang Term effect verbs): answer a refusal or a payload, set a field (its verb a place of the form:
    -- give, replace), take out, and MUST NOT write. An effect that names no input has no mode, so a rule with no condition and none says the mode
    -- twice over; the two trees differ in an index the tree does not carry and are one tree (typed.py).
    RDo : (a : Act) -> ({m} : Mode) -> Cnd m a -> Eff m a -> Run ;       -- IF c THEN [A] MUST answer invalid-name.   |   [A] MUST take out the list.
    CNone : ({m} : Mode) -> ({a} : Act) -> Cnd m a ;                     -- no condition
    CIf : ({m} : Mode) -> ({a} : Act) -> Cond m a -> Cnd m a ;           -- IF c THEN
    ERefuse : ({m} : Mode) -> ({a} : Act) -> Rfs a -> Eff m a ;          -- answer invalid-name
    EAnswer : ({m} : Mode) -> ({a} : Act) -> Pay a -> Eff m a ;          -- answer none
    ESet : ({m} : Mode) -> ({a} : Act) -> Verb -> (r : Rec) -> Fld r -> Src m a r -> Eff m a ;   -- give the list the list id the host allocated for the call   |   replace the list's name with the name the call carries
    ETakeOut : ({m} : Mode) -> ({a} : Act) -> Rec -> Eff m a ;           -- take out the list
    ENoWrite : ({m} : Mode) -> ({a} : Act) -> Eff m a ;                  -- NOT write
    VGive, VReplace : Verb ;                                             -- the verb of a set: its sense is GRACE-lang Term effect verbs'
    SHost : ({m} : Mode) -> ({a} : Act) -> ({r} : Rec) -> Src m a r ;      -- the host allocated for the call (give the list the list id the host allocated for the call)
    SVal : ({m} : Mode) -> ({a} : Act) -> ({r} : Rec) -> Val m a -> Src m a r ;           -- a value: an input, a stored field, blank, a bound

    -- a rule of one call with no meaning yet: an action, a condition or none, and one effect no run gives a meaning yet. Its effects are UEff's, each a form of its own:
    -- the interpreter does not run it, keeps_rule is false on a call of the action, and the check refuses it (form-without-a-meaning).
    LCnd : ({m} : Mode) -> ({a} : Act) -> UCnd m a -> Eff m a -> Lat a ;   -- a condition no run gives a meaning yet, and an effect one does: IF no task EXISTS for the task id OR the task is removed THEN [Edit] MUST answer not-known.
    LBoth : ({m} : Mode) -> ({a} : Act) -> UCnd m a -> UEff m a -> Lat a ;   -- and an effect none does
    LEff : ({m} : Mode) -> ({a} : Act) -> Cnd m a -> UEff m a -> Lat a ;   -- [Complete] MUST leave EVERY field of the task other than task state, completion instant AND completer.
    LOnly : ({m} : Mode) -> ({a} : Act) -> Bar m a -> Cnn m a -> Lat a ;   -- [Verify] MUST record a verifier ONLY IF the check function answers a match: a bar on the effect, and no duty to have it
    BarE : ({m} : Mode) -> ({a} : Act) -> Eff m a -> Bar m a ;
    BarU : ({m} : Mode) -> ({a} : Act) -> UEff m a -> Bar m a ;
    BarRec : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> Bar m a ;       -- record a verifier   (a write of the field at all, said of a bar alone)
    CnnC : ({m} : Mode) -> ({a} : Act) -> Cond m a -> Cnn m a ;
    CnnU : ({m} : Mode) -> ({a} : Act) -> UCnd m a -> Cnn m a ;
    ULeave : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Oth r -> UEff m a ;   -- MUST leave EVERY field of the task other than ... (the fields the action changes)
    -- the effects read and not yet meant, the forms the two atoms say most (rule-forms.md, *The two compared, and settled*, 3 and 4): a field set (record, stand, stamp, give,
    -- assign, replace: the verb is the word the sentence opens with, and a form names what it prints), and a field left as it was
    UStand : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Mem -> UEff m a ;              -- stand the task in pending
    ULeaveStanding : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Mem -> UEff m a ;     -- leave the task standing in pending
    UStamp : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;           -- stamp completion instant from the injected now   (a field that is no instant has no tree)
    URecNone : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;         -- record no expiry instant
    URecCarried : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;      -- record a credential name the call carries
    URecFlds : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> [FaE r] -> UEff m a ;       -- record principal reference, credential type and presented id
    UGiveCarried : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;     -- give the task the list id the call carries
    UAssignFresh : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;     -- assign a fresh credential id
    UReplBlank : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;       -- replace the removal instant with blank
    UReplBlanks : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> [ThE r] -> UEff m a ;    -- replace the completion instant AND the completer with blank
    UNoStamp : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;         -- NOT stamp last edit instant
    UNoChange : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;        -- NOT change the task id   |   NOT change a task's list id
    UNoChangeOther : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Oth r -> UEff m a ;   -- NOT change a field other than description, note and last edit instant
    UNoRecordBeside : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;  -- NOT record a field beside the verifier
    URecTerm : ({m} : Mode) -> ({a} : Act) -> Trm -> UEff m a ;                        -- record the default actor type   (a value the page names by a Term line and says no field of)
    UTakeAs : ({m} : Mode) -> ({a} : Act) -> Inp a -> UVal m a -> UEff m a ;               -- take the window as the default window
    UAnswerNone : ({m} : Mode) -> ({a} : Act) -> ({r} : Rec) -> Rpl r -> UEff m a ;                         -- answer no tasks   (none of a kind)
    UAnswerNoFld : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;         -- answer no task ids
    UNoAnswer : ({m} : Mode) -> ({a} : Act) -> Rec -> UEff m a ;                           -- NOT answer the task
    UNoAnswerFld : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;         -- NOT answer a verifier
    RolNamed : (r : Rec) -> Nmd r -> Rol r ;                                                -- the prior credential: the record a call names
    RolRecorded : (r : Rec) -> Rcd r -> Rol r ;                                             -- the successor: the record an admitted call records
    UAnswerArm : ({m} : Mode) -> ({a} : Act) -> Pys a -> UEff m a ;                         -- answer no-active-credential   |   answer verified   (an arm by its member, or a member of the set an arm carries)
    UAnswerNoRec : ({m} : Mode) -> ({a} : Act) -> Rec -> UEff m a ;                         -- answer no credential   (none of a kind, said of one)
    UAnswerEvery : ({m} : Mode) -> ({a} : Act) -> Rec -> UEff m a ;                         -- answer EVERY matching credential
    UAnswerFldEvery : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;       -- answer the effective status of EVERY matching credential
    UOrder : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;                -- order the answer by assignment instant, earliest first
    UOrderTwo : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rpl r -> Fld r -> Fld r -> UEff m a ;    -- order two consent records sharing a grant instant by consent id ascending
    UOrderThen : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rpl r -> Fld r -> Fld r -> Fld r -> UEff m a ;   -- the two in one sentence
    URecSup : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UEff m a ;               -- record a supplied expiry instant   (into its own field)
    URecList : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> [RcE m a r] -> UEff m a ;        -- record revoked by reference, reason as revocation reason and now as revocation instant
    RcF : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> RcE m a r ;
    RcAs : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Val m a -> Fld r -> RcE m a r ;
    URecSameOn : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rol r -> [FaE r] -> Rol r -> UEff m a ;   -- record the prior credential's principal reference and credential name on the successor
    URoleStand : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rol r -> Mem -> UEff m a ;     -- stand the prior credential in rotated
    URecAsOf : ({m} : Mode) -> ({a} : Act) -> UVal m a -> (r : Rec) -> Rol r -> Fld r -> UEff m a ;   -- record now as the prior credential's rotation instant
    URecOn : ({m} : Mode) -> ({a} : Act) -> UVal m a -> (r : Rec) -> Rol r -> UEff m a ;    -- record a supplied expiry instant on the successor
    URecNoOn : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> Rol r -> UEff m a ;     -- record no expiry instant on the successor
    URecDerivedOf : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> Inp a -> Rol r -> UEff m a ;   -- record the verifier derived from the new credential material as the successor's verifier
    UAssignOf : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rol r -> Fld r -> UEff m a ;    -- assign the successor a fresh credential id
    UAnswerOf : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rol r -> Fld r -> UEff m a ;    -- answer the successor's credential id
    URecNew : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rol r -> UVal m a -> UEff m a ;   -- record a successor credential carrying the prior credential's pair
    UNoRetainBeyondOf : ({m} : Mode) -> ({a} : Act) -> Trm -> (r : Rec) -> Rol r -> Fld r -> UEff m a ;   -- NOT retain new credential material beyond the successor's verifier
    URecOne : ({m} : Mode) -> ({a} : Act) -> Rec -> UEff m a ;                              -- record EXACTLY ONE task per successful call   (a record made whole)
    URecOneWith : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> [Cg a r] -> UEff m a ;        -- record EXACTLY ONE product carrying the product id the host allocated for the call, the name of the call AND the options of the call
    CgCall : ({a} : Act) -> (r : Rec) -> Inp a -> Cg a r ;                                  -- the name of the call
    CgSeam : ({a} : Act) -> (r : Rec) -> Fld r -> Cg a r ;                                  -- the product id the host allocated for the call   |   the line id the seam supplies
    CgCallAs : ({a} : Act) -> (r : Rec) -> Inp a -> Fld r -> Cg a r ;                       -- the category id of the call as parent category
    UJournal : ({m} : Mode) -> ({a} : Act) -> Nmv -> UEff m a ;                              -- append one task events record through the atom's journal need
    UJournalEvery : ({m} : Mode) -> ({a} : Act) -> Nmv -> UEff m a ;                        -- ... for EVERY admitted call
    UTakeOutOne : ({m} : Mode) -> ({a} : Act) -> Rec -> Ref m a -> UEff m a ;               -- take out the due date carrying the item reference
    UTakeOutEvery : ({m} : Mode) -> ({a} : Act) -> Rec -> Ref m a -> UEff m a ;             -- take out EVERY entry that carries the item id
    URecAs : ({m} : Mode) -> ({a} : Act) -> UVal m a -> (r : Rec) -> Fld r -> UEff m a ;   -- record now as registration instant   |   record the default expiry as the expiry instant
    URecDerived : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> Inp a -> UEff m a ;   -- record the verifier derived from the credential material as the verifier   (a host function's value, into its own field)
    UGive : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> UVal m a -> UEff m a ;         -- give the task the normalized note   (the field is the value's own)
    UNoRecordField : ({m} : Mode) -> ({a} : Act) -> UEff m a ;                         -- NOT record a field
    UNoRetain : ({m} : Mode) -> ({a} : Act) -> Trm -> UEff m a ;                       -- NOT retain presented material
    UNoRetainBeyond : ({m} : Mode) -> ({a} : Act) -> Trm -> (r : Rec) -> Fld r -> UEff m a ;   -- NOT retain credential material beyond the verifier
    ThOf : (r : Rec) -> Fld r -> ThE r ;                 -- the completer: one field of a list said each with its article
    OthOne : (r : Rec) -> Fld r -> Oth r ;               -- other than removal instant
    OthAnd : (r : Rec) -> [FaE r] -> Oth r ;             -- other than description, note and last edit instant (the older spelling of the list, with `and`)
    OthMany : (r : Rec) -> [FaaE r] -> Oth r ;           -- other than task state, completion instant AND completer

    -- a rule checked against the declarations
    BIdentify : Actor -> (r : Rec) -> Fld r -> Chk ;     -- The atom MUST identify a list by the list's list id.
    BCarry : (r : Rec) -> [FaE r] -> Chk ;               -- EVERY list MUST carry list id, name and author.
    BMayCarry : (r : Rec) -> Fld r -> Chk ;               -- A task MAY carry last edit instant. (a form no run gives a meaning yet: the check refuses a spec that says it)
    BNoTake : (a : Act) -> (r : Rec) -> Fld r -> Actor -> Chk ;  -- [A] MUST NOT take a list id from the business caller.

    -- a host rule
    HAllocate : Actor -> (r : Rec) -> Fld r -> Act -> Hst ;     -- The host MUST allocate the list id for [A] at the atom's seam.
    HNoReuse : Actor -> (r : Rec) -> Fld r -> Hst ;             -- The host MUST NOT reuse a list id.

    -- a statement over every history (rule-forms.md, *The two compared, and settled*, 5 and 7): what a record of a kind carries, or how two of its fields
    -- compare, that no two share a key, what stays the same between versions, what stays once it is reached. A rule over a history says one as it stands (HRule),
    -- or an auditor finds it (HFind): `An auditor MUST find` is a wrapper, no form of its own. A statement a page says only one way has only that wording. Where a
    -- check's sentence and the rule it cites say one statement they are one tree inside the wrapper (typed.py names the pairs that are not).
    HRule : Stm -> Hist ;
    HFind : Actor -> Stm -> Hist ;
    SNoTwo : (r : Rec) -> Fld r -> Stm ;                        -- A list id MUST NOT name two list records.   |   ... no two list records sharing a list id across the committed versions.
    SSame : (r : Rec) -> Fld r -> Stm ;                         -- A list's author MUST NOT change between two versions of the list.   |   ... every list's author the same in every version of the list.
    SNoChange : (r : Rec) -> Fld r -> Stm ;                     -- An action MUST NOT change a list's list id.
    SStays : (r : Rec) -> Fld r -> Stm ;                        -- A list id a deleted list carried MUST NOT name a list again.
    SKeep : (r : Rec) -> Fld r -> Fld r -> Fld r -> Stm ;       -- ... across two successive versions of a list whose names differ, the list id and the author unchanged.
    SAfter : Rec -> Stm ;                                       -- ... no list record in a version that follows a version that deleted the list.
    SRepeat : (r : Rec) -> Fld r -> Stm ;                       -- ... no two successive versions of a list that carry one name, neither of which deleted the list.
    SCarries : (r : Rec) -> [FaaE r] -> Stm ;                   -- ... EVERY list carrying list id, name AND author.

    -- ---------------------------------------------------------------- the references
    -- An input is said one way in a rule: every input of a rule is bare ("the name"), or every one is said with
    -- the call carrying it ("the name the call carries"). A rule that says one way cannot say the other, so a
    -- bare "the name" beside "the name the call carries" is not read as the stored name: it has no reading.
    Bare, Carried : Mode ;
    RBare : ({a} : Act) -> Inp a -> Ref Bare a ;         -- the name
    RCarried : ({a} : Act) -> Inp a -> Ref Carried a ;   -- the name the call carries
    VRef : ({m} : Mode) -> ({a} : Act) -> Ref m a -> Val m a ;
    VStored : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> Val m a ;   -- the list's name: always with its owner, one level
    VBlank : ({m} : Mode) -> ({a} : Act) -> Val m a ;    -- blank
    VBound : ({m} : Mode) -> ({a} : Act) -> Bnd -> Val m a ;   -- the string cap
    VLat : ({m} : Mode) -> ({a} : Act) -> UVal m a -> Val m a ;   -- a value no run gives a meaning yet (UVal is its kind: the proofs look at this one constructor and never inside it)
    UMember : ({m} : Mode) -> ({a} : Act) -> Mem -> UVal m a ;   -- done: a member of a value set
    -- the values the two pages say and no run gives a meaning yet (rule-forms.md, the values): each is a name of the page or a host function's name over an input, and nothing of what it does
    UNorm : ({m} : Mode) -> ({a} : Act) -> Inp a -> UVal m a ;                  -- the normalized description   (a host function over an input)
    UOfRole : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rol r -> Fld r -> UVal m a ;      -- the prior credential's rotation instant   |   the successor's credential id
    UOfRoleTerm : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Rol r -> Nmv -> UVal m a ;    -- the prior credential's pair
    UNow : ({m} : Mode) -> ({a} : Act) -> UVal m a ;                            -- now   (an instant: only a field that is an instant takes it)
    UNamed : ({m} : Mode) -> ({a} : Act) -> Nmv -> UVal m a ;                   -- the default expiry   (a named value of the page, by its name alone)
    UWord : ({m} : Mode) -> ({a} : Act) -> Nmv -> UVal m a ;                    -- no expiry   (a word an input may be that no value set lists)
    USupplied : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Fld r -> UVal m a ;  -- a supplied expiry instant   (the input of that field, where it is not blank)

    -- ---------------------------------------------------------------- the condition
    OEq, ONeq, OExc, ONexc : Op ;
    OPre, ONpre : Op ;                                   -- PRECEDES, DOES NOT PRECEDE (an instant before another): no run gives it a meaning yet
    CmpOf : ({m} : Mode) -> ({a} : Act) -> Val m a -> Op -> Val m a -> Cmp m a ;
    CLat : ({m} : Mode) -> ({a} : Act) -> UCmp m a -> Cmp m a ;      -- a comparison no run gives a meaning yet (UCmp is its kind: the proofs look at this one constructor and never inside it)
    UMal, UNmal : ({m} : Mode) -> ({a} : Act) -> Val m a -> UCmp m a ;      -- the task id is malformed   |   the note is not malformed (the host's answer)
    UIn, UNin : ({m} : Mode) -> ({a} : Act) -> Val m a -> Setn -> UCmp m a ;      -- credential material IS IN the empty materials   |   the actor type IS NOT IN the actor types   (a set the page names, by its name or its plural)
    UAny : ({m} : Mode) -> ({a} : Act) -> Nmv -> Op -> Val m a -> UCmp m a ;      -- a string input EXCEEDS the length bound   (any input of a kind a Term line names)
    CCmp : ({m} : Mode) -> ({a} : Act) -> Cmp m a -> Cond m a ;
    CAnd : ({m} : Mode) -> ({a} : Act) -> Cmp m a -> [Conj m a] -> Cond m a ;      -- c AND c AND c
    ConjOf : ({m} : Mode) -> ({a} : Act) -> Cmp m a -> Conj m a ;
    COr : ({m} : Mode) -> ({a} : Act) -> Cmp m a -> [Disj m a] -> Cond m a ;       -- c OR c OR c
    DisjOf : ({m} : Mode) -> ({a} : Act) -> Cmp m a -> Disj m a ;
    -- a condition no run gives a meaning yet (UCnd is its kind; a rule whose condition is one is of the fifth kind, LCnd and LBoth): a part no Cond reads (UPrt), or a join of parts, flat under one
    -- joiner, of which one is a part no Cond reads or an EXISTS (a Cond has an EXISTS only alone). A condition every part of which a Cond reads is a Cond and never a UCnd.
    UOne : ({m} : Mode) -> ({a} : Act) -> UPrt m a -> UCnd m a ;                            -- the task is removed
    UAnd : ({m} : Mode) -> ({a} : Act) -> Prt m a -> [PrtA m a] -> UCnd m a ;               -- p AND p AND p
    UOr : ({m} : Mode) -> ({a} : Act) -> Prt m a -> [PrtO m a] -> UCnd m a ;                -- p OR p OR p
    PrtAOf : ({m} : Mode) -> ({a} : Act) -> Prt m a -> PrtA m a ;
    PrtOOf : ({m} : Mode) -> ({a} : Act) -> Prt m a -> PrtO m a ;
    PCmp : ({m} : Mode) -> ({a} : Act) -> Cmp m a -> Prt m a ;                              -- a comparison
    PEx : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Ref m a -> Prt m a ;                  -- a list EXISTS for the list id
    PNoEx : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Ref m a -> Prt m a ;                -- no list EXISTS for the list id
    PU : ({m} : Mode) -> ({a} : Act) -> UPrt m a -> Prt m a ;                               -- a part no Cond reads
    QnA, QnNo, QnAnother : Qn ;                                                             -- a, no, another
    UIs : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Nmv -> UPrt m a ;                     -- the task is removed   (a named condition of one record)
    UIsNot : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Nmv -> UPrt m a ;                  -- the consent record is not withdrawn
    UCarries : ({m} : Mode) -> ({a} : Act) -> Qn -> (r : Rec) -> Val m a -> UPrt m a ;      -- a task carries the list id   |   no task carries the list id the call carries
    UCarriesF : ({m} : Mode) -> ({a} : Act) -> Qn -> (r : Rec) -> Fld r -> UPrt m a ;        -- the credential carries no verifier   (a spelling of the field EQUALS blank, said of the record)
    UFound : ({m} : Mode) -> ({a} : Act) -> Qn -> Nmv -> Ref m a -> UPrt m a ;              -- an effective-active credential EXISTS for the credential id   (a record found by a condition a Term line names)
    UFoundFor : ({m} : Mode) -> ({a} : Act) -> Qn -> Nmv -> Nmv -> UPrt m a ;               -- an effective-active credential EXISTS for the pair
    UNames : ({m} : Mode) -> ({a} : Act) -> Val m a -> Qn -> Nmv -> UPrt m a ;               -- the credential type names no default validity   (what a declared table names)
    UFnRefuses : ({m} : Mode) -> ({a} : Act) -> Nmv -> Val m a -> UPrt m a ;                -- the derivation function refuses the credential material   (what a host function answers)
    UFnTakes : ({m} : Mode) -> ({a} : Act) -> Nmv -> Val m a -> UPrt m a ;                  -- the derivation function takes the presented material   (the denial of refuses)
    UFnAnswers : ({m} : Mode) -> ({a} : Act) -> Nmv -> Qn -> Nmv -> UPrt m a ;              -- the check function answers a match   |   answers no match
    UFnSays : ({m} : Mode) -> ({a} : Act) -> Nmv -> Nmv -> UPrt m a ;                       -- the renewal test answers outdated
    UNamesB : ({m} : Mode) -> ({a} : Act) -> Val m a -> Qn -> Bnd -> UPrt m a ;              -- the credential type names no default validity   (a bound the page's table may name)
    UFilterField : ({m} : Mode) -> ({a} : Act) -> Inp a -> Op -> Val m a -> UPrt m a ;      -- a filter names a field whose value EQUALS blank
    UDbRefuses : ({m} : Mode) -> ({a} : Act) -> UPrt m a ;                                  -- the database refuses the write
    UActAnswers : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> UPrt m a ;                    -- [Read] answers a task
    UOmits : ({m} : Mode) -> ({a} : Act) -> Inp a -> UPrt m a ;                             -- the call omits the optional window
    UMatches : ({m} : Mode) -> ({a} : Act) -> Val m a -> Qn -> (r : Rec) -> Nmv -> Val m a -> UPrt m a ;   -- the normalized description matches no task in the active set of the list id the call carries
    CExists : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Ref m a -> Cond m a ;      -- a list EXISTS for the list id
    CNoExists : ({m} : Mode) -> ({a} : Act) -> (r : Rec) -> Ref m a -> Cond m a ;    -- no list EXISTS for the list id

    -- ---------------------------------------------------------------- a name a Term line defines by a condition
    -- The condition is of one record, its parts flat under one joiner, and each part is one a rule's condition has (a comparison of a stored field, CmpOf;
    -- a named condition, UIs), said of `whose`, `its` and `that is` where a rule says it of `the credential's`. The name is the constant the rules say (Nmv), so a rule
    -- and the line it leans on are tied by the tree, and no second meaning is written: the definition is put where the name stands.
    LDef : Def -> Line ;                                         -- a line of the page like the others, so what reads the lines has it with no new place
    DefOne : Nmv -> (r : Rec) -> Dcn r -> Def ;                  -- Term lapsed credential: a credential whose status EQUALS active AND that is lapsed
    DefAll : Nmv -> (r : Rec) -> Rpl r -> Dcn r -> Def ;         -- Term active grant set: the grants whose status EQUALS active
    DefAllOf : Nmv -> (r : Rec) -> Rpl r -> Fld r -> Dcn r -> Def ;  -- Term active set: the tasks of one list id whose task state EQUALS pending AND whose removal instant EQUALS blank
    DcOne : (r : Rec) -> DPrt r -> Dcn r ;
    DcAnd, DcOr : (r : Rec) -> [DPrt r] -> Dcn r ;
    DpCmp : (r : Rec) -> Fld r -> Op -> DVal r -> DPrt r ;       -- whose expiry instant EQUALS blank
    DpPre, DpNpre : (r : Rec) -> Fld r -> DPrt r ;               -- now PRECEDES its expiry instant   |   now DOES NOT PRECEDE its expiry instant   (a field that is an instant)
    DpIs, DpIsNot : (r : Rec) -> Nmv -> DPrt r ;                 -- that is live   |   that is not live
    DvBlank : (r : Rec) -> DVal r ;
    DvMem : (r : Rec) -> Mem -> DVal r ;
    DvBnd : (r : Rec) -> Bnd -> DVal r ;
    DvFld : (r : Rec) -> Fld r -> DVal r ;                       -- its expiry instant   (another field of the same record)

    -- ---------------------------------------------------------------- lists of fields
    FaOf : (r : Rec) -> Fld r -> FaE r ;                         -- list id, name and author
    FaaOf : (r : Rec) -> Fld r -> FaaE r ;                       -- name AND author
}
