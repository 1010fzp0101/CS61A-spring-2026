;;; Tests for disc10.scm
;;; The second operand of expect is not evaluated. Write the expected
;;; value as a Scheme datum, without an extra quote.
;;;
;;; Run from this directory:
;;;   python3 run_tests.py 4
;;;   python3 run_tests.py 5

;;; Q4
(define a '(0 1 2 3 4 5 6))
(define one-two-three (get-slicer 1 4))
(define one-end (get-slicer 1 10))
(define zero (get-slicer 0 1))
(define empty (get-slicer 4 4))

(expect (one-two-three a) (1 2 3))
(expect (one-end a) (1 2 3 4 5 6))
(expect (zero a) (0))
(expect (empty a) ())
(expect ((get-slicer 0 0) a) ())
(expect ((get-slicer 0 7) a) (0 1 2 3 4 5 6))
(expect ((get-slicer 2 2) a) ())
(expect ((get-slicer 5 6) a) (5))
(expect ((get-slicer 6 7) a) (6))
(expect ((get-slicer 7 8) a) ())
(expect ((get-slicer 3 1) a) ())
(expect ((get-slicer 0 3) '(9)) (9))
(expect ((get-slicer 1 2) '(8 9)) (9))
(expect ((get-slicer 0 1) '()) ())
(define take-middle (get-slicer 1 3))
(expect (take-middle '(a b c d)) (b c))
(expect (take-middle '(1 2 3)) (2 3))

;;; Q5
(expect (reverse '(1 2 3 4)) (4 3 2 1))
(expect (reverse '()) ())
(expect (reverse '(1)) (1))
(expect (reverse '(1 2)) (2 1))
(expect (reverse '(5 5 5)) (5 5 5))
(expect (reverse '((1 2) 3)) (3 (1 2)))
