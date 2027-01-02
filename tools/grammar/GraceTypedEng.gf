-- The English of GraceTyped: each tree prints as the line or the rule it parses from, token by token
-- (tools/grammar/grammar.py's tokenizer reads both sides). The page's own names are not here: they are
-- the constants of GraceTypedLex, written from the page's declarations by tools/grammar/typed.py.
concrete GraceTypedEng of GraceTyped = {
  param
    Alone = Said | NotSaid ;
    Says = Both | RuleOnly | FindOnly ;     -- the ways a page says a statement over a history: as a rule, as what an auditor finds, or either
    Kind = Gives | Replaces ;     -- how a verb of a set says its record: `give the list ...`, `replace the list's name with ...`      -- whether a field may be said with no record beside it (see mkRefFld)

  lincat
    Wd, Gw, Nm = Str ;
    [Wd], [Gw], [Nm] = Str ;
    Sx, [Sx], Rc, [Rc] = Str ;
    Line, KindV, RoleV, Sw, [Sw], Snake, [Snake], Arm, [Arm], Rf, [Rf], Actr, [Actr], Cl, [Cl], FldE, [FldE] = Str ;
    Entry, Hd, ELn, [ELn], Sig, SigC, SigA, SigR, Mem = Str ;
    Rule, Run, Chk, Hst, Hist = Str ;
    Lat = { c : Str ; e : Str } ;
    UEff, Oth, ThE, [ThE] = Str ;
    Stm = { rule : Str ; find : Str ; says : Says } ;
    Act, Rec, Actor, Bnd = Str ;
    Rsn, Rpl, Nmd, Rcd, Vs, Cit, [Cit], Trm, Nmv, Qn, UCnd, UPrt = Str ;
    Prt, PrtA, [PrtA], PrtO, [PrtO] = { s : Str ; u : Alone } ;      -- u: the part is no Cond's (an EXISTS in a join, or a part no run gives a meaning yet)
    Fld = FldR ;
    Rol = Str ;
    Inp, Rfs, Pay, Mode, Op, Cmp, UCmp, Cond, Conj, [Conj], Disj, [Disj] = Str ;
    -- a reference and a value: as they stand, and as they lead a comparison (`IF principal reference EQUALS blank`: an input may lose its article there, an older spelling)
    Ref, Val = { s : Str ; l : Str } ;
    UVal = { s : Str ; l : Str ; i : Alone } ;      -- i: the value is an instant, so only a field that is an instant takes it
    Cnd, Eff, Src, Setn, Pys, Bar, Cnn = Str ;
    Def, Dcn, DPrt, DVal = Str ;
    [DPrt] = { a : Str ; o : Str } ;
    RcE, [RcE] = { s : Str ; u : Alone } ;      -- u: an item says what it is recorded as
    Verb = { s : Str ; k : Kind } ;
    Cg, [Cg], FaE, [FaE], FaaE, [FaaE], FlE, [FlE] = Str ;
    Gi, [Gi], Gp, [Gp], Gd, [Gd], Mb, [Mb], Ps, Pw, Pp, Qp, [Qp], Qs, Bd, Bq, [Bq], Nc, [Nc], Ci, [Ci] = Str ;
    Nj, [Nj], Ft, Fy, Fl, Fo, Fw, Na, [Na], ArC, [ArC] = Str ;

  oper
    FldR : Type = { sg : Str ; pl : Str ; sn : Str ; alone : Alone ; bare : Alone ; inst : Alone } ;
    -- a field that is an instant (its last word): a stamp and a record of now are of such a field and of no other
    isInst : Str -> Alone = \w -> case w of { "instant" => Said ; _ => NotSaid } ;
    instOnly : FldR -> Str -> Str = \f, s -> case f.inst of { Said => s ; NotSaid => variants {} } ;
    gateInst : { s : Str ; l : Str ; i : Alone } -> FldR -> Str -> Str = \u, f, s -> case u.i of { Said => instOnly f s ; NotSaid => s } ;
    -- a field's two numbers: the plural is the last word with an s ("whose names differ"), and it is said here once
    -- sn is the same field said as a signature's input is (list_id)
    -- A field may be said with no record beside it (a signature's answer, a rule that takes, allocates or reuses one) only where it
    -- is the field of the record that an Identity line identifies by it alone. A record that holds it as a reference says it
    -- with its owner and nowhere else (mkRefFld), so the phrase that says it bare has no tree for that field and one for the other's.
    mkFld : Str -> Str -> Str -> FldR = \init, last, snake -> { sg = init ++ last ; pl = init ++ (last + "s") ; sn = snake ; alone = Said ; bare = Said ; inst = isInst last } ;
    mkRefFld : Str -> Str -> Str -> FldR = \init, last, snake -> { sg = init ++ last ; pl = init ++ (last + "s") ; sn = snake ; alone = NotSaid ; bare = Said ; inst = isInst last } ;
    -- a field's name said with no owner beside it (`the task state`, an older spelling of `the task's state`): only where no input of an action is said in those words,
    -- and no second record holds a field of them, for else the phrase has two trees (mkFldN and mkRefFldN are the two, for a field that is said with its owner alone)
    mkFldN : Str -> Str -> Str -> FldR = \init, last, snake -> { sg = init ++ last ; pl = init ++ (last + "s") ; sn = snake ; alone = Said ; bare = NotSaid ; inst = isInst last } ;
    mkRefFldN : Str -> Str -> Str -> FldR = \init, last, snake -> { sg = init ++ last ; pl = init ++ (last + "s") ; sn = snake ; alone = NotSaid ; bare = NotSaid ; inst = isInst last } ;
    ownerless : FldR -> Str = \f -> case f.bare of { Said => "the" ++ f.sg ; NotSaid => variants {} } ;
    bareOnly : FldR -> Str -> Str = \f, s -> case f.alone of { Said => s ; NotSaid => variants {} } ;
    -- a stored field said with its owner, and the list of the fields an answer carries
    owned : Str -> Str -> Str = \r, f -> "the" ++ r ++ "'s" ++ f ;
    rising : Str = variants { "," ++ "earliest" ++ "first" ; "ascending" ; "," ++ "rising" } ;
    two : Str -> FldR -> FldR -> Str = \p, f, k -> "two" ++ p ++ "sharing" ++ variants { "a" ; "an" } ++ f.sg ++ "by" ++ k.sg ++ variants { "ascending" ; "," ++ "ascending" ; "," ++ "rising" } ;
    orSaid : Alone -> Alone -> Alone = \x, y -> case x of { Said => Said ; NotSaid => y } ;
    -- a join of parts is a condition no Cond reads where one of its parts is (an EXISTS in a join, a part no run gives a meaning yet); else it is the Cond's and has no tree here
    joinOnly : { s : Str ; u : Alone } -> { s : Str ; u : Alone } -> Str -> Str = \p, ps, j -> case orSaid p.u ps.u of { Said => p.s ++ j ++ ps.s ; NotSaid => variants {} } ;
    and2 : Str -> Str -> Str = \x, y -> x ++ "AND" ++ y ;
    and3 : Str -> Str -> Str -> Str = \x, y, z -> x ++ "," ++ y ++ "AND" ++ z ;
    and4 : Str -> Str -> Str -> Str -> Str = \w, x, y, z -> w ++ "," ++ x ++ "," ++ y ++ "AND" ++ z ;

  lin
    -- ---------------------------------------------------------------- words and names
    GwWord w = w ;
    GwComma = "," ;
    MkNm ws = ws ;
    BaseWd w = w ;
    ConsWd w ws = w ++ ws ;
    BaseGw w = w ;
    ConsGw w ws = w ++ ws ;
    BaseNm n = n ;
    ConsNm n ns = n ++ "," ++ ns ;

    -- ---------------------------------------------------------------- the lines of a fixed form
    -- the entry: the lines of one entry are told apart by the token ¶
    EntryOf h k es = h ++ "¶" ++ "Kind" ++ ":" ++ k ++ "¶" ++ es ;
    EntryKind h k = h ++ "¶" ++ "Kind" ++ ":" ++ k ;
    EntryOp h s = h ++ "¶" ++ "Kind" ++ ":" ++ "Operation" ++ "¶" ++ s ;
    H3 n = "###" ++ n ;
    H4 n = "####" ++ n ;
    KType = "Type" ;
    KField = "Field" ;
    KMember = "Member" ;
    KParameter = "Parameter" ;
    EFieldOf n = "Field" ++ "of" ++ ":" ++ n ;
    EMemberOf n = "Member" ++ "of" ++ ":" ++ n ;
    ERole r = "Role" ++ ":" ++ r ;
    ROutcome = "Outcome" ;
    RRejection = "Rejection" ;
    RScope = "Scope" ;
    EProj w = "Projection" ++ ":" ++ w ;
    SxOf w = w ;
    BaseSx a b = a ++ "_" ++ b ;
    ConsSx a as = a ++ "_" ++ as ;
    EProjSn ws = "Projection" ++ ":" ++ ws ;
    BaseELn e = e ;
    ConsELn e es = e ++ "¶" ++ es ;
    SwOf w = w ;
    BaseSw w = w ;
    ConsSw w ws = w ++ "_" ++ ws ;
    MkSnake ws = ws ;
    BaseSnake s = s ;
    ConsSnake s ss = s ++ "," ++ ss ;
    SigOf c a r = c ++ "¶" ++ a ++ "¶" ++ r ;
    SigNoRefuses c a = c ++ "¶" ++ a ;
    SigCall s ss = s ++ "(" ++ ss ++ ")" ;
    SigCall0 s = s ++ "(" ++ ")" ;
    MkSnakeOpt ws = "optional" ++ ws ;
    SigAnswers as = "answers" ++ as ;
    ArmMem m = m ;
    ArmFld r f = bareOnly f (variants { f.sn ; f.sg }) ;           -- list_id, and the older spelling: list id
    ArmCall m r fl = m ++ "(" ++ fl ++ ")" ;
    ArmSet m v = m ++ "(" ++ v ++ ")" ;
    ArmRec r s = s ;
    ArmRecCall r s fl = s ++ "(" ++ fl ++ ")" ;
    ArmEveryRec r s = "every" ++ s ;
    ArmEveryFld r f = bareOnly f ("every" ++ variants { f.sn ; f.sg }) ;
    ArmEveryCall r s fl = "every" ++ s ++ "(" ++ fl ++ ")" ;
    ArmCite c = c ;
    ArmCiteCall m cs = m ++ "(" ++ cs ++ ")" ;
    ArmTrm t = t ;
    BaseCit c = c ;
    ConsCit c cs = c ++ "," ++ cs ;
    FlOf r f = variants { f.sn ; f.sg } ;             -- user_name, and the older spelling: user name
    BaseFlE r a = a ;
    ConsFlE r a as = a ++ "," ++ as ;
    BaseArm a = a ;
    ConsArm a as = a ++ "|" ++ as ;
    SigRefuses rs = "refuses" ++ rs ;
    RfOf w = w ;
    BaseRf r = r ;
    ConsRf r rs = r ++ "|" ++ rs ;
    LNeed k cs = "Term" ++ "need" ++ k ++ ":" ++ cs ;
    LOffer k cs = "Term" ++ "offer" ++ k ++ ":" ++ cs ;
    ClKey ns = "key" ++ ns ;
    ClPairs ns = "pairs" ++ ns ;
    ClCarried ns = "carried" ++ "by" ++ ns ;
    ClEnds ns = "ends" ++ ns ;
    ClCalls ns = "calls" ++ ns ;
    BaseCl c = c ;
    ConsCl c cs = c ++ ";" ++ cs ;
    LActors as = "Term" ++ "actors" ++ ":" ++ as ;
    ActrOf n = n ;
    ActrAlso n m = n ++ "(" ++ "also" ++ ":" ++ m ++ ")" ;
    ActrAlsoMany n m ms = n ++ "(" ++ "also" ++ ":" ++ m ++ "," ++ ms ++ ")" ;
    BaseActr a = a ;
    ConsActr a as = a ++ ";" ++ as ;
    LRecords n g fs = "Term" ++ "records" ++ ":" ++ n ++ "—" ++ g ++ "CARRYING" ++ fs ;
    LRecordsGloss n g = "Term" ++ "records" ++ ":" ++ n ++ "—" ++ g ;
    RcGloss n g = n ++ "—" ++ g ;
    RcCarry n g fs = n ++ "—" ++ g ++ "CARRYING" ++ fs ;
    BaseRc a b = a ++ ";" ++ b ;
    ConsRc a as = a ++ ";" ++ as ;
    LRecordsMany rs = "Term" ++ "records" ++ ":" ++ rs ;
    FldOf n = n ;
    BaseFldE a b = a ++ "and" ++ b ;
    ConsFldE a as = a ++ "," ++ as ;
    LVerbs ns = "Term" ++ "record" ++ "verbs" ++ ":" ++ ns ;
    LValueSets n rs = "Term" ++ "value" ++ "sets" ++ ":" ++ n ++ variants { "=" ; "—" } ++ rs ;
    LValueSetsNote n rs g = "Term" ++ "value" ++ "sets" ++ ":" ++ n ++ variants { "=" ; "—" } ++ rs ++ ";" ++ g ;
    LBounds n g = "Term" ++ "bounds" ++ ":" ++ n ++ "(" ++ g ++ ")" ;
    LCited ns src = "Term" ++ "cited" ++ ":" ++ ns ++ ":" ++ src ;

    -- ---------------------------------------------------------------- several parts on one line
    FtHolder = "holder" ; FtSpan = "span" ; FtKeep = "keep" ; FtTamper = "tamper" ; FtSubject = "subject" ; FtScope = "scope" ;
    FyTakes = "takes" ; FyCarries = "carries" ;
    FlWrites = "writes" ; FlRecords = "records" ; FlAnswering = "answering" ; FlPlaces = "places" ; FlControls = "controls" ;
    FoOnEnd = "on" ++ "end" ; FoRuns = "runs" ; FoAfter = "after" ;
    FwCase = "case" ; FwRow = "row" ; FwReach = "reach" ; FwStream = "stream" ; FwOrder = "order" ;
    ClTyped f n = f ++ n ;
    ClTypedList f ns = f ++ ns ;
    ClList f ns = f ++ ns ;
    ClOneAction f n = f ++ n ;
    ClWords f n = f ++ n ;
    NaOf n = n ;
    NaSn ss = ss ;
    BaseNa a = a ;
    ConsNa a as = a ++ "," ++ as ;
    ClArms as = "arms" ++ as ;
    ArCall a as = a ++ ":" ++ as ;
    BaseArC c = c ;
    ConsArC c cs = c ++ "/" ++ cs ;
    ClArmsPer cs = "arms" ++ cs ;

    GiWord w = w ; GiComma = "," ; GiSemi = ";" ; GiColon = ":" ; GiDash = "—" ;
    BaseGi g = g ; ConsGi g gs = g ++ gs ;
    GpWord w = w ; GpComma = "," ; GpGroup gs = "(" ++ gs ++ ")" ;
    BaseGp g = g ; ConsGp g gs = g ++ gs ;
    GdWord w = w ; GdComma = "," ; GdDash = "—" ;
    BaseGd g = g ; ConsGd g gs = g ++ gs ;
    MbOne w = w ;
    MbMany w ws = w ++ ws ;
    MbSn ss = ss ;
    BaseMb m = m ;
    ConsMb m ms = m ++ "|" ++ ms ;
    PsOf n ms = n ++ variants { "=" ; "—" } ++ ms ;
    PsNoted n ms gs = n ++ variants { "=" ; "—" } ++ ms ++ "—" ++ gs ;
    PwOf gs = gs ;
    PpS p = p ;
    PpW p = p ;
    QpSemi p = ";" ++ p ;
    QpDot p = "." ++ p ;
    QsSemi p = ";" ++ p ;
    QsDot p = "." ++ p ;
    BaseQp a b = a ++ b ;
    ConsQp a as = a ++ as ;
    LSets2 a b = "Term" ++ "value" ++ "sets" ++ ":" ++ a ++ b ;
    LSetsW2 a b = "Term" ++ "value" ++ "sets" ++ ":" ++ a ++ b ;
    LSetsN a bs = "Term" ++ "value" ++ "sets" ++ ":" ++ a ++ bs ;
    LSetsW1 a = "Term" ++ "value" ++ "sets" ++ ":" ++ a ;
    BdBare n = n ;
    BdNote n gs = n ++ "(" ++ gs ++ ")" ;
    BqSemi b = ";" ++ b ;
    BqComma b = "," ++ b ;
    BaseBq b = b ; ConsBq b bs = b ++ bs ;
    LBounds1 n = "Term" ++ "bounds" ++ ":" ++ n ;
    LBoundsN b bs = "Term" ++ "bounds" ++ ":" ++ b ++ bs ;
    NcOf n = n ;
    NcSn ss = ss ;
    BaseNc n = n ; ConsNc n ns = n ++ "," ++ ns ;
    CiNames ns o = ns ++ ":" ++ o ;
    CiWords gs = gs ;
    BaseCi a b = a ++ "." ++ b ;
    ConsCi a as = a ++ "." ++ as ;
    LCitedMany cs = "Term" ++ "cited" ++ ":" ++ cs ;
    LCitedW1 gs = "Term" ++ "cited" ++ ":" ++ gs ;
    LRecordsNone n = "Term" ++ "records" ++ ":" ++ n ;
    EWirePinned = "Wire" ++ ":" ++ "pinned" ;
    EParamOf n = "Parameter" ++ "of" ++ ":" ++ n ;
    NjOf n = n ;
    BaseNj a b = a ++ "AND" ++ b ;
    ConsNj a as = a ++ "," ++ as ;
    EParamOfMany ns = "Parameter" ++ "of" ++ ":" ++ ns ;
    EMemberOfMany ns = "Member" ++ "of" ++ ":" ++ ns ;

    -- ---------------------------------------------------------------- the rule, in four places
    PRun x = x ;
    PChk x = x ;
    PHst x = x ;
    PHist x = x ;

    RDo a m c e = c ++ a ++ "MUST" ++ e ;

    PLat a l = l.c ++ a ++ "MUST" ++ l.e ;
    LEff m a c u = { c = c ; e = u } ;
    LOnly m a b c = { c = "" ; e = b ++ "ONLY" ++ "IF" ++ c } ;
    BarE m a e = e ;
    BarU m a e = e ;
    BarRec m a r f = "record" ++ variants { "a" ; "an" } ++ f.sg ;
    CnnC m a c = c ;
    CnnU m a c = c ;
    UAnswerArm m a p = "answer" ++ p ;
    UAnswerNoRec m a r = "answer" ++ "no" ++ r ;
    UAnswerEvery m a r = "answer" ++ "EVERY" ++ "matching" ++ r ;
    UAnswerFldEvery m a r f = "answer" ++ "the" ++ f.sg ++ "of" ++ "EVERY" ++ "matching" ++ r ;
    UOrder m a r f = "order" ++ "the" ++ "answer" ++ "by" ++ f.sg ++ rising ;
    UOrderTwo m a r p f k = "order" ++ two p f k ;
    UOrderThen m a r p f g k = "order" ++ "the" ++ "answer" ++ "by" ++ f.sg ++ rising ++ "," ++ "and" ++ two p g k ;
    URecSup m a r f = "record" ++ variants { "a" ; "an" } ++ "supplied" ++ f.sg ;
    URecList m a r xs = case xs.u of { Said => "record" ++ xs.s ; NotSaid => variants {} } ;
    RcF m a r f = { s = f.sg ; u = NotSaid } ;
    RcAs m a r v f = { s = v.l ++ "as" ++ f.sg ; u = Said } ;
    BaseRcE m a r x y = { s = x.s ++ variants { "and" ; "AND" } ++ y.s ; u = orSaid x.u y.u } ;
    ConsRcE m a r x xs = { s = x.s ++ "," ++ xs.s ; u = orSaid x.u xs.u } ;
    URecSameOn m a r o fa q = "record" ++ "the" ++ o ++ "'s" ++ fa ++ "on" ++ "the" ++ q ;
    LCnd m a c e = { c = "IF" ++ c ++ "THEN" ; e = e } ;
    LBoth m a c u = { c = "IF" ++ c ++ "THEN" ; e = u } ;
    ULeave m a r o = "leave" ++ "EVERY" ++ "field" ++ "of" ++ "the" ++ r ++ "other" ++ "than" ++ o ;
    UStand m a r s = "stand" ++ "the" ++ r ++ "in" ++ s ;
    ULeaveStanding m a r s = "leave" ++ "the" ++ r ++ "standing" ++ "in" ++ s ;
    UStamp m a r f = instOnly f (bareOnly f ("stamp" ++ f.sg ++ "from" ++ "the" ++ "injected" ++ "now")) ;
    UTakeAs m a i u = "take" ++ "the" ++ i ++ "as" ++ u.s ;
    UAnswerNone m a r p = "answer" ++ "no" ++ p ;
    UAnswerNoFld m a r f = "answer" ++ "no" ++ f.pl ;
    UNoAnswer m a r = "NOT" ++ "answer" ++ "the" ++ r ;
    UNoAnswerFld m a r f = "NOT" ++ "answer" ++ variants { "a" ; "an" } ++ f.sg ;
    RolNamed r n = n ;
    RolRecorded r n = n ;
    URoleStand m a r o s = "stand" ++ "the" ++ variants { o ; o ++ r } ++ "in" ++ s ;
    URecAsOf m a u r o f = gateInst u f ("record" ++ u.s ++ "as" ++ "the" ++ o ++ "'s" ++ f.sg) ;
    URecOn m a u r o = "record" ++ u.s ++ "on" ++ "the" ++ o ;
    URecNoOn m a r f o = "record" ++ "no" ++ f.sg ++ "on" ++ "the" ++ o ;
    URecDerivedOf m a r f i o = "record" ++ "the" ++ f.sg ++ "derived" ++ "from" ++ "the" ++ i ++ "as" ++ "the" ++ o ++ "'s" ++ f.sg ;
    UAssignOf m a r o f = "assign" ++ "the" ++ variants { o ; o ++ r } ++ variants { "a" ; "an" } ++ "fresh" ++ f.sg ;
    UAnswerOf m a r o f = "answer" ++ "the" ++ o ++ "'s" ++ f.sg ;
    URecNew m a r o u = "record" ++ variants { "a" ; "an" } ++ variants { o ; o ++ r } ++ "carrying" ++ u.s ;
    UNoRetainBeyondOf m a t r o f = "NOT" ++ "retain" ++ t ++ "beyond" ++ "the" ++ o ++ "'s" ++ f.sg ;
    URecOne m a r = "record" ++ "EXACTLY" ++ "ONE" ++ r ++ variants { "per" ++ variants { "successful" ; "admitted" } ++ "call" ; "" } ;
    URecOneWith m a r cs = "record" ++ "EXACTLY" ++ "ONE" ++ r ++ "carrying" ++ cs ;
    CgCall a r i = "the" ++ i ++ "of" ++ "the" ++ "call" ;
    CgSeam a r f = "the" ++ f.sg ++ variants { "the" ++ "seam" ++ "supplies" ; "the" ++ "host" ++ "allocated" ++ variants { [] ; "for" ++ "the" ++ "call" } ; "the" ++ "host" ++ "supplied" ++ variants { [] ; "for" ++ "the" ++ "call" } } ;
    CgCallAs a r i f = "the" ++ i ++ "of" ++ "the" ++ "call" ++ "as" ++ f.sg ;
    BaseCg a r x y = x ++ "AND" ++ y ;
    ConsCg a r x xs = x ++ "," ++ xs ;
    UJournal m a n = "append" ++ "one" ++ n ++ "record" ++ "through" ++ "the" ++ "atom" ++ "'s" ++ "journal" ++ "need" ;
    UJournalEvery m a n = "append" ++ "one" ++ n ++ "record" ++ "through" ++ "the" ++ "atom" ++ "'s" ++ "journal" ++ "need" ++ "for" ++ "EVERY" ++ "admitted" ++ "call" ;
    UTakeOutOne m a r x = "take" ++ "out" ++ "the" ++ r ++ "carrying" ++ x.s ;
    UTakeOutEvery m a r x = "take" ++ "out" ++ "EVERY" ++ r ++ variants { "that" ++ "carries" ; "carrying" } ++ x.s ;
    URecAs m a u r f = gateInst u f ("record" ++ u.s ++ "as" ++ variants { bareOnly f f.sg ; bareOnly f ("the" ++ f.sg) ; owned r f.sg }) ;
    URecDerived m a r f i = "record" ++ "the" ++ f.sg ++ "derived" ++ "from" ++ "the" ++ i ++ "as" ++ variants { bareOnly f f.sg ; bareOnly f ("the" ++ f.sg) ; owned r f.sg } ;
    UGive m a r u = "give" ++ "the" ++ r ++ u.s ;
    URecNone m a r f = bareOnly f ("record" ++ "no" ++ f.sg) ;
    URecCarried m a r f = bareOnly f ("record" ++ variants { "a" ; "an" } ++ f.sg ++ "the" ++ "call" ++ "carries") ;
    URecFlds m a r fa = "record" ++ fa ;
    UGiveCarried m a r f = "give" ++ "the" ++ r ++ "the" ++ f.sg ++ "the" ++ "call" ++ "carries" ;
    UAssignFresh m a r f = bareOnly f ("assign" ++ variants { "a" ; "an" } ++ "fresh" ++ f.sg) ;
    UReplBlank m a r f = "replace" ++ variants { "the" ++ f.sg ; owned r f.sg } ++ "with" ++ "blank" ;
    UReplBlanks m a r ts = "replace" ++ ts ++ "with" ++ "blank" ;
    UNoStamp m a r f = instOnly f (bareOnly f ("NOT" ++ "stamp" ++ f.sg)) ;
    UNoChange m a r f = "NOT" ++ "change" ++ variants { "the" ++ f.sg ; "a" ++ r ++ "'s" ++ f.sg } ;
    UNoChangeOther m a r o = "NOT" ++ "change" ++ "a" ++ "field" ++ "other" ++ "than" ++ o ;
    UNoRecordBeside m a r f = "NOT" ++ "record" ++ "a" ++ "field" ++ "beside" ++ "the" ++ f.sg ;
    URecTerm m a t = "record" ++ "the" ++ t ;
    UNoRecordField m a = "NOT" ++ "record" ++ "a" ++ "field" ;
    UNoRetain m a t = "NOT" ++ "retain" ++ t ;
    UNoRetainBeyond m a t r f = "NOT" ++ "retain" ++ t ++ "beyond" ++ "the" ++ f.sg ;
    ThOf r f = "the" ++ f.sg ;
    BaseThE r a b = a ++ "AND" ++ b ;
    ConsThE r a as = a ++ "," ++ as ;
    OthOne r f = f.sg ;
    OthAnd r fa = fa ;
    OthMany r fa = fa ;
    CNone m a = "" ;
    CIf m a c = "IF" ++ c ++ "THEN" ;
    ERefuse m a r = "answer" ++ r ;
    EAnswer m a p = "answer" ++ p ;
    ESet m a v r f s = case v.k of { Gives => v.s ++ "the" ++ r ++ "the" ++ f.sg ++ s ; Replaces => v.s ++ owned r f.sg ++ "with" ++ s } ;
    ETakeOut m a r = "take" ++ "out" ++ "the" ++ r ;
    ENoWrite m a = "NOT" ++ "write" ;
    VGive = { s = "give" ; k = Gives } ;
    VReplace = { s = "replace" ; k = Replaces } ;
    SHost m a r = "the" ++ "host" ++ "allocated" ++ "for" ++ "the" ++ "call" ;
    SVal m a r v = v.s ;

    BIdentify ac r f = ac ++ "MUST" ++ "identify" ++ variants { "a" ; "an" } ++ r ++ "by" ++ variants { owned r f.sg ; "the" ++ f.sg } ;    -- the record's own field, or the field with no owner said
    BCarry r fa = "EVERY" ++ r ++ "MUST" ++ "carry" ++ fa ;
    BMayCarry r f = "a" ++ r ++ "MAY" ++ "carry" ++ variants { f.sg ; "a" ++ f.sg ; "an" ++ f.sg } ;      -- the field, with the article of the page (`a credential name`, `an expiry instant`) or without (`note`)
    BNoTake a r f ac = bareOnly f (a ++ "MUST" ++ "NOT" ++ "take" ++ "a" ++ f.sg ++ "from" ++ ac) ;

    HAllocate ac r f a = bareOnly f (ac ++ "MUST" ++ "allocate" ++ "the" ++ f.sg ++ "for" ++ a ++ "at" ++ "the" ++ "atom" ++ "'s" ++ "seam") ;
    HNoReuse ac r f = bareOnly f (ac ++ "MUST" ++ "NOT" ++ "reuse" ++ "a" ++ f.sg) ;

    HRule x = case x.says of { FindOnly => variants {} ; _ => x.rule } ;
    HFind ac x = case x.says of { RuleOnly => variants {} ; _ => ac ++ "MUST" ++ "find" ++ x.find } ;
    SNoTwo r f = { rule = "a" ++ f.sg ++ "MUST" ++ "NOT" ++ "name" ++ "two" ++ r ++ "records" ;
                   find = "no" ++ "two" ++ r ++ "records" ++ "sharing" ++ "a" ++ f.sg ++ "across" ++ "the" ++ "committed" ++ "versions" ; says = Both } ;
    SSame r f = { rule = "a" ++ r ++ "'s" ++ f.sg ++ "MUST" ++ "NOT" ++ "change" ++ "between" ++ "two" ++ "versions" ++ "of" ++ "the" ++ r ;
                  find = "every" ++ r ++ "'s" ++ f.sg ++ "the" ++ "same" ++ "in" ++ "every" ++ "version" ++ "of" ++ "the" ++ r ; says = Both } ;
    SNoChange r f = { rule = variants { "an" ++ "action" ; "the" ++ "atom" } ++ "MUST" ++ "NOT" ++ "change" ++ variants { "a" ; "an" } ++ r ++ "'s" ++ f.sg ; find = "" ; says = RuleOnly } ;
    SStays r f = { rule = "a" ++ f.sg ++ "a" ++ "deleted" ++ r ++ "carried" ++ "MUST" ++ "NOT" ++ "name" ++ "a" ++ r ++ "again" ; find = "" ; says = RuleOnly } ;
    SKeep r d f g = { rule = "" ; says = FindOnly ;
                      find = "across" ++ "two" ++ "successive" ++ "versions" ++ "of" ++ "a" ++ r ++ "whose" ++ d.pl ++ "differ" ++ "," ++ "the" ++ f.sg ++ "and" ++ "the" ++ g.sg ++ "unchanged" } ;
    SAfter r = { rule = "" ; says = FindOnly ;
                 find = "no" ++ r ++ "record" ++ "in" ++ "a" ++ "version" ++ "that" ++ "follows" ++ "a" ++ "version" ++ "that" ++ "deleted" ++ "the" ++ r } ;
    SRepeat r f = { rule = "" ; says = FindOnly ;
                    find = "no" ++ "two" ++ "successive" ++ "versions" ++ "of" ++ "a" ++ r ++ "that" ++ "carry" ++ "one" ++ f.sg ++ "," ++ "neither" ++ "of" ++ "which" ++ "deleted" ++ "the" ++ r } ;
    SCarries r fs = { rule = "" ; says = FindOnly ; find = "EVERY" ++ r ++ "carrying" ++ fs } ;

    -- ---------------------------------------------------------------- the references
    Bare = "" ;
    Carried = "" ;
    RBare a i = { s = "the" ++ i ; l = variants { "the" ++ i ; i } } ;
    RCarried a i = { s = "the" ++ i ++ "the" ++ "call" ++ "carries" ; l = "the" ++ i ++ "the" ++ "call" ++ "carries" } ;
    VRef m a x = x ;
    VStored m a r f = let t : Str = variants { owned r f.sg ; ownerless f } in { s = t ; l = t } ;      -- the field with its owner, or an older spelling: the field said with no owner (the task state)
    VBlank m a = { s = "blank" ; l = "blank" } ;
    VBound m a b = { s = "the" ++ b ; l = "the" ++ b } ;
    VLat m a u = { s = u.s ; l = u.l } ;
    UMember m a w = { s = w ; l = w ; i = NotSaid } ;
    UNorm m a i = { s = "the" ++ "normalized" ++ i ; l = "the" ++ "normalized" ++ i ; i = NotSaid } ;
    UOfRole m a r o f = { s = "the" ++ o ++ "'s" ++ f.sg ; l = "the" ++ o ++ "'s" ++ f.sg ; i = NotSaid } ;
    UOfRoleTerm m a r o n = { s = "the" ++ o ++ "'s" ++ n ; l = "the" ++ o ++ "'s" ++ n ; i = NotSaid } ;
    UNow m a = { s = "now" ; l = "now" ; i = Said } ;
    UNamed m a t = { s = "the" ++ t ; l = "the" ++ t ; i = NotSaid } ;
    UWord m a t = { s = t ; l = t ; i = NotSaid } ;
    USupplied m a r f = { s = "a" ++ "supplied" ++ f.sg ; l = "a" ++ "supplied" ++ f.sg ; i = NotSaid } ;

    -- ---------------------------------------------------------------- the condition
    OEq = "EQUALS" ;
    ONeq = "DOES" ++ "NOT" ++ "EQUAL" ;
    OExc = "EXCEEDS" ;
    ONexc = "DOES" ++ "NOT" ++ "EXCEED" ;
    OPre = "PRECEDES" ;
    ONpre = "DOES" ++ "NOT" ++ "PRECEDE" ;
    CmpOf m a x o y = x.l ++ o ++ y.s ;
    CLat m a u = u ;
    UMal m a x = x.l ++ "is" ++ "malformed" ;
    UNmal m a x = x.l ++ "is" ++ "not" ++ "malformed" ;
    UIn m a x n = x.l ++ "IS" ++ "IN" ++ "the" ++ n ;
    UNin m a x n = x.l ++ "IS" ++ "NOT" ++ "IN" ++ "the" ++ n ;
    UAny m a n o y = variants { "a" ; "an" } ++ n ++ o ++ y.s ;
    CCmp m a c = c ;
    CAnd m a c t = c ++ "AND" ++ t ;
    ConjOf m a c = c ;
    BaseConj m a x = x ;
    ConsConj m a x xs = x ++ "AND" ++ xs ;
    COr m a c t = c ++ "OR" ++ t ;
    DisjOf m a c = c ;
    BaseDisj m a x = x ;
    ConsDisj m a x xs = x ++ "OR" ++ xs ;
    UOne m a p = p ;
    UAnd m a p ps = joinOnly p ps "AND" ;
    UOr m a p ps = joinOnly p ps "OR" ;
    PrtAOf m a p = p ;
    PrtOOf m a p = p ;
    BasePrtA m a x = x ;
    ConsPrtA m a x xs = { s = x.s ++ "AND" ++ xs.s ; u = orSaid x.u xs.u } ;
    BasePrtO m a x = x ;
    ConsPrtO m a x xs = { s = x.s ++ "OR" ++ xs.s ; u = orSaid x.u xs.u } ;
    PCmp m a c = { s = c ; u = NotSaid } ;
    PEx m a r x = { s = "a" ++ r ++ "EXISTS" ++ "for" ++ x.s ; u = Said } ;
    PNoEx m a r x = { s = "no" ++ r ++ "EXISTS" ++ "for" ++ x.s ; u = Said } ;
    PU m a p = { s = p ; u = Said } ;
    QnA = variants { "a" ; "an" } ;
    QnNo = "no" ;
    QnAnother = "another" ;
    UIs m a r n = "the" ++ r ++ "is" ++ n ;
    UIsNot m a r n = "the" ++ r ++ "is" ++ "not" ++ n ;
    UCarries m a q r v = q ++ r ++ "carries" ++ v.s ;
    UCarriesF m a q r f = "the" ++ r ++ "carries" ++ q ++ f.sg ;
    UFound m a q n x = q ++ n ++ "EXISTS" ++ "for" ++ x.s ;
    UFoundFor m a q n w = q ++ n ++ "EXISTS" ++ "for" ++ "the" ++ w ;
    UNames m a v q n = v.l ++ "names" ++ q ++ n ;
    UFnRefuses m a n v = "the" ++ n ++ "refuses" ++ v.s ;
    UFnTakes m a n v = "the" ++ n ++ "takes" ++ v.s ;
    UFnAnswers m a n q w = "the" ++ n ++ "answers" ++ q ++ w ;
    UFnSays m a n w = "the" ++ n ++ "answers" ++ w ;
    UNamesB m a v q n = v.l ++ "names" ++ q ++ n ;
    UFilterField m a i o y = "a" ++ i ++ "names" ++ "a" ++ "field" ++ "whose" ++ "value" ++ o ++ y.s ;
    UDbRefuses m a = "the" ++ "database" ++ "refuses" ++ "the" ++ "write" ;
    UActAnswers m a r = a ++ "answers" ++ variants { "a" ; "an" } ++ r ;
    UOmits m a i = "the" ++ "call" ++ "omits" ++ "the" ++ "optional" ++ i ;
    UMatches m a v q r n w = v.l ++ "matches" ++ q ++ r ++ "in" ++ "the" ++ n ++ "of" ++ w.s ;
    CExists m a r x = "a" ++ r ++ "EXISTS" ++ "for" ++ x.s ;
    CNoExists m a r x = "no" ++ r ++ "EXISTS" ++ "for" ++ x.s ;

    -- ---------------------------------------------------------------- a name a Term line defines by a condition
    LDef d = d ;
    DefOne n r c = "Term" ++ n ++ ":" ++ variants { "a" ; "an" } ++ r ++ c ;
    DefAll n r p c = "Term" ++ n ++ ":" ++ "the" ++ p ++ c ;
    DefAllOf n r p f c = "Term" ++ n ++ ":" ++ "the" ++ p ++ "of" ++ "one" ++ f.sg ++ c ;
    DcOne r p = p ;
    DcAnd r ps = ps.a ;
    DcOr r ps = ps.o ;
    BaseDPrt r x y = { a = x ++ "AND" ++ y ; o = x ++ "OR" ++ y } ;
    ConsDPrt r x xs = { a = x ++ "AND" ++ xs.a ; o = x ++ "OR" ++ xs.o } ;
    DpCmp r f o v = "whose" ++ f.sg ++ o ++ v ;
    DpPre r f = instOnly f ("now" ++ "PRECEDES" ++ "its" ++ f.sg) ;
    DpNpre r f = instOnly f ("now" ++ "DOES" ++ "NOT" ++ "PRECEDE" ++ "its" ++ f.sg) ;
    DpIs r n = "that" ++ "is" ++ n ;
    DpIsNot r n = "that" ++ "is" ++ "not" ++ n ;
    DvBlank r = "blank" ;
    DvMem r m = m ;
    DvBnd r b = "the" ++ b ;
    DvFld r f = variants { "its" ++ f.sg ; owned r f.sg } ;

    -- ---------------------------------------------------------------- lists of fields
    FaOf r f = f.sg ;
    BaseFaE r a b = a ++ "and" ++ b ;
    ConsFaE r a as = a ++ "," ++ as ;
    FaaOf r f = f.sg ;
    BaseFaaE r a b = a ++ "AND" ++ b ;
    ConsFaaE r a as = a ++ "," ++ as ;
}
