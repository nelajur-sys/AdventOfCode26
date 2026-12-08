let file = "day 1/input.txt"

let lines file =
  let contents = In_channel.with_open_bin file In_channel.input_all in
  String.split_on_char '\n' contents

let delo = lines file

let spomin = Hashtbl.create 0
let rec stej seznam = match seznam with
  | [] -> spomin
  | x::xs -> match Hashtbl.find_opt spomin (int_of_string (String.trim x)) with
    | Some y -> Hashtbl.replace spomin (int_of_string (String.trim x)) (y + 1);
      stej xs
    | None -> Hashtbl.add spomin (int_of_string (String.trim x)) 1;
      stej xs
  
let tabela = stej delo

let iskanje tab = 
  let prvi = [|0; 0|] in
  let drugi = [|0; 0|] in
  let tretji = [|0; 0|] in 

  Hashtbl.iter (fun k v -> if v > prvi.(1) then (drugi.(0) <- prvi.(0); drugi.(1) <- prvi.(1); tretji.(0) <- drugi.(0); tretji.(1) <- drugi.(1); prvi.(0) <- k; prvi.(1) <- v) else if v > drugi.(1) then (tretji.(0) <- drugi.(0); tretji.(1) <- drugi.(1); drugi.(0) <- k; drugi.(1) <- v) else if v > tretji.(1) then (tretji.(0) <- k; tretji.(1) <- v)) tab;
  [prvi.(0); drugi.(0); tretji.(0)]

let vrednosti = iskanje tabela

let iskanje_najmanjsi tab =
  let zadnji = ref None in
  let predzadnji = ref None in
  let predpredzadnji = ref None in 

  Hashtbl.iter (fun k v -> if !zadnji = None then zadnji := Some [|k; v|] else if ((Option.get !zadnji).(1) > v) then (predpredzadnji := !predzadnji; predzadnji := !zadnji; zadnji := Some [|k; v|]) else if !predzadnji = None then (predzadnji := Some [|k; v|]) else if ((Option.get !predzadnji).(1) > v) then (predpredzadnji := !predzadnji; predzadnji := Some[|k; v|]) else if !predpredzadnji = None then predpredzadnji := Some[|k; v|] else if ((Option.get !predpredzadnji).(1) > v) then (predpredzadnji := Some[|k; v|])) tab;
    
    
  [(Option.get !zadnji).(0); (Option.get !predzadnji).(0); (Option.get !predpredzadnji).(0)]  

let rec zmnozi sez acc = match sez with
  | [] -> acc
  | x::xs -> zmnozi xs (x * acc)

let odg = zmnozi vrednosti 1

(* ODGOVOR 1
let () =
  print_int odg
*)

let () =
  print_int (zmnozi (iskanje_najmanjsi tabela) 1)