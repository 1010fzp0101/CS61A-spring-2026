;;; Discussion 10: Interpreters
;;; https://lr2933.github.io/cs61a-spring-2026/disc/disc10/index.html
;;;
;;; Scheme questions are Slice It! and Reverse.
;;; Run from this directory:
;;;   python3 run_tests.py 4
;;;   python3 run_tests.py 5

;;; Q4: Slice It!
;;; get-slicer takes integers a and b and returns an a-b slicing function.
;;; That function takes a list and returns a new list of the values from
;;; index a (inclusive) to index b (exclusive).
;;; Behave like Python slicing with step 1 and no negative indices.
;;; Indices start at zero. The skeleton is only a suggestion.
(define (get-slicer a b)
  (define (slicer lst)
    (define (slicer-helper c i j)
      (cond
        ((or (null? c) (= j 0)) nil)
        ((= i 0) (append (list (car c)) (slicer-helper (cdr c) i (- j 1))))
        (else (slicer-helper (cdr c) (- i 1) (- j 1)))))
    (slicer-helper lst a b))
  slicer)

;;; Q5: Reverse
;;; Return a list of the elements of lst in reverse order.
;;; The built-in append procedure may be useful.
(define (reverse lst)
  'YOUR-CODE-HERE
  (if (null? lst)
      nil
      (append (reverse (cdr lst)) (list (car lst)))))
