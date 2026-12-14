;;; Tests for disc09.scm
;;; The second operand of expect is not evaluated. Write the expected
;;; value as a Scheme datum, without an extra quote.
;;;
;;; Run from this directory:
;;;   python3 run_tests.py 1
;;;   python3 run_tests.py 2
;;;   python3 run_tests.py 3
;;;   python3 run_tests.py 4
;;;   python3 run_tests.py 5

;;; Q1
(expect (fit 10 2) #t)   ; 1*1 + 3*3
(expect (fit 9 1) #t)    ; 3*3
(expect (fit 9 2) #f)
(expect (fit 9 3) #f)    ; 1+4+4 repeats 2*2
(expect (fit 25 1) #t)   ; 5*5
(expect (fit 25 2) #t)   ; 3*3 + 4*4
(expect (fit 0 0) #t)
(expect (fit 0 1) #f)
(expect (fit 1 1) #t)
(expect (fit 2 1) #f)
(expect (fit 2 2) #f)    ; 1*1 + 1*1 repeats
(expect (fit 5 2) #t)    ; 1*1 + 2*2
(expect (fit 13 2) #t)   ; 2*2 + 3*3
(expect (fit 14 2) #f)
(expect (fit 30 3) #t)   ; 1*1 + 2*2 + 5*5
(expect (fit 30 4) #t)   ; 1*1 + 2*2 + 3*3 + 4*4
(expect (fit 50 2) #t)   ; 1*1 + 7*7
(expect (fit 50 3) #t)   ; 3*3 + 4*4 + 5*5

;;; Q2
(expect with-list ((a b) c d (e)))
(expect with-quote ((a b) c d (e)))
(expect with-cons ((a b) c d (e)))
(expect (equal? with-list with-quote) #t)
(expect (equal? with-list with-cons) #t)
(expect (length with-list) 4)
(expect (car with-list) (a b))
(expect (car (cdr with-list)) c)
(expect (car (cdr (cdr with-list))) d)
(expect (car (cdr (cdr (cdr with-list)))) (e))

;;; Q3
(expect (remove '(3 4 3 4 4 3) 3) (4 4 4))
(expect (remove '(3 4 3 4 4 3) 4) (3 3 3))
(expect (remove '() 3) ())
(expect (remove '(1 1 1) 1) ())
(expect (remove '(1 2 3) 4) (1 2 3))
(expect (remove '(5) 5) ())

;;; Q4
(expect (pair-up '(3 4 5 6 7 8)) ((3 4) (5 6) (7 8)))
(expect (pair-up '(3 4 5 6 7 8 9)) ((3 4) (5 6) (7 8 9)))
(expect (pair-up '(2 3 4)) ((2 3 4)))
(expect (pair-up '(1 2)) ((1 2)))
(expect (pair-up '(1)) ((1)))
(expect (pair-up '()) (()))
(expect (pair-up '(1 2 3 4)) ((1 2) (3 4)))
(expect (pair-up '(1 2 3 4 5)) ((1 2) (3 4 5)))

;;; Q5
(expect (up 314152667899) (3 (1 4 (1 5 (2 6 (6 7 8 9 (9)))))))
(expect (up 5) (5))
(expect (up 12) (1 2))
(expect (up 21) (2 (1)))
(expect (up 11) (1 (1)))
(expect (up 123) (1 2 3))
(expect (up 321) (3 (2 (1))))
(expect (up 10) (1 (0)))
(expect (up 101) (1 (0 1)))
