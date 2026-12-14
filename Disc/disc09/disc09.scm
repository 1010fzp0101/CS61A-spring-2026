;;; Discussion 9: Scheme, Scheme Lists
;;; https://lr2933.github.io/cs61a-spring-2026/disc/disc09/index.html

;;; Q1: Perfect Fit
;;; Return whether there are n perfect squares with no repeats that sum to total.
;;;
;;; scm> (fit 10 2)
;;; #t
;;; scm> (fit 9 2)
;;; #f
(define (fit total n)
(define (f total n k)
    (if (and (= n 0) (= total 0))
        #t
    (if (< total (* k k))
        #f
    (if (and (= n 0) (not (= total 0)))
        #f
    (if (and (= total 0) (not (= n 0)))
        #f
    (or (f (- total (* k k)) (- n 1) (+ k 1)) (f total n (+ k 1)))
    )))))
(f total n 1))

;;; Q2: Nested Lists
;;; Create the nested list from the worksheet three ways: list, quote, and cons.

(define with-list
    (list
        (list 'a 'b) 'c 'd (list 'e)
    ))

(define with-quote
    '(
        (a b) c d (e)    
    ))

(define first
    (cons 'a (cons 'b nil)))

(define with-cons
    (cons
        first (cons 'c (cons 'd (cons (cons 'e nil) nil)))
    ))

;;; Q3: Remove
;;; Return a list with all numbers equal to x removed.
;;;
;;; scm> (remove '(3 4 3 4 4 3) 3)
;;; (4 4 4)
;;; scm> (remove '(3 4 3 4 4 3) 4)
;;; (3 3 3)
(define (remove s x)
  (if (null? s) nil
    (if (equal? x (car s)) (remove (cdr s) x) (append (list (car s)) (remove (cdr s) x)))
))

;;; Q4: Pair Up
;;; Return a list of lists that together contain the elements of s in order.
;;; Each list has 2 elements; the last one can have up to 3.
;;;
;;; scm> (pair-up '(3 4 5 6 7 8))
;;; ((3 4) (5 6) (7 8))
;;; scm> (pair-up '(3 4 5 6 7 8 9))
;;; ((3 4) (5 6) (7 8 9))
(define (pair-up s)
    (if (<= (length s) 3)
        (list s)
    (append (list (list (car s) (car (cdr s)))) (pair-up (cdr (cdr s))))
    ))

;;; Q5: Increasing Rope
;;; A rope is a non-empty list of numbers whose last element may itself be a rope.
;;; up returns the shortest rope of the digits of n in which every pair of
;;; adjacent numbers in the same list is strictly increasing.
;;;
;;; scm> (up 314152667899)
;;; (3 (1 4 (1 5 (2 6 (6 7 8 9 (9))))))
(define (up n)
    (define (helper n result)
        (define first (remainder n 10))  ; Using first will shorten your code
        (if (zero? n) result
            (helper
                (quotient n 10)
                (if (< first (car result))
                    (append (list first) result)
                    (list first result))
                )))
    (helper
      (quotient n 10)
      (list (remainder n 10))
    ))
