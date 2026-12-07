(* Runs every test qc_suite lists: its name, then what QuickChick prints (a counterexample's generated values come
   first), then its result and its time. QC_ONLY=<name>,<name>... runs those alone. *)
let str l = String.of_seq (List.to_seq l)
let only = try Some (String.split_on_char ',' (Sys.getenv "QC_ONLY")) with Not_found -> None
let () =
  Printf.printf "host laws on the pool: %s\n%!" (if Qc_task.qc_laws then "hold" else "BROKEN");
  List.iter (fun (name, c) ->
    let name = str name in
    if (match only with None -> true | Some l -> List.mem name l) then begin
      Printf.printf "== %s\n%!" name;
      let t0 = Unix.gettimeofday () in
      let r = str (Qc_task.qc_run_one c) in
      let dt = Unix.gettimeofday () -. t0 in
      Printf.printf "%s\n-- %s %.3fs\n%!" (String.trim r) name dt
    end) Qc_task.qc_suite
