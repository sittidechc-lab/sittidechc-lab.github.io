;; Auto-generated Load Schedule & Feeder Schedule (Merged Cells) from Sheet: LP1
(vl-load-com)

;; Helper function to build table and apply cell merges
(defun create-acad-table (pt rows cols row_h col_w data_list merge_list col_widths / doc space tbl r c val m)
  (setq doc (vla-get-ActiveDocument (vlax-get-acad-object)))
  (setq space (if (= (getvar 'CVPORT) 1) (vla-get-PaperSpace doc) (vla-get-ModelSpace doc)))
  (setq tbl (vla-AddTable space (vlax-3d-point pt) rows cols row_h col_w))
  (vla-put-RegenerateTableSuppressed tbl :vlax-true)

  ;; 1. Unmerge default title row if any, then populate text & alignment
  (if (vlax-method-applicable-p tbl 'UnmergeCells)
    (vl-catch-all-apply 'vla-UnmergeCells (list tbl 0 0 0 (1- cols)))
  )
  (setq r 0)
  (foreach row_data data_list
    (setq c 0)
    (foreach cell_val row_data
      (if (< c cols)
        (progn
          (vla-SetText tbl r c (if (/= cell_val "") (strcat "{\\fTH Sarabun New|b0|i0|c222|p34;" cell_val "}") ""))
          (vla-SetCellTextHeight tbl r c (* row_h 0.42))
          (vla-SetCellAlignment tbl r c 5) ; 5 = acMiddleCenter
        )
      )
      (setq c (1+ c))
    )
    (setq r (1+ r))
  )

  ;; 2. Adjust custom column widths
  (if col_widths
    (progn
      (setq c 0)
      (foreach w_mult col_widths
        (if (< c cols)
          (vla-SetColumnWidth tbl c (* row_h w_mult))
        )
        (setq c (1+ c))
      )
    )
  )

  ;; 3. Apply Merge Cells (minRow maxRow minCol maxCol)
  (foreach m merge_list
    (vl-catch-all-apply 'vla-MergeCells (list tbl (nth 0 m) (nth 1 m) (nth 2 m) (nth 3 m)))
  )

  (vla-put-RegenerateTableSuppressed tbl :vlax-false)
  tbl
)

;; ========================================================
;; Command 1: LOADSCHEDULE (วางตาราง Panelboard Load Schedule)
;; ========================================================
(defun c:LOADSCHEDULE (/ pt row_h col_w panel_widths)
  (setq pt (getpoint "\nClick insertion point for Panelboard Load Schedules: "))
  (if pt
    (progn
      (setq row_h (getreal "\nEnter row height <8.0>: "))
      (if (not row_h) (setq row_h 8.0))
      (setq col_w (* row_h 3.0))
      ;; สัดส่วนความกว้าง 31 คอลัมน์ (ขยายช่อง DESCRIPTION และ DIAGRAM ให้กว้างขึ้น)
      (setq panel_widths '(2.2 7.5 2.4 2.4 2.4 2.4 2.0 2.0 2.0 2.0 3.0 2.6 2.2 2.2 2.5 2.5 2.5 2.2 2.2 2.6 3.0 2.0 2.0 2.0 2.0 2.4 2.4 2.4 2.4 7.5 2.2))
      ;; --- Panel 1 ---
      (setq data_p '(
        ("PANELBOARD LOAD SCHEDULE" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "")
        ("" "PANEL No : 1" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "SHEET No : 1" "" "" "" "" "")
        ("" "CAPACITY :  24 \U+0E0A\U+0E48\U+0E2D\U+0E07" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "LOCATION : \U+0E0A\U+0E31\U+0E49\U+0E19 1" "" "" "" "" "")
        ("" "CONNECTED TO : MDB" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "MOUNTING : \U+0E15\U+0E34\U+0E14\U+0E1C\U+0E19\U+0E31\U+0E07" "" "" "" "" "")
        ("CKT\\PNo." "DESCRIPTION" "CONNECTED LOAD (VA)" "" "" "ICB" "CIRCUIT BREAKER" "" "" "" "\U+0E2A\U+0E32\U+0E22\U+0E44\U+0E1F" "" "\U+0E17\U+0E48\U+0E2D" "" "DIAGRAM" "" "" "\U+0E17\U+0E48\U+0E2D" "" "\U+0E2A\U+0E32\U+0E22\U+0E44\U+0E1F" "" "CIRCUIT BREAKER" "" "" "" "ICB" "CONNECTED LOAD (VA)" "" "" "DESCRIPTION" "CKT\\PNo.")
        ("" "" "fA" "fB" "fC" "(A)" "AT" "AF" "Ic\\P(kA)" "POLE" "\U+0E02\U+0E19\U+0E32\U+0E14\\P(mm.2)" "\U+0E0A\U+0E19\U+0E34\U+0E14" "\U+0E02\U+0E19\U+0E32\U+0E14\\P(mm.)" "\U+0E0A\U+0E19\U+0E34\U+0E14" "" "" "" "\U+0E0A\U+0E19\U+0E34\U+0E14" "\U+0E02\U+0E19\U+0E32\U+0E14\\P(mm.)" "\U+0E0A\U+0E19\U+0E34\U+0E14" "\U+0E02\U+0E19\U+0E32\U+0E14\\P(mm.2)" "POLE" "Ic\\P(kA)" "AF" "AT" "(A)" "fA" "fB" "fC" "" "")
        ("1" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E1B\U+0E23\U+0E30\U+0E0A\U+0E38\U+0E21 1" "1500" "" "" "8.15" "16" "63" "6" "1" "2x2.5" "IEC 01" "15" "EMT" "" "" "" "EMT" "15" "IEC 01" "2x2.5" "1" "6" "63" "16" "8.15" "1500" "" "" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E08\U+0E31\U+0E14\U+0E40\U+0E25\U+0E35\U+0E49\U+0E22\U+0E071" "2")
        ("3" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E1B\U+0E23\U+0E30\U+0E0A\U+0E38\U+0E21 2" "" "1500" "" "8.15" "16" "63" "6" "1" "2x2.5" "IEC 01" "15" "EMT" "" "" "" "EMT" "15" "IEC 01" "2x2.5" "1" "6" "63" "16" "8.15" "" "1500" "" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E08\U+0E31\U+0E14\U+0E40\U+0E25\U+0E35\U+0E49\U+0E22\U+0E072" "4")
        ("5" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E1B\U+0E23\U+0E30\U+0E0A\U+0E38\U+0E21 3" "" "" "1500" "8.15" "16" "63" "6" "1" "2x2.5" "IEC 01" "15" "EMT" "" "" "" "EMT" "15" "IEC 01" "2x2.5" "1" "6" "63" "16" "8.15" "" "" "1500" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E08\U+0E31\U+0E14\U+0E40\U+0E25\U+0E35\U+0E49\U+0E22\U+0E073" "6")
        ("7" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E2D\U+0E32\U+0E2B\U+0E32\U+0E231" "1500" "" "" "8.15" "16" "63" "6" "1" "2x2.5" "IEC 01" "15" "EMT" "" "" "" "EMT" "15" "IEC 01" "2x4,G-2.5" "1" "6" "63" "20" "5.87" "1080" "" "" "\U+0E40\U+0E15\U+0E49\U+0E32\U+0E23\U+0E31\U+0E1A\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E1B\U+0E23\U+0E30\U+0E0A\U+0E38\U+0E211" "8")
        ("9" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E2D\U+0E32\U+0E2B\U+0E32\U+0E232" "" "1500" "" "8.15" "16" "63" "6" "1" "2x2.5" "IEC 01" "15" "EMT" "" "" "" "EMT" "15" "IEC 01" "2x4,G-2.5" "1" "6" "63" "20" "5.87" "" "1080" "" "\U+0E40\U+0E15\U+0E49\U+0E32\U+0E23\U+0E31\U+0E1A\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E1B\U+0E23\U+0E30\U+0E0A\U+0E38\U+0E212" "10")
        ("11" "\U+0E41\U+0E2A\U+0E07\U+0E2A\U+0E27\U+0E48\U+0E32\U+0E07\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E2D\U+0E32\U+0E2B\U+0E32\U+0E233" "" "" "1500" "8.15" "16" "63" "6" "1" "2x2.5" "IEC 01" "15" "EMT" "" "" "" "EMT" "15" "IEC 01" "2x4,G-2.5" "1" "6" "63" "20" "5.87" "" "" "1080" "\U+0E40\U+0E15\U+0E49\U+0E32\U+0E23\U+0E31\U+0E1A\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E1B\U+0E23\U+0E30\U+0E0A\U+0E38\U+0E213" "12")
        ("13" "\U+0E40\U+0E15\U+0E49\U+0E32\U+0E23\U+0E31\U+0E1A\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E08\U+0E31\U+0E14\U+0E40\U+0E25\U+0E35\U+0E49\U+0E22\U+0E071" "1080" "" "" "5.87" "16" "63" "6" "1" "2x4,G-2.5" "IEC 01" "15" "EMT" "" "" "" "" "" "" "" "1" "6" "63" "20" "5.43" "1000" "" "" "SPARE" "14")
        ("15" "\U+0E40\U+0E15\U+0E49\U+0E32\U+0E23\U+0E31\U+0E1A\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E08\U+0E31\U+0E14\U+0E40\U+0E25\U+0E35\U+0E49\U+0E22\U+0E072" "" "1080" "" "5.87" "16" "63" "6" "1" "2x4,G-2.5" "IEC 01" "15" "EMT" "" "" "" "" "" "" "" "1" "6" "63" "20" "5.43" "" "1000" "" "SPARE" "16")
        ("17" "\U+0E40\U+0E15\U+0E49\U+0E32\U+0E23\U+0E31\U+0E1A\U+0E2B\U+0E49\U+0E2D\U+0E07\U+0E08\U+0E31\U+0E14\U+0E40\U+0E25\U+0E35\U+0E49\U+0E22\U+0E073" "" "" "1080" "5.87" "16" "63" "6" "1" "2x4,G-2.5" "IEC 01" "15" "EMT" "" "" "" "" "" "" "" "1" "6" "63" "20" "5.43" "" "" "1000" "SPARE" "18")
        ("19" "space" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "space" "20")
        ("21" "space" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "space" "22")
        ("23" "space" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "space" "24")
        ("CONNECTED LOAD (VA)" "" "fA" "fB" "fC" "TOTAL CONNECTED LOAD (VA)" "" "" "" "" "" "" "" "" "fA" "fB" "fC" "" "" "" "" "" "" "" "" "" "fA" "fB" "fC" "CONNECTED LOAD (VA)" "")
        ("" "" "4080" "4080" "4080" "" "" "" "" "" "" "" "" "" "7660" "7660" "7660" "MAIN BREAKER : 50 AT /100 AF , Ic \U+2265  15 kA" "" "" "" "" "" "" "" "" "3580" "3580" "3580" "" "")
        ("" "" "12240" "" "" "TOTAL LOAD 3 PHASE  (VA)" "" "" "" "" "" "" "" "" "22980" "" "" "\U+0E43\U+0E0A\U+0E49\U+0E2A\U+0E32\U+0E22\U+0E02\U+0E19\U+0E32\U+0E14  4x16 mm.2 (59A), G - 6 mm.2" "" "" "" "" "" "" "" "" "10740" "" "" "" "")
        ("(kVA)" "" "12.24" "" "" "(kVA)" "" "" "" "" "" "" "" "" "22.98" "" "" "\U+0E17\U+0E48\U+0E2D IMC \U+00D8 32 mm. (1 1/4\")" "" "" "" "" "" "" "" "" "10.74" "" "" "(kVA)" "")
        ("" "" "" "" "" "****\U+0E2B\U+0E32\U+0E01\U+0E23\U+0E30\U+0E41\U+0E2A\U+0E42\U+0E2B\U+0E25\U+0E14\U+0E17\U+0E31\U+0E49\U+0E07\U+0E21\U+0E14 =" "" "" "" "" "" "" "" "" "41.46" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "" "")
      ))
      (setq merges_p '(
        (0 0 0 30)
        (1 1 1 13)
        (1 1 25 30)
        (2 2 1 13)
        (2 2 25 30)
        (3 3 1 13)
        (3 3 25 30)
        (4 5 0 0)
        (4 5 1 1)
        (4 4 2 4)
        (4 4 6 9)
        (4 4 10 11)
        (4 4 12 13)
        (4 5 14 16)
        (4 4 17 18)
        (4 4 19 20)
        (4 4 21 24)
        (4 4 26 28)
        (4 5 29 29)
        (4 5 30 30)
        (6 17 14 16)
        (18 18 0 1)
        (18 18 5 13)
        (18 18 29 30)
        (19 19 0 1)
        (19 19 5 13)
        (19 19 17 25)
        (20 20 0 1)
        (20 20 2 4)
        (20 20 5 13)
        (20 20 14 16)
        (20 20 17 25)
        (20 20 26 28)
        (21 21 0 1)
        (21 21 2 4)
        (21 21 5 13)
        (21 21 14 16)
        (21 21 17 25)
        (21 21 26 28)
        (21 21 29 30)
        (22 22 5 13)
        (22 22 14 16)
      ))
      (create-acad-table pt 23 31 row_h col_w data_p merges_p panel_widths)
      (setq pt (list (car pt) (- (cadr pt) (* row_h 28)) 0.0))
      (princ "\nSuccess! All Panelboard Load Schedules (with Merged Cells) created.")
    )
  )
  (princ)
)

;; ========================================================
;; Command 2: FEEDERSCHEDULE (วางตาราง Feeder Schedule)
;; ========================================================
(defun c:FEEDERSCHEDULE (/ pt row_h col_w data_f merges_f feeder_widths)
  (setq pt (getpoint "\nClick insertion point for Feeder Schedule: "))
  (if pt
    (progn
      (setq row_h (getreal "\nEnter row height <8.0>: "))
      (if (not row_h) (setq row_h 8.0))
      (setq col_w (* row_h 3.5))
      ;; สัดส่วนความกว้าง 13 คอลัมน์ของ Feeder Schedule
      (setq feeder_widths '(2.5 2.5 2.5 2.4 2.4 2.4 2.6 4.2 3.8 2.8 3.6 2.5 5.5))
      (setq data_f '(
      ))
      (setq merges_f '(
      ))
      (create-acad-table pt 0 13 row_h col_w data_f merges_f feeder_widths)
      (princ "\nSuccess! Feeder Schedule (with Merged Cells) created.")
    )
  )
  (princ)
)

(princ "\nLoaded LoadSchedule.lsp! Type LOADSCHEDULE or FEEDERSCHEDULE to start.")
(princ)