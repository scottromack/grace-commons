(* Generated from library/atoms/event-log.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Record Event : Type := Build_Event {
event_stream : string ;
event_sequenceNumber : Z ;
event_recordedAt : string ;
event_data : string ;
event_eventId : string ;
}.

Record EventLogStream : Type := Build_EventLogStream {
eventLogStream_stream : string ;
eventLogStream_nextSequenceNumber : Z ;
}.

