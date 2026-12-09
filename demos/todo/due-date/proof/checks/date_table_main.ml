(* The generated date validator against the reference table date_table.py prints (date-table.sh runs it; unit `proof:
   generated checks for Due Date`). Each line of the table is a year, a month, and the first and last day of that month
   the date range holds (0 and -1 where it holds none); every day from -1 to 33 of each is asked of the validator, and
   each answer that differs from the table's is printed. *)
open Due_date_dates

let z_of_int = Big_int_Z.big_int_of_int   (* a whole number as ExtrOcamlZBigInt extracts one *)

let () =
  let checked = ref 0 and held = ref 0 and wrong = ref 0 and months = ref 0 in
  (try
     while true do
       let line = input_line stdin in
       Scanf.sscanf line "%d %d %d %d" (fun y m lo hi ->
           incr months;
           for d = -1 to 33 do
             let want = lo <= d && d <= hi in
             let got = inDateRange { calendarDate_year = z_of_int y; calendarDate_month = z_of_int m; calendarDate_day = z_of_int d } in
             incr checked;
             if got then incr held;
             if got <> want then begin
               incr wrong;
               if !wrong <= 20 then Printf.printf "differs: %04d-%02d-%02d: the validator %s, the table %s\n" y m d
                   (if got then "holds it" else "refuses it") (if want then "holds it" else "refuses it")
             end
           done)
     done
   with End_of_file -> ());
  Printf.printf "date-table: %d months, %d dates asked, %d held by the validator, %d differ from the table\n"
    !months !checked !held !wrong;
  exit (if !wrong = 0 then 0 else 1)
