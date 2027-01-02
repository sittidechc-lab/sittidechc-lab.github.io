(defun c:PLACEREC (/ ent obj blkName sx sy sz basePt dirPt rawAng baseSideAng
                     p1 p2 minX maxX minY maxY w h perim qty step dist pts i d
                     pt wallBackAng rotDeg blkEnt blkObj bMin bMax midPt
                     curPt nxtPt arcMid dx dy len nx ny sag
                     hrEnd hrAng arrowSize pA1 pA2 txtPt txtH oldOsmode)
  (vl-load-com)

  ;; 1. เลือกต้นแบบ Block เต้ารับ
  (setq ent (car (entsel "\n1. Select Receptacle Block: ")))
  (if (null ent)
    (progn (princ "\nNo object selected.") (exit))
  )
  (setq obj (vlax-ename->vla-object ent))
  (if (/= (vla-get-ObjectName obj) "AcDbBlockReference")
    (progn (princ "\nSelected object is not a Block.") (exit))
  )
  ;; ดึงชื่อและสเกลของต้นแบบมาใช้จริง
  (setq blkName (vla-get-EffectiveName obj)
        sx      (vla-get-XEffectiveScaleFactor obj)
        sy      (vla-get-YEffectiveScaleFactor obj)
        sz      (vla-get-ZEffectiveScaleFactor obj)
  )

  ;; 1.5 คลิกบอกทิศทางขั้ว 2 เส้นสั้นบน Block ต้นแบบ (ปิด OSNAP ชั่วคราว)
  (setq oldOsmode (getvar "OSMODE"))
  (setvar "OSMODE" 0)
  (setq basePt (getpoint "\n   Click center of the selected block: "))
  (if (null basePt) (progn (setvar "OSMODE" oldOsmode) (exit)))
  (setq dirPt (getpoint basePt "\n   Click beyond the 2 short prongs (wall side): "))
  (setvar "OSMODE" oldOsmode)
  (if (null dirPt) (exit))

  ;; คำนวณทิศทางปัจจุบันของขั้ว 2 เส้นสั้น (เป็นองศา 0, 90, 180, 270)
  (setq rawAng (* (angle basePt dirPt) (/ 180.0 pi)))
  (setq baseSideAng (* (rem (fix (/ (+ rawAng 45.0) 90.0)) 4) 90.0))

  ;; 2. คลิกมุมห้อง 2 จุดทแยงกัน
  (setq p1 (getpoint "\n2. Pick first inner corner of the room: "))
  (if (null p1) (exit))
  (setq p2 (getcorner p1 "\n   Pick opposite inner corner of the room: "))
  (if (null p2) (exit))

  ;; คำนวณขอบเขตผนังด้านใน
  (setq minX (min (car p1) (car p2))
        maxX (max (car p1) (car p2))
        minY (min (cadr p1) (cadr p2))
        maxY (max (cadr p1) (cadr p2))
        w    (- maxX minX)
        h    (- maxY minY)
        perim (* 2.0 (+ w h))
  )

  ;; 3. กรอกจำนวนเต้ารับ
  (initget 7)
  (setq qty (getint "\n3. Enter number of receptacles: "))

  ;; โหลดชนิดเส้นประ HIDDEN
  (if (null (tblsearch "LTYPE" "HIDDEN"))
    (command "._-LINETYPE" "_Load" "HIDDEN" "acad.lin" "")
  )

  ;; คำนวณตำแหน่งและหมุน Block รอบผนังทั้ง 4 ด้าน (S -> E -> N -> W)
  (setq step (/ perim (float qty))
        dist (/ step 2.0)
        pts  '()
        i    0
  )

  (while (< i qty)
    (setq d (rem dist perim))
    (cond
      ;; ผนังทิศใต้ (S / ล่าง): ขั้วชี้ลงล่าง (270 องศา)
      ((<= d w)
       (setq pt          (list (+ minX d) minY 0.0)
             wallBackAng 270.0)
      )
      ;; ผนังทิศตะวันออก (E / ขวา): ขั้วชี้ไปขวา (0 องศา)
      ((<= d (+ w h))
       (setq pt          (list maxX (+ minY (- d w)) 0.0)
             wallBackAng 0.0)
      )
      ;; ผนังทิศเหนือ (N / บน): ขั้วชี้ขึ้นบน (90 องศา)
      ((<= d (+ (* 2.0 w) h))
       (setq pt          (list (- maxX (- d (+ w h))) maxY 0.0)
             wallBackAng 90.0)
      )
      ;; ผนังทิศตะวันตก (W / ซ้าย): ขั้วชี้ไปซ้าย (180 องศา)
      (t
       (setq pt          (list minX (- maxY (- d (+ (* 2.0 w) h))) 0.0)
             wallBackAng 180.0)
      )
    )

    ;; วาง Block โดยก๊อปปี้ตัวต้นแบบมาวางตรงๆ (รักษารูปทรงและสเกลเดิม 100%)
    (command "._COPY" ent "" "_non" basePt "_non" pt)
    (setq blkEnt (entlast)
          blkObj (vlax-ename->vla-object blkEnt)
    )

    ;; คำนวณมุมที่ต้องหมุนเพิ่ม (องศา) แล้วใช้คำสั่ง ._ROTATE หมุนรอบจุดวาง
    (setq rotDeg (- wallBackAng baseSideAng))
    (if (/= (rem rotDeg 360.0) 0.0)
      (command "._ROTATE" blkEnt "" "_non" pt rotDeg)
    )

    ;; วัดขอบเขตจริงหลังหมุนเสร็จ เพื่อดันให้ปลายขั้ว 2 เส้นสั้นแตะผนังด้านในพอดี
    (vla-GetBoundingBox blkObj 'bMin 'bMax)
    (setq bMin (vlax-safearray->list bMin)
          bMax (vlax-safearray->list bMax)
    )
    (cond
      ((<= d w)
       (command "._MOVE" blkEnt "" "_non" '(0 0 0) "_non" (list 0.0 (- minY (cadr bMin)) 0.0))
      )
      ((<= d (+ w h))
       (command "._MOVE" blkEnt "" "_non" '(0 0 0) "_non" (list (- maxX (car bMax)) 0.0 0.0))
      )
      ((<= d (+ (* 2.0 w) h))
       (command "._MOVE" blkEnt "" "_non" '(0 0 0) "_non" (list 0.0 (- maxY (cadr bMax)) 0.0))
      )
      (t
       (command "._MOVE" blkEnt "" "_non" '(0 0 0) "_non" (list (- minX (car bMin)) 0.0 0.0))
      )
    )

    ;; เก็บจุดกึ่งกลางจริงของ Block หลังย้ายเสร็จเพื่อลากเส้นประ
    (vla-GetBoundingBox blkObj 'bMin 'bMax)
    (setq bMin  (vlax-safearray->list bMin)
          bMax  (vlax-safearray->list bMax)
          midPt (list (/ (+ (car bMin) (car bMax)) 2.0)
                      (/ (+ (cadr bMin) (cadr bMax)) 2.0)
                      0.0)
          pts   (append pts (list midPt))
    )

    (setq dist (+ dist step)
          i    (1+ i))
  )

  ;; 4. วาดเส้นโค้งประ (Arc) เชื่อมระหว่างเต้ารับแต่ละตัว
  (setq i 0)
  (while (< i (1- (length pts)))
    (setq curPt (nth i pts)
          nxtPt (nth (1+ i) pts)
          dx    (- (car nxtPt) (car curPt))
          dy    (- (cadr nxtPt) (cadr curPt))
          len   (distance curPt nxtPt)
    )
    (if (> len 0.001)
      (progn
        (setq nx (/ (- dy) len)
              ny (/ dx len)
              sag (* len 0.12)
              arcMid (list (+ (/ (+ (car curPt) (car nxtPt)) 2.0) (* nx sag))
                           (+ (/ (+ (cadr curPt) (cadr nxtPt)) 2.0) (* ny sag))
                           0.0)
        )
        (command "._ARC" "_non" curPt "_non" arcMid "_non" nxtPt)
        (entmod (append (entget (entlast)) '((6 . "HIDDEN"))))
      )
    )
    (setq i (1+ i))
  )

  ;; 5. คลิกกำหนดปลายลูกศร Home Run จากเต้ารับตัวสุดท้าย
  (setq curPt (last pts))
  (initget 1)
  (setq hrEnd (getpoint curPt "\n4. Click Home Run arrow tip (pointing to Panel): "))

  ;; วาดเส้นประ Home Run
  (entmake (list '(0 . "LINE")
                 '(6 . "HIDDEN")
                 (cons 10 curPt)
                 (cons 11 hrEnd)))

  ;; วาดหัวลูกศรทึบ (SOLID) ที่ปลายเส้น Home Run
  (setq hrAng     (angle curPt hrEnd)
        arrowSize (* (min w h) 0.045)
        pA1       (polar hrEnd (+ hrAng (* 160.0 (/ pi 180.0))) arrowSize)
        pA2       (polar hrEnd (- hrAng (* 160.0 (/ pi 180.0))) arrowSize)
  )
  (entmake (list '(0 . "SOLID")
                 (cons 10 hrEnd)
                 (cons 11 pA1)
                 (cons 12 pA2)
                 (cons 13 hrEnd)))

  ;; วางข้อความ LP.../... ข้างหัวลูกศร
  (setq txtH  (* (min w h) 0.04)
        txtPt (polar hrEnd hrAng (* arrowSize 0.5))
  )
  (entmake (list '(0 . "TEXT")
                 (cons 10 txtPt)
                 (cons 40 txtH)
                 '(1 . "LP.../...")
                 '(50 . 0.0)))

  (princ (strcat "\nSuccess: Placed " (itoa qty) " receptacles rotated & aligned to walls!"))
  (princ)
)
